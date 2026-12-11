# Model comparison: LTX 2.3 vs LTX 2.5 with the personal LoRA

The same personal LoRA was loaded on LTX 2.3 22B dev and on LTX 2.5 22B distilled. This folder holds the evidence for
choosing LTX 2.5. Only the settings records (`.json`), contact sheets (`_sheet.jpg`) and score logs (`sweep_log.txt`)
were kept; the sweep videos were not.

| Folder | What it holds |
|---|---|
| `ltx23_settings_sweeps/` | LTX 2.3 rounds r1-r3 (LoRA strength, prompt style, CFG, steps, sampler, fps, resolution) and the first production test, with run configs |
| `ltx23_vs_ltx25_first_last_frame/` | Sweep f1: the same first + last frame anchor setup on 2.3 and on 2.5 |
| `comfyui/ltx23_lora_t2v_api.json` | The LTX 2.3 text-to-video workflow used for the 2.3 rounds |

## What the comparison showed

| | LTX 2.3 dev | LTX 2.5 distilled |
|---|---|---|
| Steps | 30 (LTXVScheduler, CFG 4) | 8 (distilled sigmas, dual CFG 1/1) |
| Time per ~5 s clip, RTX 4090 | ~2.5 min at 864x480, ~4 min at 1280x704 | ~70 s at 1280x704 (two-stage), ~25 s at 480p |
| Skin and teeth | over-sharpened (face sharpness ~330 vs real 150) | closer to a real webcam (~105) |
| Speech (Whisper) | word-perfect | word-perfect |
| First + last frame anchors | **face freezes** (mouth motion 0.1) | mouth moves normally, last frame matches first within 1.4-1.9 levels |

The anchored first + last frame result is the deciding one: seamless joins between clips only work on LTX 2.5, so every
production video uses 2.5. Best LTX 2.3 settings found: 1280x704, 30 fps, LoRA 1.0, CFG 4, 30 steps, euler.
