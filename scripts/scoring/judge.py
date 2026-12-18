"""Score every line take in a takes folder and pick the best one per line.
Usage (ComfyUI venv, for Whisper):  python judge.py asr  <takes_dir> <lines.json>
       (ai-toolkit venv, for cv2):  python judge.py pick <takes_dir> <lines.json>
asr  -> <takes_dir>/_asr.json (Whisper transcript + word error per take; skips takes already done)
pick -> <takes_dir>/_metrics.json (+ seam, biggest jump, overall motion) and _picks.json
Pick rule: lowest word error (within 0.06), then low flicker and jumps, lively mouth, sharp mouth, more head/hand motion."""
import sys, os, json, glob, re


def asr_all(d, lines):
    sys.path.insert(0, os.path.dirname(__file__))
    import asr
    p = os.path.join(d, "_asr.json")
    out = json.load(open(p)) if os.path.exists(p) else {}
    for l in lines:
        for f in sorted(glob.glob(os.path.join(d, f"L{l['id']:02d}_s*.mp4"))):
            n = os.path.basename(f)[:-4]
            if n in out:
                continue
            out[n] = asr.check(l["line"], f)
            print(n, round(out[n]["wer"], 3), out[n]["text"], flush=True)
            json.dump(out, open(p, "w"), indent=1)


def pick(d, lines):
    import av, numpy as np
    m = {}
    for line in open(os.path.join(d, "sweep_log.txt"), encoding="utf-8"):
        try:
            n, j = line.split(" ", 1)
            m[n[:-4]] = json.loads(j)
        except Exception:
            pass
    old = os.path.join(d, "_metrics.json")
    done = json.load(open(old)) if os.path.exists(old) else {}
    for n in m:
        if n in done and "motion" in done[n]:
            m[n] = done[n]
            continue
        c = av.open(os.path.join(d, n + ".mp4"))
        fr = [f.to_ndarray(format="gray").astype(np.float32) for f in c.decode(video=0)]
        c.close()
        m[n]["seam"] = round(float(np.abs(fr[0] - fr[-1]).mean()), 2)
        m[n]["maxjump"] = round(max(float(np.abs(fr[i] - fr[i - 1]).mean()) for i in range(1, len(fr))), 2)
        m[n]["motion"] = round(float(np.mean([np.abs(f - fr[0]).mean() for f in fr])), 2)
    json.dump(m, open(old, "w"), indent=1)
    a = json.load(open(os.path.join(d, "_asr.json")))
    picks = {}
    for l in lines:
        c = [n for n in a if re.match(rf"L{l['id']:02d}_s\d+$", n) and n in m]
        bw = min(a[n]["wer"] for n in c)
        c = [n for n in c if a[n]["wer"] <= bw + 0.06]
        sc = lambda n: (m[n]["flicker_p95"] + 0.1 * m[n]["maxjump"] - 0.3 * m[n]["mouth_motion"]
                        - 0.03 * m[n]["mouth_sharp"] - 0.08 * m[n]["motion"])
        picks[l["id"]] = min(c, key=sc)
        print(l["id"], picks[l["id"]], round(a[picks[l["id"]]]["wer"], 3), a[picks[l["id"]]]["text"])
    json.dump(picks, open(os.path.join(d, "_picks.json"), "w"), indent=1)


if __name__ == "__main__":
    mode, d, lp = sys.argv[1:4]
    lines = json.load(open(lp, encoding="utf-8"))
    (asr_all if mode == "asr" else pick)(d, lines)
