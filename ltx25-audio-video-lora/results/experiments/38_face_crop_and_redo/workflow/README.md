# How the 60 s video was made

From one prompt to the finished video in `../single_prompt_60s_face_redo.mp4`.

```mermaid
flowchart TD
    A["1. Generate<br/>LTX 2.5 + personal_lora<br/>640x352, 16 fps, 60 s"] --> B["2. LatentSync 1.6<br/>redraw the mouth from the audio<br/>640x352, 25 fps"]
    B --> C["3. SeedVR2 7B<br/>sharpen and upscale x3<br/>1920x1056, 25 fps"]
    C --> D["4. Face crop-and-redo<br/>crop 704 px, enlarge to 1024 px,<br/>re-render with LTX 2.5 + LoRA"]
    D --> E["5. Paste the face back<br/>soft oval mask, original audio"]
    E --> F["6. Side-by-side video"]
```

| Step | File | Runs in | Time (RTX 4090) |
|---|---|---|---|
| 1 | `1_generate_60s_api.json` | ComfyUI | 2 min |
| 2 | `2_latentsync_requirements_windows.txt` | its own Python 3.10 environment | about 10 min |
| 3 | `3_seedvr2_upscale_api.json`, run by [`upscale_long.py`](../../36_seedvr2_upscaler/upscale_long.py) | ComfyUI | 30 min |
| 4-5 | `4_face_redo_api.json`, run by [`face_redo.py`](../face_redo.py) | ComfyUI | about 9 min |
| 6 | [`side_by_side_3way.py`](../side_by_side_3way.py) | Python | a few min |

The three `.json` files are the graphs ComfyUI ran, read back from the rendered videos. Only the input and output file
names were changed. They are in API format, like the ones in [`comfyui/`](../../../../comfyui). Files 3 and 4 process
**one piece** of the video; the scripts do the cutting, joining and pasting.

## 1. Generate the 60 s video

One prompt, one take: 961 frames at 16 fps, 640x352.

- LTX 2.5 22B distilled int8, `personal_lora` at 1.0, seed 42.
- 8 distilled sigmas, `euler_ancestral`, CFG 1 for video and audio.
- The anchor image is pinned to the first and last frame at strength 1.0. It is `ANCHOR_v4.png`, stored here as
  [`narrator_quiz_and_explainer.png`](../../../../anchor_images/narrator_quiz_and_explainer.png).
- The full prompt is in the `.json`: a fixed description of the seat and room, then each gesture followed by
  `He says "..."`.

The voice comes from this step and is never changed later. It says every line, but loops for about 10 s (38-48 s). None of
the later steps fix that.

## 2. LatentSync 1.6: redraw the mouth

Setup on Windows, outside ComfyUI (its packages clash with ComfyUI's Python 3.13):

1. Clone [bytedance/LatentSync](https://github.com/bytedance/LatentSync) (commit `a229c39` was used) and make a Python 3.10
   environment.
2. Install `2_latentsync_requirements_windows.txt`.
3. insightface 0.7.3 needs a C++ compiler. Without one, set `ext_modules=[]` in its `setup.py`, install it from source, and
   wrap its `mesh_core_cython` imports in `try/except`. That part is not used here.
4. Put an `ffmpeg.exe` on the PATH.
5. Download `latentsync_unet.pt` and `whisper/tiny.pt` from
   [ByteDance/LatentSync-1.6](https://huggingface.co/ByteDance/LatentSync-1.6) into `checkpoints/`.

```
ffmpeg -i step1.mp4 -vn -ac 1 -ar 16000 audio.wav
python -m scripts.inference --unet_config_path configs/unet/stage2_512.yaml \
  --inference_ckpt_path checkpoints/latentsync_unet.pt --inference_steps 20 --guidance_scale 1.5 \
  --enable_deepcache --seed 1247 --video_path step1.mp4 --audio_path audio.wav --video_out_path step2.mp4
```

For videos longer than about a minute, cut them into 60 s pieces first. A single 4-minute run filled the 24 GB card and slowed
to a crawl.

## 3. SeedVR2: sharpen and upscale

Models and settings are in [experiment 36](../../36_seedvr2_upscaler). The video is cut into 241-frame pieces with a 16-frame
overlap and joined with crossfades.

```
python upscale_long.py step2.mp4 step3.mp4 3
```

## 4-5. Face crop-and-redo, then paste back

```
python face_redo.py step3.mp4 step4.mp4 --sigmas "0.725, 0.4219, 0.0" --box 931,500,704
```

`--box` is the face centre (x, y) and the box size in pixels, so set it for each video. The head has to stay inside the
box, because it does not follow the face.

## 6. Side-by-side

```
LABELS="Original (640x352)|LatentSync + SeedVR2|+ face crop-and-redo" python side_by_side_3way.py step1.mp4 step3.mp4 step4.mp4 out.mp4
```

## Limits

- Results were judged by eye on sample frames. Lip sync was not measured.
- Step 4 redraws the face, so mouth shapes and blinks can differ from step 3.
