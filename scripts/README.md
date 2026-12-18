# Scripts

These are the scripts used to make the full videos with LTX 2.5 and the LoRA in ComfyUI.

## Folders

- `render/` - make the clips in ComfyUI
  - `ltx.py` - sends LTX 2.5 jobs to ComfyUI with the LoRA and copies the results back
  - `sweep.py` - runs a list of settings through ComfyUI and scores each one
  - `make_clips.py` - renders the script line by line, with and without the anchor image
  - `lines.json` - the script lines, prompts and seeds used by `make_clips.py`
- `scoring/` - check each take
  - `score.py` - face and mouth sharpness, flicker, mouth motion
  - `facegrid.py` - face crops side by side to check likeness
  - `asr.py` - Whisper transcript and word error against the script line
  - `judge.py` - picks the best take for each line
- `assembly/` - build the full video
  - `grade.py` - small colour fix (magenta lips, pink tint, light sharpen)
  - `slides.py` - slide frames for the presentation videos
  - `compose.py` - joins the clips with a short ease and audio fade
  - `join_clips.py` - plain cut join, used for the anchor vs no-anchor videos
  - `side_by_side.py` - anchor and no-anchor videos next to each other
- `analysis/`
  - `joins.py` - measures how much the picture jumps at each join

## Order

1. Render takes: `ltx.py` / `make_clips.py`
2. Score: `score.py`, `asr.py` (and `facegrid.py` to look at faces)
3. Pick: `judge.py`
4. Grade: `grade.py`
5. Join: `compose.py` (or `join_clips.py` for plain cuts)
6. Measure joins: `joins.py`

ComfyUI has to be running on `127.0.0.1:8188` for the render scripts. `asr.py` needs `transformers` and `torch`, `score.py` needs `opencv-python`, and the join scripts need `av`, `numpy` and `Pillow`. `joins.py` needs `ffmpeg` on the path.
