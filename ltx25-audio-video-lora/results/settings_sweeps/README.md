# LTX 2.5 settings sweeps

How the final settings were chosen. Each folder has the run config (`run_config_*.json`), one `.json` settings record per take
and a `_sheet.jpg` contact sheet; the sweep videos themselves were not kept. `sweep_log.txt` has the scores
(face and mouth sharpness, flicker, mouth motion, Whisper word error).

| Sweep | What it tested |
|---|---|
| `c1/` | caption style: plain spoken line vs pose description |
| `d1/` | distilled two-stage template, LoRA 0 vs 1 |
| `d2/` | LTX 2.5 dev vs distilled, LoRA 0.8 / 1.0 / 1.2, euler vs euler_ancestral |
| `e1/` | LoRA checkpoint 5250, calm vs expressive prompts |
| `g1/` | end-frame guide strength (0.6 vs 1.0) |
| `h1/` | LoRA checkpoints 7250 / 8750 on script lines |
| `i1/` | image-to-video (first frame only) with an anchor image |
| `k1/` | final 10k-step LoRA on script lines and plain text-to-video |

Outcome: LoRA strength 1.0, distilled model, 8-step sigmas, dual CFG 1/1, and the same anchor at the first and last frame
(strength 1.0) so separate clips join without a visible cut.
