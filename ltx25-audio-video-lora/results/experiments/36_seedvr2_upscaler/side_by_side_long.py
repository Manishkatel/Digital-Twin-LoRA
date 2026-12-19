"""Without upscaler (left) vs SeedVR2 (right), each panel 960x528, plus a 2x mouth close-up row
so the lip detail is easy to compare. Audio from the original clip.
Usage: LEFT="label" RIGHT="label" python side_by_side_long.py original.mp4 upscaled.mp4 out.mp4 [mouth_cx mouth_cy]
Works at any input size and frame rate."""
import sys, av, numpy as np
from PIL import Image, ImageDraw, ImageFont
a_path, b_path, out = sys.argv[1:4]
import os
LEFT = os.environ.get("LEFT", "WITHOUT upscaler"); RIGHT = os.environ.get("RIGHT", "WITH SeedVR2 7B upscaler")
W, H, BAR = 960, 528, 44
font = ImageFont.truetype("arialbd.ttf", 26)
bar = Image.new("RGB", (2 * W, BAR), (20, 20, 20)); d = ImageDraw.Draw(bar)
for x, t in ((0, LEFT), (W, RIGHT)):
    d.text((x + (W - d.textlength(t, font=font)) / 2, 8), t, fill="white", font=font)
bar = np.asarray(bar)
# mouth crop box in normalised coords (face is centred by the anchor); tuned after a look at the frames
CX, CY, CW, CH = float(sys.argv[4]) if len(sys.argv) > 4 else 0.485, float(sys.argv[5]) if len(sys.argv) > 5 else 0.60, 0.22, 0.20
def crop(img):
    w, h = img.size
    box = (int((CX - CW / 2) * w), int((CY - CH / 2) * h), int((CX + CW / 2) * w), int((CY + CH / 2) * h))
    return img.crop(box).resize((W, int(W * CH * h / (CW * w))), Image.LANCZOS)
A, B = av.open(a_path), av.open(b_path)
O = av.open(out, "w")
sv = A.streams.video[0]; ch = int(W * CH * sv.height / (CW * sv.width)) // 2 * 2
ov = O.add_stream("libx264", rate=sv.average_rate); ov.width, ov.height, ov.pix_fmt = 2 * W, BAR + H + ch, "yuv420p"; ov.options = {"crf": "18"}
oa = O.add_stream("aac", rate=48000); oa.layout = "stereo"
gb = B.decode(video=0); last = None
for fa in A.decode(video=0):
    try: last = next(gb).to_image()
    except StopIteration: pass
    ia = fa.to_image(); ib = last or ia
    top = np.hstack([np.asarray(ia.resize((W, H), Image.LANCZOS)), np.asarray(ib.resize((W, H), Image.LANCZOS))])
    bot = np.hstack([np.asarray(crop(ia))[:ch], np.asarray(crop(ib))[:ch]])
    fr = np.vstack([bar, top, bot]); fr[BAR + H:BAR + H + 2] = 255; fr[:, W - 1:W + 1] = 255
    for p in ov.encode(av.VideoFrame.from_ndarray(np.ascontiguousarray(fr), format="rgb24")): O.mux(p)
for p in ov.encode(): O.mux(p)
for f in av.open(a_path).decode(audio=0):
    f.pts = None
    for p in oa.encode(f): O.mux(p)
for p in oa.encode(): O.mux(p)
O.close(); print("ok", out)
