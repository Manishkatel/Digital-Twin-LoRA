# LTX 2.5 personal LoRA (video + audio)

A character LoRA for **LTX-Video 2.5** that generates talking videos of Manish, with his voice, from a text prompt:

```
Manish sits in the middle of the webcam frame, facing the camera, head and shoulders in view. Manish says "I am doing my assignment today."
```

## Folder contents

| Path | What it is |
|---|---|
| `dataset/` | Training dataset: 19 talking clips + caption `.txt` files |
| `training/personal_lora_config.json` | ai-toolkit training config |
| `training/training_log.txt` | Training run: checkpoints and loss every 250 steps |
| `comfyui/` | The 4 LTX 2.5 ComfyUI workflows used (API format), each with a `.txt` saying what it was used for |
| `images/` | Training loss graph and a picture of each ComfyUI workflow graph |
| `results/experiments/` | 34 experiments: what the LoRA can and cannot do, every clip with its prompt and settings |
| `results/benchmarks/` | Render time by resolution, frame rate and steps on an RTX 4090 |
| `results/settings_sweeps/` | The sweeps that chose the final settings (records and contact sheets) |
| `production_ready_videos/` | 10 finished videos, each with its script, prompts and the clips it was cut from |
| [`anchor_images/`](anchor_images) | The 14 anchor pictures pinned to the first / last frame of clips, renamed, with what each was used for |

## Training

Trained with [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit).

| Setting | Value |
|---|---|
| Base model | LTX-2.5 22B dev (`Lightricks/LTX-2.5`, `arch: ltx2.5`), quantized qfloat8 (model and text encoder) |
| Network | LoRA, rank 32 / alpha 32, conv 16 / 16 |
| Steps | 10,000 (batch size 1), checkpoint every 250 |
| Learning rate | 1e-4, AdamW 8-bit, weight decay 1e-4, flowmatch, weighted timesteps |
| Dataset | 19 clips, captions `Manish says "<spoken line>"`, caption dropout 0.05 |
| Buckets | 512 / 768 / 1024, 24 fps, `auto_frame_count` (73 to 169 frames) |
| Audio | trained jointly with video (`do_audio: true`) |
| Samples | 576 x 1024, 121 frames, 30 steps, guidance 4, every 250 steps |

![Training loss](images/training_loss.png)

Loss graph from the ai-toolkit UI (smoothed trend lines). The overall loss (`loss/loss`, right axis) falls from about 1.0
to about 0.4 over the 10,000 steps, and the audio loss (`loss/audio`) from about 0.7 to about 0.15, so the voice was
still improving near the end. The image loss (`loss/img`, left axis) moves in a narrow band (about 0.24 to 0.27).
Step-by-step checkpoint values are in `training/training_log.txt`.

The run was resumed at step 1250 and took 33.5 hours from there to step 10,000. Checkpoints 5250, 7250 and 8750 were
compared in `results/settings_sweeps/`; the final `personal_lora.safetensors` (10k steps) is used for everything in `results/`
from experiment 1 on and for the later production videos. The LoRA weights are not in this repo because of GitHub's 100 MB file limit.

## ComfyUI workflows

All four use core ComfyUI nodes, LTX 2.5 distilled (int8), the Gemma 4 12B text encoder, single stage, 8-step
distilled sigmas and LTXVDualCFGGuider (CFG 1 / 1). Tested on ComfyUI 0.42.5, RTX 4090 (24 GB).

| Workflow | Used for |
|---|---|
| `ltx25_anchored_talking_head_api.json` | Narrator clips: the same anchor image on the first AND last frame, so clips join seamlessly. All production narrators, benchmarks, avatar loops. |
| `ltx25_text_to_video_api.json` | Plain text-to-video with speech: most capability tests, cartoon, vlog and story clips |
| `ltx25_image_to_video_api.json` | First frame pinned to an image: tests that needed a fixed starting look |
| `ltx25_lipsync_to_audio_api.json` | Lip sync to a given audio file (the audio is kept, only the picture is generated) |

![Anchored talking-head workflow](images/ltx25_anchored_talking_head.png)

Final recipe: LoRA 1.0, 1280x704, 30 fps, 8 steps, dual CFG 1/1, same anchor at both ends at strength 1.0,
3 takes per line (seeds 42, 7 with euler_ancestral; 123 with euler), best take picked by Whisper word error and
sharpness / mouth-motion scores.

## Results

- [`results/experiments/`](results/experiments): 34 experiments (head movement, hands, emotions, languages, scenes,
  clothing, two of me, singing, failure cases, cartoon style, cartoon voices, website avatar loops, lip sync to a song,
  a real photo as the anchor with the LoRA off)
- [`results/benchmarks/`](results/benchmarks): 480p in 17 s to 1440p in 7 min for a 5 s clip
- [`production_ready_videos/`](production_ready_videos): 10 finished videos

Every video in this folder has a `.txt` (and usually a `.json`) next to it with the exact prompt and settings used.
