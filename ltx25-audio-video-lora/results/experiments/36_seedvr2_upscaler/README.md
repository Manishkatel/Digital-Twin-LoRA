# 36 - SeedVR2 video upscaler: without vs with

Does a video upscaler fix the soft, blurry mouth in the LTX 2.5 + LoRA clips?

## Upscaler

**SeedVR2 7B (int8)**, a one-step diffusion video restoration model. ComfyUI runs it with its built-in nodes
(`SeedVR2Preprocess`, `SeedVR2Conditioning`, `SeedVR2TemporalChunk/Merge`, `SeedVR2PostProcessing`), so no
custom node is needed. It was chosen because it rebuilds fine detail (lips, teeth, hair, skin) and keeps it
steady from frame to frame, and ComfyUI's upscaling guide rates it the most accurate for realism.

Models ([Comfy-Org/SeedVR2](https://huggingface.co/Comfy-Org/SeedVR2)):
- `diffusion_models/seedvr2_7b_int8_convrot.safetensors` (8.3 GB)
- `vae/seedvr2_ema_vae_fp16.safetensors` (0.5 GB)

Settings in `upscale.py`: lanczos resize by the scale factor, 1 step, euler / simple, denoise 1.0,
auto temporal chunks with overlap 2, `lab` colour match to the input, original audio kept.

## Videos

| File | Input | Output |
|---|---|---|
| `clip1_side_by_side.mp4` | 8 s clip, 1280x704, 30 fps | 1920x1056 (x1.5) |
| `clip2_side_by_side.mp4` | 7 s clip, 1280x704, 30 fps | 1920x1056 (x1.5) |
| `single_prompt_60s_side_by_side.mp4` | the 60 s single-prompt video, 640x352, 16 fps | 1920x1056 (x3) |

Left is without the upscaler, right is with SeedVR2. The bottom row is a close-up of the mouth.

The two clips were rendered with the production settings (LTX 2.5 distilled int8, `personal_lora` 1.0,
8 distilled sigmas, CFG 1/1, euler_ancestral, 1280x704, 30 fps, `ANCHOR_v4` on the first and last frame,
seed 42) by `make_clips.py`.

## Results

- The lip edges, the teeth line, mustache and beard hairs and shirt folds are clearly sharper. Face, colours and voice
  do not change.
- The gain is biggest on the small 640x352 video, where the mouth goes from a soft blob to clear detail.
- It sharpens what is there; it does **not** change how the mouth moves. Mouth shapes that do not match the words
  stay wrong (see experiment 37).
- Time on an RTX 4090: about 3-4 min for a 7-8 s clip at x1.5, about 22 min for the 60 s video at x3.

## Scripts

- `make_clips.py` - renders the two baseline clips in ComfyUI.
- `upscale.py` - SeedVR2 on one clip through the ComfyUI API: `python upscale.py in.mp4 out.mp4 1.5`.
- `upscale_long.py` - for long videos: splits into overlapping 241-frame pieces (the whole 60 s at 1080p does not
  fit in 32 GB RAM), upscales each and joins them with a 16-frame crossfade: `python upscale_long.py in.mp4 out.mp4 3`.
- `side_by_side.py`, `side_by_side_long.py` - build the comparison videos.
