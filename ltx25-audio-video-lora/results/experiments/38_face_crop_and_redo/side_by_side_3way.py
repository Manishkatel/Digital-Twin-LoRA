"""Three panels: original | SeedVR2 | SeedVR2 + LatentSync 1.6, with a mouth close-up row.
Output at the last video's fps (frames picked by time); audio from the last video.
Usage: python side_by_side3.py a.mp4 b.mp4 c.mp4 out.mp4 [cx cy]"""
import sys, av, numpy as np
from PIL import Image, ImageDraw, ImageFont
paths, out = sys.argv[1:4], sys.argv[4]
CX = float(sys.argv[5]) if len(sys.argv) > 5 else 0.477
CY = float(sys.argv[6]) if len(sys.argv) > 6 else 0.58
CW, CH = 0.22, 0.20
import os
LABELS = os.environ.get("LABELS", "Original (640x352)|SeedVR2 upscaler only|SeedVR2 + LatentSync 1.6").split("|")
W, H, BAR = 640, 352, 40
font = ImageFont.truetype("arialbd.ttf", 22)
bar = Image.new("RGB", (3 * W, BAR), (20, 20, 20)); d = ImageDraw.Draw(bar)
for i, t in enumerate(LABELS):
    d.text((i * W + (W - d.textlength(t, font=font)) / 2, 8), t, fill="white", font=font)
bar = np.asarray(bar)
ch = int(W * CH * 352 / (CW * 640)) // 2 * 2
def crop(img):
    w, h = img.size
    box = (int((CX - CW / 2) * w), int((CY - CH / 2) * h), int((CX + CW / 2) * w), int((CY + CH / 2) * h))
    return np.asarray(img.crop(box).resize((W, ch), Image.LANCZOS))
class Stream:
    def __init__(self, p):
        c = av.open(p); self.fps = float(c.streams.video[0].average_rate); self.n = c.streams.video[0].frames
        self.g = c.decode(video=0); self.idx = -1; self.cur = None
    def at(self, t):
        want = min(int(round(t * self.fps)), self.n - 1)
        while self.idx < want:
            try: f = next(self.g)
            except StopIteration: break
            self.idx += 1; self.cur = f
        im = self.cur.to_image()
        return np.asarray(im.resize((W, H), Image.LANCZOS)), crop(im)
vids = [Stream(p) for p in paths]
fps = vids[-1].fps; n = vids[-1].n
O = av.open(out, "w")
ov = O.add_stream("libx264", rate=round(fps)); ov.width, ov.height, ov.pix_fmt = 3 * W, BAR + H + ch, "yuv420p"; ov.options = {"crf": "21"}
oa = O.add_stream("aac", rate=48000); oa.layout = "stereo"
for k in range(n):
    t = k / fps; ims = []
    for v in vids:
        ims.append(v.at(t))
    top = np.hstack([a for a, b in ims])
    bot = np.hstack([b for a, b in ims])
    fr = np.vstack([bar, top, bot]).copy(); fr[BAR + H:BAR + H + 2] = 255
    for x in (W, 2 * W): fr[:, x - 1:x + 1] = 255
    for p in ov.encode(av.VideoFrame.from_ndarray(fr, format="rgb24")): O.mux(p)
for p in ov.encode(): O.mux(p)
for f in av.open(paths[-1]).decode(audio=0):
    f.pts = None
    for p in oa.encode(f): O.mux(p)
for p in oa.encode(): O.mux(p)
O.close(); print("ok", out, n, "frames")
