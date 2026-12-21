# 38 - Face crop-and-redo on the 60 s single-prompt video

The mouth stays soft because the face is small in the frame, so the model has few pixels to draw it with. This test
cuts out the face, enlarges it, re-renders it with LTX 2.5 and the LoRA, and pastes it back.

## Video

`single_prompt_60s_face_redo.mp4` - three panels: original (640x352) | LatentSync 1.6 then SeedVR2 | the same video
with the face redone. Mouth close-ups are underneath.

## Steps

1. Start from the 60 s single-prompt video after LatentSync 1.6 (experiment 37) and then SeedVR2 x3 (experiment 36):
   1920x1056, 25 fps. This is the reverse of the order shown in experiment 37; the lips came out crisper this way.
2. Cut a fixed 704x704 box around the face. The face centre moves only about 20 px, so no tracking is needed.
3. Enlarge the box to 1024x1024.
4. Re-render it video-to-video: LTX 2.5 distilled int8, `personal_lora` 1.0, sigmas `0.725, 0.4219, 0.0`, euler,
   CFG 1/1, seed 42, with the original audio frozen as a guide. It runs in 241-frame pieces with 16-frame crossfades.
5. Shrink it back and blend it in with a soft oval mask, then put the original audio back.

```
python face_redo.py in.mp4 out.mp4 --sigmas "0.725, 0.4219, 0.0" --box 931,500,704
```

## Results

Judged by eye on sample frames. Lip sync was not measured.

- The lip outline is crisper and the teeth show more. No visible seam in the frames checked.
- Starting at sigma 0.4219 changed very little, so 0.725 was used.
- At 0.725 the redo can change the mouth shape from the LatentSync version (for example, open instead of closed), so
  check the lip sync by watching the video.
- The lips come out a little pinker, and fast mouth movement is still slightly soft.
- The redo took about 9 min for 60 s on an RTX 4090, not counting LatentSync and SeedVR2.

## Full workflow

Every step from the prompt to this video, with the ComfyUI files: [`workflow/`](workflow).

## Scripts

- `face_redo.py` - the crop, re-render and paste-back, through the ComfyUI API. The ComfyUI folder path is set at the top.
- `side_by_side_3way.py` - builds the comparison video; panel names come from the `LABELS` variable.
