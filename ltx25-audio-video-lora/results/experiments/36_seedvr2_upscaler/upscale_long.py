"""Upscale a long clip with SeedVR2 in overlapping segments (the whole clip at 1080p does not fit in 34 GB RAM),
then join them with a linear crossfade over the overlap and put the original audio back.
Usage: python upscale_long.py in.mp4 out.mp4 scale [seg_frames=241] [overlap=16]"""
import sys, os, subprocess, av, numpy as np
src, dst, scale = sys.argv[1], sys.argv[2], sys.argv[3]
SEG = int(sys.argv[4]) if len(sys.argv) > 4 else 241
OV = int(sys.argv[5]) if len(sys.argv) > 5 else 16
work = os.path.splitext(dst)[0] + "_parts"; os.makedirs(work, exist_ok=True)
C = av.open(src); vs = C.streams.video[0]; fps = vs.average_rate
frames = [f.to_ndarray(format="rgb24") for f in C.decode(video=0)]; N = len(frames)
starts = list(range(0, max(N - OV, 1), SEG - OV))
parts = []
for i, s in enumerate(starts):
    e = min(s + SEG, N); seg = os.path.join(work, "seg%02d.mp4" % i); up = os.path.join(work, "seg%02d_up.mp4" % i)
    if not os.path.exists(up):
        O = av.open(seg, "w"); st = O.add_stream("libx264", rate=fps); st.width, st.height, st.pix_fmt = frames[0].shape[1], frames[0].shape[0], "yuv420p"
        st.options = {"crf": "10"}
        for a in frames[s:e]:
            for p in st.encode(av.VideoFrame.from_ndarray(a, format="rgb24")): O.mux(p)
        for p in st.encode(): O.mux(p)
        O.close()
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "upscale.py"), seg, up, scale], check=True)
    parts.append((s, e, up)); print("segment", i, s, e, flush=True)
    if e >= N: break
# join
O = av.open(dst, "w"); ov = None
oa = O.add_stream("aac", rate=48000); oa.layout = "stereo"
prev_tail = None
for k, (s, e, up) in enumerate(parts):
    U = [f.to_ndarray(format="rgb24") for f in av.open(up).decode(video=0)][: e - s]
    if ov is None:
        ov = O.add_stream("libx264", rate=fps); ov.height, ov.width = U[0].shape[:2]; ov.pix_fmt = "yuv420p"; ov.options = {"crf": "16"}
    if prev_tail is not None:
        n = len(prev_tail)
        for j in range(n):
            w = (j + 1) / (n + 1); U[j] = (prev_tail[j] * (1 - w) + U[j] * w).astype(np.uint8)
    last = k == len(parts) - 1
    body = U if last else U[:-OV]
    prev_tail = None if last else [x.astype(np.float32) for x in U[-OV:]]
    for a in body:
        for p in ov.encode(av.VideoFrame.from_ndarray(a, format="rgb24")): O.mux(p)
for p in ov.encode(): O.mux(p)
for f in av.open(src).decode(audio=0):
    f.pts = None
    for p in oa.encode(f): O.mux(p)
for p in oa.encode(): O.mux(p)
O.close(); print("ok", dst)
