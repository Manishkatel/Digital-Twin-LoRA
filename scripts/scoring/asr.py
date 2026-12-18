"""Transcribe a clip's generated audio with Whisper (CPU) and compare to the intended line.
Word accuracy is a proxy for clear speech; badly formed mouths usually go with garbled audio.
Usage: python asr.py "<expected line>" clip1.mp4 [clip2.mp4 ...]"""
import sys, re, json
import numpy as np, av, torch
from transformers import pipeline

_asr = None


def asr():
    global _asr
    if _asr is None:
        _asr = pipeline("automatic-speech-recognition", model="openai/whisper-small.en", device="cpu", dtype=torch.float32)
    return _asr


def load_audio(path):
    c = av.open(path)
    rs = av.AudioResampler(format="flt", layout="mono", rate=16000)
    parts = []
    for f in c.decode(audio=0):
        for r in rs.resample(f):
            parts.append(r.to_ndarray().reshape(-1))
    c.close()
    return np.concatenate(parts).astype(np.float32)


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower().replace("-", " ")).split()


def wer(ref, hyp):
    r, h = norm(ref), norm(hyp)
    d = np.zeros((len(r) + 1, len(h) + 1), int)
    d[:, 0] = range(len(r) + 1); d[0, :] = range(len(h) + 1)
    for i in range(1, len(r) + 1):
        for j in range(1, len(h) + 1):
            d[i, j] = min(d[i - 1, j] + 1, d[i, j - 1] + 1, d[i - 1, j - 1] + (r[i - 1] != h[j - 1]))
    return d[len(r), len(h)] / max(1, len(r))


def check(expected, path):
    text = asr()({"raw": load_audio(path), "sampling_rate": 16000})["text"].strip()
    return dict(text=text, wer=round(wer(expected, text), 3))


if __name__ == "__main__":
    exp = sys.argv[1]
    for p in sys.argv[2:]:
        print(p, json.dumps(check(exp, p)), flush=True)
