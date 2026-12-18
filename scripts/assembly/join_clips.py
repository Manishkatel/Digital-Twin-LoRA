"""Join the rendered clips into one video, in line order, with no transitions (plain cuts).
Each clip contributes its video frames and its own audio trimmed/padded to the same length, so sound stays in sync.
For the anchored clips the last frame of every clip except the final one is dropped: it is the anchor, and the
next clip starts on the same anchor, so keeping both would hold that frame twice.
Usage: python join_clips.py anchor|noanchor out.mp4 [crf]"""
import sys, os, json, glob
import numpy as np, av

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "render")
mode, out = sys.argv[1], sys.argv[2]
crf = sys.argv[3] if len(sys.argv) > 3 else "22"
FPS, SR = 30, 48000
lines = json.load(open(os.path.join(HERE, "lines.json"), encoding="utf-8"))
clips = [os.path.join(HERE, "clips_" + mode, L["name"] + "_" + mode + ".mp4") for L in lines]

O = av.open(out, "w")
ov = O.add_stream("libx264", rate=FPS)
ov.pix_fmt = "yuv420p"
ov.options = {"crf": crf, "preset": "medium"}
oa = O.add_stream("aac", rate=SR)
oa.layout = "stereo"
apts = 0
for i, path in enumerate(clips):
    c = av.open(path)
    frames = [f.to_ndarray(format="rgb24") for f in c.decode(video=0)]
    c.close()
    if mode == "anchor" and i < len(clips) - 1:
        frames = frames[:-1]
    if i == 0:
        ov.height, ov.width = frames[0].shape[:2]
    for fr in frames:
        for p in ov.encode(av.VideoFrame.from_ndarray(fr, format="rgb24")):
            O.mux(p)
    c = av.open(path)
    res = av.AudioResampler(format="fltp", layout="stereo", rate=SR)
    chunks = [rf.to_ndarray() for f in c.decode(audio=0) for rf in res.resample(f)]
    chunks += [rf.to_ndarray() for rf in res.resample(None)]
    c.close()
    aud = np.concatenate(chunks, axis=1) if chunks else np.zeros((2, 0), np.float32)
    need = int(round(len(frames) / FPS * SR))
    aud = aud[:, :need] if aud.shape[1] >= need else np.pad(aud, ((0, 0), (0, need - aud.shape[1])))
    for s in range(0, need, 1024):
        blk = np.ascontiguousarray(aud[:, s:s + 1024].astype(np.float32))
        af = av.AudioFrame.from_ndarray(blk, format="fltp", layout="stereo")
        af.sample_rate, af.pts = SR, apts
        apts += blk.shape[1]
        for p in oa.encode(af):
            O.mux(p)
for p in ov.encode():
    O.mux(p)
for p in oa.encode():
    O.mux(p)
O.close()
print(out, os.path.getsize(out) // 1024, "KB")
