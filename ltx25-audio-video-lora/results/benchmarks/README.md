# LTX 2.5 + personal LoRA: render-time benchmarks (RTX 4090, 24 GB)

All clips: LTX 2.5 distilled int8, single stage, `personal_lora.safetensors` at 1.0, same anchor image on the first and last frame,
dual CFG 1/1, euler_ancestral. Every video has a `.txt` (and the `.json` results file) with its prompt and settings.

## resolution_fps_bench/
One ~5 s sentence ("Welcome back, everyone. Today I'll show you how my personal LoRA works."), 2 seeds (11, 22).
Time = ComfyUI execution time, prompt submit to saved mp4. Raw rows: `benchmark_8steps.csv`, `bench*.json`.

| Resolution | 16 fps (81 frames) | 24 fps (121 frames) | 30 fps (153 frames) |
|---|---|---|---|
| 480p (864x480) | 17.3 s | 21.5 s | 25.1 s |
| 576p (1024x576) | 21.4 s | 29.1 s | 35.6 s |
| 720p (1280x704) | 29.8 s | 43.0 s | 54.5 s |
| 1080p (1920x1088) | 78.3 s | 124.8 s | 166.8 s |
| 1440p (2560x1440) | 173.8 s | 297.3 s | 432.0 s |

8 steps, mean of 2 seeds. With 4 steps at 16 fps: 14.7 s at 480p (2.9x slower than real time) up to 113.6 s at 1440p.
Whisper heard the sentence word for word at every resolution and setting.

## speed_settings/
One 6.2 s sentence at lower resolutions and fewer steps (configs `run_config_speed1.json`, `run_config_speed2.json`).

| Setting | Render time | x slower than real time |
|---|---|---|
| 1280x704, 8 steps | 96 s | 15.6x |
| 864x480, 8 steps | 33 s | 5.3x |
| 864x480, 4 steps | 24 s | 3.9x |
| 640x352, 8 steps | 21 s | 3.4x |
| 640x352, 4 steps | 18 s | 2.9x |
| 864x480, 16 fps, 4 steps | 15 s | 2.5x |
