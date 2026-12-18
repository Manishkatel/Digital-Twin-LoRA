"""Objective helpers for judging takes.
- contact sheet: 6 frames across the clip + 3 mouth close-ups (for visual likeness / teeth review)
- metrics: face sharpness (Laplacian variance in face box), mouth sharpness, temporal flicker
  (mean abs luminance change of the face box between frames, after removing slow motion),
  mouth motion energy (is the mouth actually moving), audio loudness."""
import sys, os, json, glob
import cv2, numpy as np, av
from PIL import Image, ImageDraw

CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def frames_of(path, max_frames=400):
    c = av.open(path)
    out = [f.to_ndarray(format="rgb24") for i, f in zip(range(max_frames), c.decode(video=0))]
    c.close()
    return out


def audio_rms(path):
    try:
        c = av.open(path)
        if not c.streams.audio:
            return 0.0
        a = np.concatenate([f.to_ndarray().reshape(-1) for f in c.decode(audio=0)])
        c.close()
        return float(np.sqrt(np.mean(a.astype(np.float64) ** 2)))
    except Exception:
        return -1.0


def face_box(fr):
    g = cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY)
    f = CASCADE.detectMultiScale(g, 1.1, 5, minSize=(40, 40))
    if len(f) == 0:
        return None
    return max(f, key=lambda b: b[2] * b[3])


def metrics(path):
    fr = frames_of(path)
    boxes = [face_box(f) for f in fr[::4]]
    found = [b for b in boxes if b is not None]
    det_rate = len(found) / max(1, len(boxes))
    if not found:
        return dict(face_rate=0.0, n=len(fr))
    x, y, w, h = np.median(np.array(found), axis=0).astype(int)
    lap, mouth_lap, diffs, mouth_e = [], [], [], []
    prev = prevm = None
    for f in fr:
        g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY).astype(np.float32)
        face = g[y:y + h, x:x + w]
        mouth = g[y + int(h * .62):y + int(h * .95), x + int(w * .25):x + int(w * .75)]
        lap.append(cv2.Laplacian(face, cv2.CV_32F).var())
        mouth_lap.append(cv2.Laplacian(mouth, cv2.CV_32F).var())
        if prev is not None:
            # high-frequency flicker: frame diff after blurring out motion-scale structure
            d = np.abs((face - cv2.GaussianBlur(face, (0, 0), 3)) - (prev - cv2.GaussianBlur(prev, (0, 0), 3)))
            diffs.append(float(d.mean()))
            mouth_e.append(float(np.abs(mouth - prevm).mean()))
        prev, prevm = face, mouth
    return dict(face_rate=round(det_rate, 2), face_sharp=round(float(np.median(lap)), 1),
                mouth_sharp=round(float(np.median(mouth_lap)), 1), flicker=round(float(np.mean(diffs)), 2),
                flicker_p95=round(float(np.percentile(diffs, 95)), 2), mouth_motion=round(float(np.mean(mouth_e)), 2),
                face_frac=round(float(w * h) / (fr[0].shape[0] * fr[0].shape[1]), 3), n=len(fr),
                audio_rms=round(audio_rms(path), 4))


def contact(path, out_png, label=""):
    fr = frames_of(path)
    idx = np.linspace(0, len(fr) - 1, 6).astype(int)
    H, W = fr[0].shape[:2]
    tw = 320
    th = int(H * tw / W)
    b = face_box(fr[len(fr) // 2])
    sheet = Image.new("RGB", (tw * 6, th + 200 + 24), "white")
    for k, i in enumerate(idx):
        sheet.paste(Image.fromarray(fr[i]).resize((tw, th)), (k * tw, 24))
    if b is not None:
        x, y, w, h = b
        for k, i in enumerate(np.linspace(len(fr) * .2, len(fr) * .8, 6).astype(int)):
            crop = fr[i][y + int(h * .45):y + int(h * 1.05), x + int(w * .1):x + int(w * .9)]
            if crop.size:
                sheet.paste(Image.fromarray(crop).resize((tw, 200)), (k * tw, th + 24))
    ImageDraw.Draw(sheet).text((4, 4), label or os.path.basename(path), fill="black")
    sheet.save(out_png)


if __name__ == "__main__":
    res = {}
    for p in sys.argv[1:]:
        for f in sorted(glob.glob(p)):
            m = metrics(f)
            res[os.path.basename(f)] = m
            contact(f, f[:-4] + "_sheet.jpg")
            print(os.path.basename(f), json.dumps(m))
