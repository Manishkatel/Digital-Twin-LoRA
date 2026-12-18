"""Light fix pass for the narrator frames. LTX 2.5 + this LoRA renders lips slightly magenta
(OpenCV hue ~167 vs ~177 for the skin) and the whole frame a little pink. This pass:
  1. pulls only magenta pixels (hue 155-173, saturated) toward the skin's red and lowers their saturation a bit,
  2. applies a small warm white-balance shift (less blue, a touch more green),
  3. adds a gentle unsharp mask against the soft VAE decode.
It is per-pixel and deterministic, so it cannot add flicker."""
import numpy as np, cv2
from PIL import Image, ImageFilter


def grade(img):
    a = np.asarray(img)
    hsv = cv2.cvtColor(a, cv2.COLOR_RGB2HSV).astype(np.float32)
    h, s = hsv[..., 0], hsv[..., 1]
    w = ((h >= 155) & (h <= 173)).astype(np.float32) * np.clip((s - 60) / 40, 0, 1)
    w = cv2.GaussianBlur(w, (0, 0), 1.5)            # soft mask edges
    hsv[..., 0] = h + (176 - h) * 0.6 * w
    hsv[..., 1] = s * (1 - 0.18 * w)
    a = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
    a *= np.array([1.0, 1.025, 0.975], np.float32)
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return out.filter(ImageFilter.UnsharpMask(radius=1.3, percent=40, threshold=2))
