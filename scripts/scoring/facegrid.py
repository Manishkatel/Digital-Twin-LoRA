"""Side-by-side face crops (3 moments per clip) for likeness review. First arg is output jpg,
rest are mp4 globs. A reference clip from the training set can be included as the first row."""
import sys, glob, os
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from score import frames_of, face_box

out = sys.argv[1]
files = [f for p in sys.argv[2:] for f in sorted(glob.glob(p))]
S = 220
rows = []
for f in files:
    fr = frames_of(f)
    row = Image.new("RGB", (S * 4 + 260, S), "white")
    ImageDraw.Draw(row).text((6, S // 2 - 8), os.path.basename(f)[:-4][:40], fill="black")
    for k, t in enumerate([.15, .4, .65, .9]):
        im = fr[int(t * (len(fr) - 1))]
        b = face_box(im)
        if b is None:
            crop = Image.fromarray(im).resize((S, S))
        else:
            x, y, w, h = b
            cx, cy, r = x + w / 2, y + h / 2 + h * .1, w * .85
            H, W = im.shape[:2]
            x0, y0, x1, y1 = int(max(0, cx - r)), int(max(0, cy - r)), int(min(W, cx + r)), int(min(H, cy + r))
            crop = Image.fromarray(im[y0:y1, x0:x1]).resize((S, S))
        row.paste(crop, (260 + k * S, 0))
    rows.append(row)
g = Image.new("RGB", (rows[0].width, S * len(rows) + 4 * len(rows)), "white")
for i, r in enumerate(rows):
    g.paste(r, (0, i * (S + 4)))
g.save(out, quality=88)
print(out)
