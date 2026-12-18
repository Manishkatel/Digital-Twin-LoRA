"""Run a list of experiment configs (JSON file) through ComfyUI, then score each one.
Usage: python sweep.py configs.json out_dir
Scoring runs in the ai-toolkit venv (has OpenCV haar cascades) as a subprocess."""
import json, sys, os, subprocess, traceback
sys.path.insert(0, os.path.dirname(__file__))
import ltx

SCORER_PY = r"C:\Users\Manish\ai-toolkit\.venv\Scripts\python.exe"
SCORE = os.path.join(os.path.dirname(__file__), "..", "scoring", "score.py")

base_cfgs = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
defaults = base_cfgs.pop(0) if base_cfgs and base_cfgs[0].get("_defaults") else {}
defaults.pop("_defaults", None)
os.makedirs(out, exist_ok=True)
log = open(os.path.join(out, "sweep_log.txt"), "a", encoding="utf-8")
for c in base_cfgs:
    p = dict(defaults, **c)
    try:
        path = ltx.run(p, out)
        r = subprocess.run([SCORER_PY, SCORE, path], capture_output=True, text=True)
        line = r.stdout.strip() or r.stderr.strip()[-300:]
    except Exception as e:
        line = p["name"] + " FAILED " + str(e)[-500:]
    print(line, flush=True)
    log.write(line + "\n"); log.flush()
