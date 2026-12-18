"""Render the 2-minute working-at-height script as short clips, twice:
  anchor   : every clip starts and ends on ANCHOR_v4.png (first + last frame guides at 1.0)
  noanchor : same prompt, seed and settings, no guides (text-to-video with the LoRA only)
Production recipe: LTX 2.5 distilled int8, personal_lora 1.0, 8 distilled sigmas, CFG 1/1, euler_ancestral,
1280x704 at 30 fps, seed 42, one take per line.
Usage: python make_clips.py [anchor|noanchor ...]"""
import sys, os, json, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ltx

POSE = "Manish sits in the middle of the webcam frame, facing the camera, head and shoulders in view."
# v1 used "Manish, bareheaded in a plain white t-shirt, ... against a plain cream wall ... holds nothing." (v1_bareheaded_prompt/)
LINES = [
    ("smiles and gives a small wave with one hand", "Hi everyone, I'm Manish. Today we're talking about one of the biggest dangers on any building site: working at height."),
    ("nods slowly and gestures with one open hand", "Ladders, scaffolds, roofs and open edges. Most falls happen from less than three metres, so even a short climb deserves your full attention."),
    ("smiles warmly and tilts his head slightly", "Whether you're new on site or you've done this for years, these are worth hearing again. Let's go through five simple habits that keep you safe up there."),
    ("holds up one finger", "Number one: check your ladder before you climb. Look for bent rails, missing feet and loose steps."),
    ("gestures downward with a flat hand, then nods", "Set it on firm, level ground, about one metre out for every four metres up."),
    ("holds up two fingers", "Number two: keep three points of contact. That means two hands and one foot, or two feet and one hand, on the ladder at all times."),
    ("pats his hip, then shakes his head", "Carry your tools in a belt, never in your hands."),
    ("holds up three fingers", "Number three: never use a scaffold that has not been inspected. Look for the green tag."),
    ("shakes his head firmly", "No tag, no climb."),
    ("holds up four fingers", "Number four: guard every open edge and every hole in the floor. Use guardrails or a solid cover that is clearly marked."),
    ("raises his eyebrows and points at the camera", "If you lift a cover to do your job, put it back before you walk away. A hole you forget about is a trap for the next person."),
    ("holds up five fingers", "Number five: when there is no guardrail, wear a harness and clip it to a proper anchor point. A harness that is not clipped on does nothing for you."),
    ("tilts his head and opens both hands", "And finally, if the weather turns windy or wet, come down and wait. The job can wait."),
    ("puts a hand on his chest and smiles", "You can't be replaced. Share this with someone on your crew who works up high."),
    ("gives a thumbs up and smiles", "Stay safe up there, and I'll see you next time."),
]
FPS, WPS = 30, 2.3


def frames_for(text):
    sec = len(text.split()) / WPS + 1.4
    n = int(round(sec * FPS / 8)) * 8 + 1
    return max(n, 97)


def plan():
    return [dict(name="L%02d" % (i + 1), frames=frames_for(t),
                 prompt='%s Manish %s. He says "%s"' % (POSE, d, t), line=t) for i, (d, t) in enumerate(LINES)]


if __name__ == "__main__":
    modes = sys.argv[1:] or ["anchor", "noanchor"]
    json.dump(plan(), open(os.path.join(HERE, "lines.json"), "w", encoding="utf-8"), indent=1)
    for L in plan():
        for mode in modes:
            p = {"version": "2.5", "two_stage": False, "dual_cfg": True, "cfg": 1, "audio_cfg": 1,
                 "sigmas": "1.0, 0.99375, 0.9875, 0.98125, 0.975, 0.909375, 0.725, 0.421875, 0.0",
                 "width": 1280, "height": 704, "fps": FPS, "lora": "personal_lora.safetensors", "lora_strength": 1.0,
                 "name": L["name"] + "_" + mode, "seed": 42, "sampler": "euler_ancestral",
                 "frames": L["frames"], "prompt": L["prompt"]}
            if mode == "anchor":
                p.update(flf="ANCHOR_v4.png", flf_strength=1.0, flf_end_strength=1.0)
            t0 = time.time()
            try:
                ltx.run(p, os.path.join(HERE, "clips_" + mode), timeout=3600)
                rec = dict(name=p["name"], ok=True, frames=p["frames"], wall=round(time.time() - t0, 1))
            except Exception as e:
                rec = dict(name=p["name"], ok=False, error=str(e)[-800:])
            print(json.dumps(rec), flush=True)
            open(os.path.join(HERE, "render_log.jsonl"), "a", encoding="utf-8").write(json.dumps(rec) + "\n")
