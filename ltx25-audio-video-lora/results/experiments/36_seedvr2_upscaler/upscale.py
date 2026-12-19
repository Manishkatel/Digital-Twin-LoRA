"""Upscale a finished clip with SeedVR2 (ComfyUI built-in nodes, same graph as the
utility_seedvr2 video template): resize x SCALE (lanczos) -> SeedVR2 7B, 1 step, euler/simple, denoise 1,
auto temporal chunks with overlap -> lab colour match to the input -> video with the original audio.
Usage: python upscale.py in.mp4 out.mp4 [scale=1.5] [model=seedvr2_7b_int8_convrot.safetensors]"""
import sys, os, json, time, shutil, uuid, urllib.request
SH = r"C:\Users\Manish\AppData\Local\Comfy-Desktop\ComfyUI-Shared"
URL = "http://127.0.0.1:8188"
src, dst = sys.argv[1], sys.argv[2]
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.5
unet = sys.argv[4] if len(sys.argv) > 4 else "seedvr2_7b_int8_convrot.safetensors"
name = "sv2_" + os.path.basename(src)
shutil.copy(src, os.path.join(SH, "input", name))
prefix = "video/seedvr2_" + uuid.uuid4().hex[:8]
g = {
 "1": {"class_type": "LoadVideo", "inputs": {"file": name}},
 "2": {"class_type": "GetVideoComponents", "inputs": {"video": ["1", 0]}},
 "3": {"class_type": "ResizeImageMaskNode", "inputs": {"input": ["2", 0], "resize_type": "scale by multiplier",
       "resize_type.multiplier": scale, "scale_method": "lanczos"}},
 "4": {"class_type": "SeedVR2Preprocess", "inputs": {"resized_images": ["3", 0]}},
 "5": {"class_type": "VAELoader", "inputs": {"vae_name": "seedvr2_ema_vae_fp16.safetensors"}},
 "6": {"class_type": "UNETLoader", "inputs": {"unet_name": unet, "weight_dtype": "default"}},
 "7": {"class_type": "VAEEncode", "inputs": {"pixels": ["4", 0], "vae": ["5", 0]}},
 "8": {"class_type": "SeedVR2TemporalChunk", "inputs": {"latent": ["7", 0], "temporal_overlap": 2, "chunking_mode": "auto"}},
 "9": {"class_type": "SeedVR2Conditioning", "inputs": {"model": ["6", 0], "vae_conditioning": ["8", 0]}},
 "10": {"class_type": "KSampler", "inputs": {"model": ["6", 0], "positive": ["9", 0], "negative": ["9", 1], "latent_image": ["8", 0],
        "seed": 42, "steps": 1, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}},
 "11": {"class_type": "SeedVR2TemporalMerge", "inputs": {"latents": ["10", 0], "temporal_overlap": ["8", 1]}},
 "12": {"class_type": "VAEDecode", "inputs": {"samples": ["11", 0], "vae": ["5", 0]}},
 "13": {"class_type": "SeedVR2PostProcessing", "inputs": {"images": ["12", 0], "original_resized_images": ["3", 0], "color_correction_method": "lab"}},
 "14": {"class_type": "CreateVideo", "inputs": {"images": ["13", 0], "audio": ["2", 1], "fps": ["2", 2]}},
 "15": {"class_type": "SaveVideo", "inputs": {"video": ["14", 0], "filename_prefix": prefix, "format": "auto", "format.codec": "auto"}},
}
req = urllib.request.Request(URL + "/prompt", json.dumps({"prompt": g}).encode(), {"Content-Type": "application/json"})
try: pid = json.load(urllib.request.urlopen(req))["prompt_id"]
except urllib.error.HTTPError as e: sys.exit(e.read().decode())
t0 = time.time()
while True:
    time.sleep(5)
    h = json.load(urllib.request.urlopen(URL + "/history/" + pid))
    if pid in h:
        st = h[pid]["status"]
        if st.get("status_str") == "error": sys.exit(json.dumps(st)[-3000:])
        if st.get("completed"): break
for o in h[pid]["outputs"].values():
    for k in ("images", "videos", "gifs"):
        for f in o.get(k, []):
            if f.get("type") != "output": continue
            p = os.path.join(SH, "output", f.get("subfolder", ""), f["filename"])
            if p.endswith(".mp4"): shutil.copy(p, dst); print("ok", dst, round(time.time() - t0), "s")
