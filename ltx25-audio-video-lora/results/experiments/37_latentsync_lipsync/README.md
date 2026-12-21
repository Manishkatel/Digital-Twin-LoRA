# 37 - LatentSync 1.6 lip sync on the 60 s single-prompt video

The upscaler in experiment 36 makes the mouth sharper but does not fix how it moves. LatentSync 1.6
(ByteDance) redraws the mouth area at 512x512 from the audio, so the lip shapes follow the words.

## Setup

- [ByteDance/LatentSync](https://github.com/bytedance/LatentSync), checkpoints from
  [ByteDance/LatentSync-1.6](https://huggingface.co/ByteDance/LatentSync-1.6) (`latentsync_unet.pt` 5 GB, `whisper/tiny.pt`).
- Installed in its own Python 3.10 environment, outside ComfyUI. The ComfyUI wrapper node pins packages that clash
  with ComfyUI's Python 3.13 install. On Windows: `mediapipe==0.10.21`, `onnx==1.16.2`, insightface 0.7.3 built
  without its Cython mesh extension (not used for face detection), and an `ffmpeg.exe` on the PATH.
- Settings: `configs/unet/stage2_512.yaml`, 20 steps, guidance 1.5, DeepCache on, seed 1247. Output is 25 fps.

```
python -m scripts.inference --unet_config_path configs/unet/stage2_512.yaml \
  --inference_ckpt_path checkpoints/latentsync_unet.pt --inference_steps 20 --guidance_scale 1.5 \
  --enable_deepcache --video_path in.mp4 --audio_path audio.wav --video_out_path out.mp4
```

## Video

`single_prompt_60s_seedvr2_latentsync.mp4` - three panels: original (640x352) | SeedVR2 only | SeedVR2 then
LatentSync 1.6, with mouth close-ups underneath. Made with `side_by_side_3way.py`.

## Results

- The mouth is redrawn from the audio, so its shapes change with the words. This was judged by eye on sample frames; lip
  sync was not measured.
- The redrawn mouth is cleaner and steadier, but a little softer than SeedVR2 alone and shows fewer teeth.
- 60 s at 1920x1056 took about 9 min on an RTX 4090 (94 chunks of 16 frames).
