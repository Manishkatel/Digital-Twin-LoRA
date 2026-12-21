"""Face crop-and-redo: cut a fixed box around the face, enlarge it to RES x RES, re-render it with
LTX 2.5 distilled + personal_lora at low denoise (video-to-video, original audio frozen so the mouth
keeps following the words), shrink it back and blend it in with a feathered oval mask.
Usage: python face_redo.py base.mp4 out.mp4 [--sigmas "0.4219, 0.0"] [--frames N] [--box cx,cy,size] [--res 1024]"""
import sys, os, json, time, shutil, uuid, argparse, urllib.request, av, numpy as np
from PIL import Image, ImageFilter
SH = r"C:\Users\Manish\AppData\Local\Comfy-Desktop\ComfyUI-Shared"
URL = "http://127.0.0.1:8188"
ap = argparse.ArgumentParser()
ap.add_argument("base"); ap.add_argument("out")
ap.add_argument("--sigmas", default="0.4219, 0.0")
ap.add_argument("--frames", type=int, default=0, help="only the first N frames (test)")
ap.add_argument("--box", default="931,500,704")
ap.add_argument("--res", type=int, default=1024)
ap.add_argument("--seg", type=int, default=241); ap.add_argument("--ov", type=int, default=16)
ap.add_argument("--lora", type=float, default=1.0)
ap.add_argument("--prompt", default="Close-up of Manish's face as he talks to the camera, sharp detailed lips and teeth.")
a = ap.parse_args()
cx, cy, S = map(int, a.box.split(",")); x0, y0 = cx - S // 2, cy - S // 2
NEG = ("blurry face, blurry mouth, smeared lips, distorted mouth, warped lips, extra teeth, deformed teeth, fused teeth, "
       "flickering, morphing face, different person, cartoon, cgi, low quality")
work = os.path.splitext(a.out)[0] + "_parts"; os.makedirs(work, exist_ok=True)
C = av.open(a.base); fps = C.streams.video[0].average_rate
N = C.streams.video[0].frames
if a.frames: N = min(N, a.frames)
C.close()
# audio as 48k stereo wav for the whole clip
A = av.open(a.base); wav_full = os.path.join(work, "audio.wav")
O = av.open(wav_full, "w"); oa = O.add_stream("pcm_s16le", rate=48000); oa.layout = "stereo"
rs = av.AudioResampler(format="s16", layout="stereo", rate=48000)
for fr in A.decode(audio=0):
    for r in rs.resample(fr):
        for p in oa.encode(r): O.mux(p)
for p in oa.encode(): O.mux(p)
O.close()
aud = av.open(wav_full); pcm = np.concatenate([f.to_ndarray() for f in aud.decode(audio=0)], axis=1)  # (1, samples*2) interleaved
pcm = pcm.reshape(-1, 2)

def write_wav(path, s0, s1):
    O = av.open(path, "w"); st = O.add_stream("pcm_s16le", rate=48000); st.layout = "stereo"
    seg = np.ascontiguousarray(pcm[s0:s1].reshape(1, -1))
    fr = av.AudioFrame.from_ndarray(seg, format="s16", layout="stereo"); fr.sample_rate = 48000
    for p in st.encode(fr): O.mux(p)
    for p in st.encode(): O.mux(p)
    O.close()

def graph(vname, aname, F, prefix):
    return {
     "lv": {"class_type": "LoadVideo", "inputs": {"file": vname}},
     "gv": {"class_type": "GetVideoComponents", "inputs": {"video": ["lv", 0]}},
     "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": "ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors", "weight_dtype": "default"}},
     "lora": {"class_type": "LoraLoaderModelOnly", "inputs": {"model": ["unet", 0], "lora_name": "personal_lora.safetensors", "strength_model": a.lora}},
     "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors", "type": "ltxv", "device": "default"}},
     "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "ltx-2.5-video-vae-bf16.safetensors"}},
     "avae": {"class_type": "VAELoader", "inputs": {"vae_name": "ltx-2.5-audio-vae-bf16.safetensors"}},
     "pos": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": a.prompt}},
     "neg": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": NEG}},
     "cond": {"class_type": "LTXVConditioning", "inputs": {"positive": ["pos", 0], "negative": ["neg", 0], "frame_rate": float(fps)}},
     "venc": {"class_type": "VAEEncode", "inputs": {"pixels": ["gv", 0], "vae": ["vae", 0]}},
     "ain": {"class_type": "LoadAudio", "inputs": {"audio": aname}},
     "aenc": {"class_type": "LTXVAudioVAEEncode", "inputs": {"audio": ["ain", 0], "audio_vae": ["avae", 0]}},
     "amask": {"class_type": "SolidMask", "inputs": {"value": 0.0, "width": 8, "height": 8}},
     "aset": {"class_type": "SetLatentNoiseMask", "inputs": {"samples": ["aenc", 0], "mask": ["amask", 0]}},
     "av": {"class_type": "LTXVConcatAVLatent", "inputs": {"video_latent": ["venc", 0], "audio_latent": ["aset", 0]}},
     "guider": {"class_type": "LTXVDualCFGGuider", "inputs": {"model": ["lora", 0], "positive": ["cond", 0], "negative": ["cond", 1], "video_cfg": 1.0, "audio_cfg": 1.0}},
     "sampler": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
     "sig": {"class_type": "ManualSigmas", "inputs": {"sigmas": a.sigmas}},
     "noise": {"class_type": "RandomNoise", "inputs": {"noise_seed": 42}},
     "s1": {"class_type": "SamplerCustomAdvanced", "inputs": {"noise": ["noise", 0], "guider": ["guider", 0], "sampler": ["sampler", 0], "sigmas": ["sig", 0], "latent_image": ["av", 0]}},
     "sep": {"class_type": "LTXVSeparateAVLatent", "inputs": {"av_latent": ["s1", 0]}},
     "dec": {"class_type": "VAEDecodeTiled", "inputs": {"samples": ["sep", 0], "vae": ["vae", 0], "tile_size": 512, "overlap": 64, "temporal_size": 64, "temporal_overlap": 16}},
     "vid": {"class_type": "CreateVideo", "inputs": {"images": ["dec", 0], "fps": float(fps)}},
     "save": {"class_type": "SaveVideo", "inputs": {"video": ["vid", 0], "filename_prefix": prefix, "format": "auto", "format.codec": "auto"}},
    }

def run_chunk(k, s, e, chunk):
    up = os.path.join(work, "c%02d_out.mp4" % k)
    if os.path.exists(up): return up
    F = e - s; Fp = ((F - 1 + 7) // 8) * 8 + 1  # LTX wants 8k+1 frames: pad with the last frame
    fr = chunk + [chunk[-1]] * (Fp - F)
    vname = "fr_%s_c%02d.mp4" % (uuid.uuid4().hex[:6], k); aname = vname[:-4] + ".wav"
    O = av.open(os.path.join(SH, "input", vname), "w"); st = O.add_stream("libx264", rate=fps)
    st.width = st.height = a.res; st.pix_fmt = "yuv420p"; st.options = {"crf": "8"}
    for x in fr:
        for p in st.encode(av.VideoFrame.from_ndarray(x, format="rgb24")): O.mux(p)
    for p in st.encode(): O.mux(p)
    O.close()
    write_wav(os.path.join(SH, "input", aname), int(s / float(fps) * 48000), int((s + Fp) / float(fps) * 48000))
    prefix = "video/facefix_" + vname[:-4]
    req = urllib.request.Request(URL + "/prompt", json.dumps({"prompt": graph(vname, aname, Fp, prefix)}).encode(), {"Content-Type": "application/json"})
    try: pid = json.load(urllib.request.urlopen(req))["prompt_id"]
    except urllib.error.HTTPError as ex: sys.exit(ex.read().decode())
    t0 = time.time()
    while True:
        time.sleep(4)
        h = json.load(urllib.request.urlopen(URL + "/history/" + pid))
        if pid in h:
            stt = h[pid]["status"]
            if stt.get("status_str") == "error": sys.exit(json.dumps(stt)[-3000:])
            if stt.get("completed"): break
    for o in h[pid]["outputs"].values():
        for kk in ("images", "videos"):
            for f in o.get(kk, []):
                if f.get("type") == "output" and f["filename"].endswith(".mp4"):
                    shutil.copy(os.path.join(SH, "output", f.get("subfolder", ""), f["filename"]), up)
    print("chunk", k, s, e, round(time.time() - t0), "s", flush=True)
    return up

starts = list(range(0, max(N - a.ov, 1), a.seg - a.ov)); parts = []
bounds = []
for s0 in starts:
    e0 = min(s0 + a.seg, N); bounds.append((s0, e0))
    if e0 >= N: break
def crop_frames():
    for i, f in enumerate(av.open(a.base).decode(video=0)):
        if i >= N: break
        im = f.to_image().crop((x0, y0, x0 + S, y0 + S))
        yield np.asarray(im.resize((a.res, a.res), Image.LANCZOS))
buf = {}; gen = crop_frames(); nxt = 0
for k, (s0, e0) in enumerate(bounds):
    up = os.path.join(work, "c%02d_out.mp4" % k)
    while nxt < e0:
        buf[nxt] = next(gen); nxt += 1
    if not os.path.exists(up):
        run_chunk(k, s0, e0, [buf[i] for i in range(s0, e0)])
    for i in [i for i in buf if i < e0 - a.ov]: del buf[i]
    parts.append((s0, e0, up))
del buf
cache = {}
def redo_frame(i):
    """blend of the chunk outputs that cover frame i (crossfade in the overlaps)"""
    hits = [(k, s0, e0) for k, (s0, e0, up) in enumerate(parts) if s0 <= i < e0]
    for k in [k for k in cache if k not in [h[0] for h in hits] and parts[k][1] <= i]: del cache[k]
    out = None
    for k, s0, e0 in hits:
        if k not in cache:
            cache[k] = [f.to_ndarray(format="rgb24") for f in av.open(parts[k][2]).decode(video=0)][: e0 - s0]
        x = cache[k][i - s0].astype(np.float32)
        if out is None: out = x
        else:
            w = (i - s0 + 1) / (a.ov + 1); out = out * (1 - w) + x * w
    return out
# feathered oval mask over the face (keeps the crop's edges from the original)
m = Image.new("L", (S, S), 0); from PIL import ImageDraw
ImageDraw.Draw(m).ellipse((int(S * .14), int(S * .06), int(S * .86), int(S * .96)), fill=255)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(S * .06)), dtype=np.float32)[..., None] / 255
B = av.open(a.base); O = av.open(a.out, "w")
vs = B.streams.video[0]; ov = O.add_stream("libx264", rate=fps); ov.width, ov.height, ov.pix_fmt = vs.width, vs.height, "yuv420p"; ov.options = {"crf": "16"}
oa = O.add_stream("aac", rate=48000); oa.layout = "stereo"
for i, f in enumerate(B.decode(video=0)):
    if i >= N: break
    full = f.to_ndarray(format="rgb24").copy()
    small = np.asarray(Image.fromarray(np.clip(redo_frame(i), 0, 255).astype(np.uint8)).resize((S, S), Image.LANCZOS), dtype=np.float32)
    reg = full[y0:y0 + S, x0:x0 + S].astype(np.float32)
    full[y0:y0 + S, x0:x0 + S] = np.clip(reg * (1 - m) + small * m, 0, 255).astype(np.uint8)
    for p in ov.encode(av.VideoFrame.from_ndarray(full, format="rgb24")): O.mux(p)
for p in ov.encode(): O.mux(p)
dur = N / float(fps)
for fr in av.open(a.base).decode(audio=0):
    if fr.time is not None and fr.time > dur: break
    fr.pts = None
    for p in oa.encode(fr): O.mux(p)
for p in oa.encode(): O.mux(p)
O.close(); print("ok", a.out)
