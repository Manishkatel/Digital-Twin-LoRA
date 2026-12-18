"""Anchored (left) vs no-anchor (right) at half size with labels; audio from the anchored video.
Usage: python side_by_side.py with_anchor.mp4 without_anchor.mp4 out.mp4"""
import sys, av, numpy as np
from PIL import Image, ImageDraw, ImageFont
a_path, b_path, out = sys.argv[1:4]
A, B = av.open(a_path), av.open(b_path)
w, h, BAR = 640, 352, 36
font = ImageFont.truetype("arial.ttf", 22)
bar = Image.new("RGB", (2 * w, BAR), (20, 20, 20)); d = ImageDraw.Draw(bar)
for x, t in ((0, "Clips WITH anchor image"), (w, "Clips WITHOUT anchor image")):
    d.text((x + (w - d.textlength(t, font=font)) / 2, 6), t, fill="white", font=font)
bar = np.asarray(bar)
O = av.open(out, "w")
ov = O.add_stream("libx264", rate=30); ov.width, ov.height, ov.pix_fmt = 2 * w, h + BAR, "yuv420p"; ov.options = {"crf": "23"}
oa = O.add_stream("aac", rate=48000); oa.layout = "stereo"
gb = B.decode(video=0); last = None
for fa in A.decode(video=0):
    try: last = next(gb).to_image().resize((w, h))
    except StopIteration: pass
    a = np.asarray(fa.to_image().resize((w, h))); b = np.asarray(last) if last else np.zeros_like(a)
    for p in ov.encode(av.VideoFrame.from_ndarray(np.vstack([bar, np.hstack([a, b])]), format="rgb24")): O.mux(p)
for p in ov.encode(): O.mux(p)
for f in av.open(a_path).decode(audio=0):
    f.pts = None
    for p in oa.encode(f): O.mux(p)
for p in oa.encode(): O.mux(p)
O.close()
