"""Build the final presentation video: slides advance in time with the narration clips.
Usage: python compose.py timeline.json out.mp4
timeline.json: [{"clip": path, "slide": 0-based index, "line": text}, ...]

The narrator clips all start and end on the same anchor frame, so they are joined back to back
with no freeze or gap and the narrator plays continuously. When the slide changes, only the slide
background crossfades while the narrator keeps talking."""
import json, sys, os
import numpy as np, av
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import importlib
S = importlib.import_module(os.environ.get('SLIDES', 'slides'))
from grade import grade

FPS = 30
XFADE = 0.6                 # slide background crossfade, seconds
INTRO, OUTRO = 1.0, 1.5     # hold on the anchor frame before the first and after the last line
SR = 48000
BLOCK = 1024
JOIN = 4                    # frames over which each clip eases in from the previous clip's last frame


def read_clip(path):
    c = av.open(path)
    frames = [grade(Image.fromarray(f.to_ndarray(format="rgb24"))) for f in c.decode(video=0)]
    c.close()
    c = av.open(path)
    aud = None
    if c.streams.audio:
        rs = av.AudioResampler(format="fltp", layout="stereo", rate=SR)
        chunks = []
        for f in c.decode(audio=0):
            for r in rs.resample(f):
                chunks.append(r.to_ndarray())
        for r in rs.resample(None):
            chunks.append(r.to_ndarray())
        aud = np.concatenate(chunks, axis=1) if chunks else None
    c.close()
    return frames, aud


def fit_audio(aud, nframes):
    need = int(round(nframes / FPS * SR))
    if aud is None:
        return np.zeros((2, need), np.float32)
    aud = aud[:, :need].astype(np.float32)
    if aud.shape[1] < need:
        aud = np.pad(aud, ((0, 0), (0, need - aud.shape[1])))
    r = int(0.012 * SR)
    ramp = np.linspace(0, 1, r, dtype=np.float32)
    aud[:, :r] *= ramp
    aud[:, -r:] *= ramp[::-1]
    return aud


def main(tl_path, out):
    tl = json.load(open(tl_path, encoding="utf-8"))
    bases = {}

    def base(i):
        if i not in bases:
            bases[i] = S.base(i)
        return bases[i]

    clips = [read_clip(it["clip"]) for it in tl]
    for k, it in enumerate(tl):
        n = it.get("max_frames")
        if n and len(clips[k][0]) > n:
            # shorten a pause: keep its start and its end (which lands back on the anchor pose)
            f, a = clips[k]
            f = f[:n // 2] + f[-(n - n // 2):]
            if a is not None:
                h = int(n // 2 / FPS * SR); t = int((n - n // 2) / FPS * SR)
                a = np.concatenate([a[:, :h], a[:, -t:]], axis=1)
            clips[k] = (f, a)
    n_in, n_out = int(INTRO * FPS), int(OUTRO * FPS)
    parts = [fit_audio(None, n_in)] + [fit_audio(None if it.get("mute") else a, len(f)) for it, (f, a) in zip(tl, clips)] + [fit_audio(None, n_out)]
    pcm = np.concatenate(parts, axis=1)
    peak = np.abs(pcm).max()
    if peak > 0:
        pcm *= min(1.0, 0.95 / peak)
    pcm = np.pad(pcm, ((0, 0), (0, BLOCK)))

    oc = av.open(out, "w")
    vs = oc.add_stream("libx264", rate=FPS)
    vs.width, vs.height, vs.pix_fmt = S.W, S.H, "yuv420p"
    vs.options = {"crf": os.environ.get("CRF", "17"), "preset": "medium"}
    as_ = oc.add_stream("aac", rate=SR)
    as_.layout = "stereo"
    state = {"n": 0, "a": 0}

    def push_audio(upto):
        while state["a"] < upto and state["a"] + BLOCK <= pcm.shape[1]:
            i = state["a"]
            af = av.AudioFrame.from_ndarray(np.ascontiguousarray(pcm[:, i:i + BLOCK]), format="fltp", layout="stereo")
            af.sample_rate = SR
            af.pts = i
            for p in as_.encode(af):
                oc.mux(p)
            state["a"] += BLOCK

    def emit(img):
        for p in vs.encode(av.VideoFrame.from_image(img)):
            oc.mux(p)
        state["n"] += 1
        push_audio(int(state["n"] / FPS * SR))

    first = clips[0][0][0]
    for _ in range(n_in):
        emit(S.compose(base(tl[0]["slide"]), first, None))
    nx = int(XFADE * FPS)
    for k, item in enumerate(tl):
        frames = clips[k][0]
        changed = k > 0 and tl[k - 1]["slide"] != item["slide"]
        for i, fr in enumerate(frames):
            if k > 0 and i < JOIN:
                # ease the tiny pose difference between clips over a few frames
                fr = Image.blend(clips[k - 1][0][-1], fr, (i + 1) / (JOIN + 1))
            b = base(item["slide"])
            if changed and i < nx:
                b = Image.blend(base(tl[k - 1]["slide"]), b, (i + 1) / nx)
            emit(S.compose(b, fr, item.get("line")))
    last = clips[-1][0][-1]
    for _ in range(n_out):
        emit(S.compose(base(tl[-1]["slide"]), last, None))
    for p in vs.encode():
        oc.mux(p)
    push_audio(pcm.shape[1])
    for p in as_.encode():
        oc.mux(p)
    oc.close()
    print("wrote", out, round(state["n"] / FPS, 2), "s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
