# 34. Real photo as the anchor, LoRA off vs on

**Goal:** pin a real photo of Manish to the first and last frame and turn the personal LoRA off. How much of his look
does plain LTX 2.5 keep from the photo alone, and what does the LoRA still add? This is the route for using someone
else's photo (for example a professor's) without training a LoRA for them.

**Reel:** [`lora_off_vs_on.mp4`](lora_off_vs_on.mp4): 3 takes with the LoRA off, then 3 takes with the LoRA on, labelled.

## Reference image

![Anchor photo](anchor_real_photo.png)

[`anchor_real_photo.png`](anchor_real_photo.png) (704x1280) is a real frame, not a generated one: training clip
video 19, frame 213, from his phone recording. The full original 1080x1920 frame is
[`real_frame_video19_f213_full.png`](real_frame_video19_f213_full.png). It was picked from candidates across 10 clips:
front facing, eyes open, mouth closed, no hands in front of the body. The anchor images used in the other experiments
were made with the LoRA, so they were not used here.

## Setup

| Setting | Value |
|---|---|
| Model | LTX 2.5 22B distilled (int8) + Gemma 4 12B text encoder, single stage |
| Size | 704x1280 portrait (the real clips are vertical phone videos, so a 1280x704 crop could not show head and shoulders), 30 fps, 201 frames (6.7 s) |
| Sampling | 8 distilled steps (manual sigmas), LTXVDualCFGGuider CFG 1 / 1 |
| Anchor | `anchor_real_photo.png` on the first AND last frame (LTXVAddGuide frame 0 and -1), strength 1.0 |
| Seeds | 42 and 7 (euler_ancestral), 123 (euler) |
| LoRA | off (strength 0, loader node left out) vs `personal_lora.safetensors` at 1.0 |

Prompt with the LoRA off (the look is described in words, no name):

```
A man with messy black hair, a thin mustache and a small chin beard, in a plain white t-shirt, sits in the middle of the webcam frame, facing the camera, head and shoulders in view. He smiles and says "Hi everyone, this video was made from a single photo, with no personal model at all."
```

Prompt with the LoRA on (the usual wording):

```
Manish, bareheaded in a plain white t-shirt, sits in the middle of the webcam frame, facing the camera, head and shoulders in view. Manish smiles and says "Hi everyone, this video was made from a single photo, with no personal model at all."
```

Workflows (ComfyUI API format, filled in with the seed 42 takes):
[`workflow_lora_off_api.json`](workflow_lora_off_api.json) and [`workflow_lora_on_api.json`](workflow_lora_on_api.json).
They are the anchored talking-head workflow (`comfyui/ltx25_anchored_talking_head_api.json`) with these values; the
LoRA-off one has no LoRA loader. Put `anchor_real_photo.png` in ComfyUI's `input` folder before running them.

Scoring: Whisper word error, mouth motion, flicker, face sharpness, share of near-still frames, and CLIP likeness of the
face crop against the real anchor photo (start / lowest point in the middle / end).

## Results

| Take | LoRA | Render s | Word error | Mouth motion | Flicker | Face sharpness | Near-still frames | Likeness start / middle / end |
|---|---|---|---|---|---|---|---|---|
| nolora_6s_s42 | 0 | 90 | 0.00 | 3.85 | 0.83 | 89 | 22% | 0.98 / 0.91 / 0.98 |
| nolora_6s_s7 | 0 | 75 | 0.00 | 3.56 | 0.93 | 90 | 28% | 0.99 / 0.89 / 0.99 |
| nolora_6s_s123 | 0 | 75 | 0.00 | 2.14 | 0.90 | 94 | 26% | 0.98 / 0.92 / 0.98 |
| lora_6s_s42 | 1.0 | 96 | 0.00 | 2.71 | 1.21 | 86 | 10% | 0.97 / 0.91 / 0.96 |
| lora_6s_s7 | 1.0 | 78 | 0.00 | 3.24 | 1.30 | 78 | 8% | 0.98 / 0.90 / 0.97 |
| lora_6s_s123 | 1.0 | 78 | 0.00 | 3.04 | 1.36 | 80 | 6% | 0.96 / 0.92 / 0.97 |

Start and end likeness are high by construction, because those frames are pinned to the photo.

![Face crops of the real frames next to every take](face_sheet.jpg)

[`face_sheet.jpg`](face_sheet.jpg): face crops of the real frames next to the takes.

1. **The photo alone carries the look over a short clip.** With the LoRA off every take is clearly Manish: hair,
   mustache, chin beard, face shape and the white t-shirt all come from the photo. Mid-clip likeness is 0.89-0.92 with
   the LoRA off and 0.90-0.92 with it on. By eye the LoRA-off faces are as close to the real frames as the LoRA ones;
   the LoRA takes have slightly pinker, fuller lips, the LoRA-off takes are slightly sharper.
2. **All words correct in every take** (word error 0.00), with and without the LoRA.
3. **The voice is not his without the LoRA.** The base model has never heard Manish, so with the LoRA off the voice is
   one the model makes up. With the LoRA on it is the voice the LoRA learned from his clips.
4. **Without the LoRA the face moves less naturally.** 22-28% of frames are near-still with the LoRA off vs 6-10% with
   it on: the plain model holds the photo pose for longer before it talks, while the LoRA talks the way Manish does from
   the start. Flicker is lower with the LoRA off (0.83-0.93 vs 1.21-1.36), partly for the same reason.
5. **20 s takes (LoRA off, not in the reel):** with only the two ends pinned, likeness dips to 0.85-0.88 between about
   5 and 12 s and returns to 0.98 at the end. The drift is expression and mouth shape, not a change into another person.
   All words were still correct.
6. **Render time** is the same with or without the LoRA: 75-96 s for a 6.7 s take at 704x1280 on the RTX 4090
   (324-339 s for the 20 s takes).

## Conclusion

A single real photo on the first and last frame gives the face and look for a short clip with no training, so a
photo of another person would give a video that looks like them. It does not give their voice (that needs a separate
voice clone, then lip sync to that audio with `comfyui/ltx25_lipsync_to_audio_api.json`) or their natural way of
talking. For long videos, 10-20 s blocks joined on the same photo are the safe length. The LoRA is what adds the real
voice and the more natural motion.

## Files

- `lora_off_vs_on.mp4` (+ `.txt`): the reel, 3 LoRA-off takes then 3 LoRA-on takes
- `clips/`: the 6 takes, each with `.json` (exact settings) and `.txt` (prompt + settings)
- `anchor_real_photo.png`, `real_frame_video19_f213_full.png`: the reference image and the frame it was cut from
- `workflow_lora_off_api.json`, `workflow_lora_on_api.json`: the ComfyUI graphs
- `face_sheet.jpg`: face crops of the real frames next to the takes
