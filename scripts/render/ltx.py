"""Small driver for ComfyUI's HTTP API: builds LTX 2.3 / 2.5 text-to-audio+video graphs
with Manish's character LoRA, queues them, waits, and copies results into this project."""
import json, os, shutil, time, urllib.request, uuid, sys

SERVER = "http://127.0.0.1:8188"
COMFY_OUT = r"C:\Users\Manish\AppData\Local\Comfy-Desktop\ComfyUI-Shared\output"
PROJECT = r"C:\Users\Manish\character_lora_experiment"
LORA = "personal_lora_000005250.safetensors"

DEFAULT_NEG = ("blurry face, distorted mouth, warped lips, extra teeth, deformed teeth, fused teeth, "
               "asymmetrical mouth, flickering, frozen mouth, out of sync lips, morphing face, "
               "different person, cartoon, cgi, low quality, watermark, text, subtitles")


def _post(path, data):
    req = urllib.request.Request(SERVER + path, data=json.dumps(data).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())


def _get(path):
    with urllib.request.urlopen(SERVER + path) as r:
        return json.loads(r.read())


def graph(p):
    """p: dict of params. version '2.3' (dev, full sampling) or '2.5' (distilled, two stage)."""
    v = p.get("version", "2.3")
    W, H, F, fps = p.get("width", 864), p.get("height", 480), p.get("frames", 121), p.get("fps", 25)
    g = {}
    if v == "2.3":
        g["unet"] = {"class_type": "UNETLoader", "inputs": {"unet_name": "ltx-2.3-22b-dev.safetensors", "weight_dtype": p.get("dtype", "fp8_e4m3fn")}}
        g["clip"] = {"class_type": "LTXAVTextEncoderLoader", "inputs": {"text_encoder": "gemma_3_12B_it_bf16.safetensors", "ckpt_name": "ltx-2.3-22b-dev.safetensors", "device": "default"}}
        g["vae"] = {"class_type": "VAELoader", "inputs": {"vae_name": "ltx-2.3_video_vae_bf16.safetensors"}}
        g["avae"] = {"class_type": "LTXVAudioVAELoader", "inputs": {"ckpt_name": "ltx-2.3-22b-dev.safetensors"}}
    else:
        g["unet"] = {"class_type": "UNETLoader", "inputs": {"unet_name": p.get("unet", "ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors"), "weight_dtype": "default"}}
        g["clip"] = {"class_type": "CLIPLoader", "inputs": {"clip_name": "gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors", "type": "ltxv", "device": "default"}}
        g["vae"] = {"class_type": "VAELoader", "inputs": {"vae_name": p.get("video_vae", "ltx-2.5-video-vae-bf16.safetensors")}}
        g["avae"] = {"class_type": "VAELoader", "inputs": {"vae_name": "ltx-2.5-audio-vae-bf16.safetensors"}}
    model = ["unet", 0]
    if p.get("lora_strength", 1.0) > 0:
        g["lora"] = {"class_type": "LoraLoaderModelOnly", "inputs": {"model": model, "lora_name": p.get("lora", LORA), "strength_model": p.get("lora_strength", 1.0)}}
        model = ["lora", 0]
    g["pos"] = {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": p["prompt"]}}
    g["neg"] = {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": p.get("negative", DEFAULT_NEG)}}
    g["cond"] = {"class_type": "LTXVConditioning", "inputs": {"positive": ["pos", 0], "negative": ["neg", 0], "frame_rate": float(fps)}}
    two_stage = v == "2.5" and p.get("two_stage", True)
    sw, sh = (W // 2, H // 2) if two_stage else (W, H)
    g["vlat"] = {"class_type": "EmptyLTXVLatentVideo", "inputs": {"width": sw, "height": sh, "length": F, "batch_size": 1}}
    if p.get("image"):
        # image-to-video: pin the first frame to a fixed anchor image so every clip shares
        # the same seat, framing, clothes and background
        g["img"] = {"class_type": "LoadImage", "inputs": {"image": p["image"]}}
        g["img1"] = {"class_type": "ImageScale", "inputs": {"image": ["img", 0], "upscale_method": "lanczos", "width": sw, "height": sh, "crop": "center"}}
        g["pre1"] = {"class_type": "LTXVPreprocess", "inputs": {"image": ["img1", 0], "img_compression": p.get("img_compression", 18)}}
        g["i2v1"] = {"class_type": "LTXVImgToVideoInplace", "inputs": {"vae": ["vae", 0], "image": ["pre1", 0], "latent": ["vlat", 0], "strength": p.get("i2v_strength", 1.0), "bypass": False}}
        vlat = ["i2v1", 0]
    else:
        vlat = ["vlat", 0]
    cpos, cneg = ["cond", 0], ["cond", 1]
    if p.get("flf"):
        # first + last frame guides (single stage): every clip starts AND ends on the same
        # anchor pose, so consecutive clips join without a visible jump
        assert not two_stage
        for key, img, idx in (("gA", p["flf"], 0), ("gB", p.get("flf_end", p["flf"]), -1)):
            g[key + "img"] = {"class_type": "LoadImage", "inputs": {"image": img}}
            g[key + "sc"] = {"class_type": "ImageScale", "inputs": {"image": [key + "img", 0], "upscale_method": "lanczos", "width": W, "height": H, "crop": "center"}}
            g[key + "pre"] = {"class_type": "LTXVPreprocess", "inputs": {"image": [key + "sc", 0], "img_compression": p.get("img_compression", 18)}}
            g[key] = {"class_type": "LTXVAddGuide", "inputs": {"positive": cpos, "negative": cneg, "vae": ["vae", 0], "latent": vlat,
                      "image": [key + "pre", 0], "frame_idx": idx, "strength": p.get("flf_strength", 0.7) if idx == 0 else p.get("flf_end_strength", p.get("flf_strength", 0.7))}}
            cpos, cneg, vlat = [key, 0], [key, 1], [key, 2]
    # optional extra guides in the middle of the clip: list of {"frame": idx, "strength": s,
    # "image": optional file, defaults to the flf anchor}. Not used unless given.
    for k, eg in enumerate(p.get("extra_guides", [])):
        key = "gM%d" % k
        g[key + "img"] = {"class_type": "LoadImage", "inputs": {"image": eg.get("image", p.get("flf"))}}
        g[key + "sc"] = {"class_type": "ImageScale", "inputs": {"image": [key + "img", 0], "upscale_method": "lanczos", "width": W, "height": H, "crop": "center"}}
        g[key + "pre"] = {"class_type": "LTXVPreprocess", "inputs": {"image": [key + "sc", 0], "img_compression": p.get("img_compression", 18)}}
        g[key] = {"class_type": "LTXVAddGuide", "inputs": {"positive": cpos, "negative": cneg, "vae": ["vae", 0], "latent": vlat,
                  "image": [key + "pre", 0], "frame_idx": eg["frame"], "strength": eg.get("strength", 0.5)}}
        cpos, cneg, vlat = [key, 0], [key, 1], [key, 2]
    # LTXVEmptyLatentAudio caps frames_number at 1000; only frames/frame_rate (the duration) is used,
    # so for longer clips divide both by the same factor. Clips up to 1000 frames are unchanged.
    af, ar = F, fps
    if F > 1000 or p.get("audio_split"):
        # "audio_split": force a given factor even on short clips (to test the workaround itself)
        k = max(-(-F // 1000), p.get("audio_split", 1))
        af = -(-F // k)
        ar = fps * af / F
    g["alat"] = {"class_type": "LTXVEmptyLatentAudio", "inputs": {"frames_number": af, "frame_rate": ar, "batch_size": 1, "audio_vae": ["avae", 0]}}
    alat = ["alat", 0]
    if p.get("audio_in"):
        # audio-to-video: encode a given audio file and freeze it (noise mask 0) so the model
        # only generates video that follows it (lip sync to a song or line)
        g["ain"] = {"class_type": "LoadAudio", "inputs": {"audio": p["audio_in"]}}
        g["aenc"] = {"class_type": "LTXVAudioVAEEncode", "inputs": {"audio": ["ain", 0], "audio_vae": ["avae", 0]}}
        g["amask"] = {"class_type": "SolidMask", "inputs": {"value": 0.0, "width": 8, "height": 8}}
        g["aset"] = {"class_type": "SetLatentNoiseMask", "inputs": {"samples": ["aenc", 0], "mask": ["amask", 0]}}
        alat = ["aset", 0]
    g["av"] = {"class_type": "LTXVConcatAVLatent", "inputs": {"video_latent": vlat, "audio_latent": alat}}
    if p.get("dual_cfg"):
        g["guider"] = {"class_type": "LTXVDualCFGGuider", "inputs": {"model": model, "positive": cpos, "negative": cneg, "video_cfg": p.get("cfg", 3.0), "audio_cfg": p.get("audio_cfg", 7.0)}}
    else:
        g["guider"] = {"class_type": "CFGGuider", "inputs": {"model": model, "positive": cpos, "negative": cneg, "cfg": p.get("cfg", 4.0)}}
    g["sampler"] = {"class_type": "KSamplerSelect", "inputs": {"sampler_name": p.get("sampler", "euler")}}
    if p.get("sigmas"):
        g["sig"] = {"class_type": "ManualSigmas", "inputs": {"sigmas": p["sigmas"]}}
    else:
        g["sig"] = {"class_type": "LTXVScheduler", "inputs": {"steps": p.get("steps", 30), "max_shift": p.get("max_shift", 2.05), "base_shift": p.get("base_shift", 0.95), "stretch": True, "terminal": p.get("terminal", 0.1), "latent": ["av", 0]}}
    g["noise"] = {"class_type": "RandomNoise", "inputs": {"noise_seed": p.get("seed", 42)}}
    g["s1"] = {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["noise", 0], "guider": ["guider", 0], "sampler": ["sampler", 0], "sigmas": ["sig", 0], "latent_image": ["av", 0]}}
    final = ["s1", 0]
    if two_stage:
        g["sep1"] = {"class_type": "LTXVSeparateAVLatent", "inputs": {"av_latent": ["s1", 0]}}
        g["upm"] = {"class_type": "LatentUpscaleModelLoader", "inputs": {"model_name": "ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors"}}
        g["ups"] = {"class_type": "LTXVLatentUpsampler", "inputs": {"samples": ["sep1", 0], "upscale_model": ["upm", 0], "vae": ["vae", 0]}}
        up = ["ups", 0]
        if p.get("image"):
            g["img2"] = {"class_type": "ImageScale", "inputs": {"image": ["img", 0], "upscale_method": "lanczos", "width": W, "height": H, "crop": "center"}}
            g["pre2"] = {"class_type": "LTXVPreprocess", "inputs": {"image": ["img2", 0], "img_compression": p.get("img_compression", 18)}}
            g["i2v2"] = {"class_type": "LTXVImgToVideoInplace", "inputs": {"vae": ["vae", 0], "image": ["pre2", 0], "latent": up, "strength": 1.0, "bypass": False}}
            up = ["i2v2", 0]
        g["av2"] = {"class_type": "LTXVConcatAVLatent", "inputs": {"video_latent": up, "audio_latent": ["sep1", 1]}}
        g["guider2"] = {"class_type": "LTXVDualCFGGuider" if p.get("dual_cfg") else "CFGGuider",
                        "inputs": dict(g["guider"]["inputs"])}
        if p.get("cfg2") is not None:
            key = "video_cfg" if p.get("dual_cfg") else "cfg"
            g["guider2"]["inputs"][key] = p["cfg2"]
        g["sampler2"] = {"class_type": "KSamplerSelect", "inputs": {"sampler_name": p.get("sampler2", p.get("sampler", "euler"))}}
        g["sig2"] = {"class_type": "ManualSigmas", "inputs": {"sigmas": p.get("sigmas2", "0.85, 0.7250, 0.4219, 0.0")}}
        g["noise2"] = {"class_type": "RandomNoise", "inputs": {"noise_seed": p.get("seed", 42) + 1}}
        g["s2"] = {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["noise2", 0], "guider": ["guider2", 0], "sampler": ["sampler2", 0], "sigmas": ["sig2", 0], "latent_image": ["av2", 0]}}
        final = ["s2", 0]
    g["sep"] = {"class_type": "LTXVSeparateAVLatent", "inputs": {"av_latent": final}}
    vout = ["sep", 0]
    if p.get("flf") or p.get("extra_guides"):
        g["crop"] = {"class_type": "LTXVCropGuides", "inputs": {"positive": cpos, "negative": cneg, "latent": ["sep", 0]}}
        vout = ["crop", 2]
    g["dec"] = {"class_type": "VAEDecodeTiled", "inputs": {"samples": vout, "vae": ["vae", 0], "tile_size": p.get("tile_size", 512), "overlap": p.get("tile_overlap", 64),
                                                     "temporal_size": p.get("temporal_size", 64), "temporal_overlap": p.get("temporal_overlap", 16)}}
    g["adec"] = {"class_type": "LTXVAudioVAEDecode", "inputs": {"samples": ["sep", 1], "audio_vae": ["avae", 0]}}
    g["vid"] = {"class_type": "CreateVideo", "inputs": {"images": ["dec", 0], "audio": ["adec", 0], "fps": float(fps)}}
    g["save"] = {"class_type": "SaveVideo", "inputs": {"video": ["vid", 0], "filename_prefix": "ltxexp/" + p["name"], "format": "mp4", "codec": "h264"}}
    return g


def run(p, dest_dir, timeout=3600):
    """Queue one job, wait for it, copy the mp4 to dest_dir/<name>.mp4 and write a json sidecar."""
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, p["name"] + ".mp4")
    if os.path.exists(dest) and not p.get("force"):
        return dest
    g = graph(p)
    r = _post("/prompt", {"prompt": g, "client_id": str(uuid.uuid4())})
    pid = r["prompt_id"]
    t0 = time.time()
    while True:
        h = _get("/history/" + pid)
        if pid in h:
            st = h[pid]["status"]
            if st.get("status_str") == "error":
                raise RuntimeError(json.dumps(st.get("messages"))[-2000:])
            if st.get("completed"):
                break
        if time.time() - t0 > timeout:
            raise TimeoutError(p["name"])
        time.sleep(3)
    files = []
    for out in h[pid]["outputs"].values():
        for k in ("images", "videos", "gifs"):
            for f in out.get(k, []):
                files.append(os.path.join(COMFY_OUT, f.get("subfolder", ""), f["filename"]))
    src = [f for f in files if f.endswith(".mp4")][0]
    shutil.copy(src, dest)
    meta = dict(p, seconds=round(time.time() - t0, 1), comfy_file=src)
    with open(dest[:-4] + ".json", "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=1)
    return dest


if __name__ == "__main__":
    p = json.loads(sys.argv[1])
    print(run(p, sys.argv[2]))
