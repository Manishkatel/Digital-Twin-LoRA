"""Two baseline clips (best_settings.md production recipe, no upscaler):
LTX 2.5 distilled int8, personal_lora 1.0, 8 distilled sigmas, CFG 1/1, euler_ancestral, 1280x704, 30 fps,
first + last frame pinned to ANCHOR_v4.png at 1.0, seed 42."""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "scripts", "render"))
import ltx
POSE = "Manish sits in the middle of the webcam frame, facing the camera, head and shoulders in view."
LINES = [
    ("C1", "smiles and gives a small wave with one hand", "Hi everyone, I'm Manish. Today I want to show you three quick habits that keep you safe on site.", 241),
    ("C2", "holds up one finger, then nods", "Number one: always check your ladder before you climb, and keep three points of contact.", 217),
]
for name, d, t, fr in LINES:
    p = {"version": "2.5", "two_stage": False, "dual_cfg": True, "cfg": 1, "audio_cfg": 1,
         "sigmas": "1.0, 0.99375, 0.9875, 0.98125, 0.975, 0.909375, 0.725, 0.421875, 0.0",
         "width": 1280, "height": 704, "fps": 30, "lora": "personal_lora.safetensors", "lora_strength": 1.0,
         "name": name, "seed": 42, "sampler": "euler_ancestral", "frames": fr,
         "prompt": '%s Manish %s. He says "%s"' % (POSE, d, t),
         "flf": "ANCHOR_v4.png", "flf_strength": 1.0, "flf_end_strength": 1.0}
    t0 = time.time(); ltx.run(p, os.path.join(HERE, "no_upscaler"), timeout=3600)
    print(name, "ok", round(time.time() - t0), "s", flush=True)
