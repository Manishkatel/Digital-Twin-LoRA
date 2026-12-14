# Manish Digital-Twin LoRAs

Three character LoRAs, for LTX-Video 2.5, LTX-Video 2.3 and Wan 2.1, that turn a line of text into a video of Manish
saying it. The LTX LoRAs make his voice together with the picture; the Wan LoRA makes silent video. The LTX 2.5 LoRA
was used to make the ten finished videos below, each one built from many short generated clips joined together.

## Finished videos

Ten finished videos made with the LTX 2.5 LoRA. Every shot of Manish in them is generated, voice included. Click a
picture to open the video (with sound). Each video's folder in
[`production_ready_videos/`](ltx25-audio-video-lora/production_ready_videos) also has its script, the prompt of every
clip and the clips themselves.

| | |
|:---:|:---:|
| [<img src="ltx25-audio-video-lora/images/thumbnails/01_construction_safety_v1.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/01_construction_safety_v1/01_construction_safety_v1.mp4)<br>**01. Construction safety talk**, 1:25<br>Narrator over slides | [<img src="ltx25-audio-video-lora/images/thumbnails/02_construction_safety_v2.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/02_construction_safety_v2/02_construction_safety_v2.mp4)<br>**02. Construction safety talk, v2**, 1:35<br>The same talk with natural pauses between lines |
| [<img src="ltx25-audio-video-lora/images/thumbnails/03_safety_quiz.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/03_safety_quiz/03_safety_quiz.mp4)<br>**03. Safety quiz**, 3:01<br>Interactive quiz "Spot the Safe Choice" | [<img src="ltx25-audio-video-lora/images/thumbnails/04_what_is_a_lora.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/04_what_is_a_lora/04_what_is_a_lora.mp4)<br>**04. What is a LoRA?**, 3:10<br>Explainer |
| [<img src="ltx25-audio-video-lora/images/thumbnails/05_hard_hat_talk_podcast.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/05_hard_hat_talk_podcast/05_hard_hat_talk_podcast.mp4)<br>**05. Hard Hat Talk podcast**, 1:41<br>Two of him on a split-screen call | [<img src="ltx25-audio-video-lora/images/thumbnails/06_hard_hat_talk_reacts.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/06_hard_hat_talk_reacts/06_hard_hat_talk_reacts.mp4)<br>**06. Hard Hat Talk reacts**, 1:16<br>The host reacts to generated safety "fail" scenes |
| [<img src="ltx25-audio-video-lora/images/thumbnails/07_site_news_tonight.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/07_site_news_tonight/07_site_news_tonight.mp4)<br>**07. Site News Tonight**, 1:23<br>TV news bulletin with an anchor and a field reporter | [<img src="ltx25-audio-video-lora/images/thumbnails/08_safety_walk_vlog.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/08_safety_walk_vlog/08_safety_walk_vlog.mp4)<br>**08. Safety walk vlog**, 1:22<br>Walk-and-talk |
| [<img src="ltx25-audio-video-lora/images/thumbnails/09_night_before_inspection.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/09_night_before_inspection/09_night_before_inspection.mp4)<br>**09. Night before inspection**, 1:18<br>3D cartoon story | [<img src="ltx25-audio-video-lora/images/thumbnails/10_wheres_my_helmet.jpg" width="400">](ltx25-audio-video-lora/production_ready_videos/10_wheres_my_helmet/10_wheres_my_helmet.mp4)<br>**10. Where's my helmet?**, 0:50<br>Kids cartoon with a baby voice |

## How to use these LoRAs

Everything runs in [ComfyUI](https://github.com/comfyanonymous/ComfyUI) with core nodes only, so there are no custom
nodes to install. Everything here was tested on ComfyUI 0.42.5 with an NVIDIA RTX 4090 (24 GB).

1. Install ComfyUI.
2. Download the base model files for the LoRA you want (table below) and put them in the matching `ComfyUI/models/`
   folders.
3. Put the LoRA file in `ComfyUI/models/loras/`. The LoRA weights are not in this repository,
   for privacy reasons.
4. Open the workflow: drag its `.json` file from the LoRA's `comfyui/` folder into the ComfyUI window.
5. Write the line Manish should say and press Run.

| | LTX 2.5 | LTX 2.3 | Wan 2.1 |
|---|---|---|---|
| LoRA file | `personal_lora.safetensors` | `lip_sync_lora.safetensors` | `my_first_lora_v1.safetensors` |
| Workflow | [`ltx25_anchored_talking_head.json`](ltx25-audio-video-lora/comfyui/ltx25_anchored_talking_head.json) (plus 3 others) | [`ltx23_lipsync_lora.json`](ltx23-audio-video-lora/comfyui/ltx23_lipsync_lora.json) | [`lip_sync_lora.json`](wan21-video-lora/comfyui/lip_sync_lora.json) |
| Diffusion model | `ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors` | `ltx-2.3-22b-dev.safetensors` (fp8_e4m3fn) | `wan2.1_t2v_1.3B_fp16.safetensors` |
| Text encoder | `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` | `gemma_3_12B_it_bf16.safetensors` | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` |
| VAE | `ltx-2.5-video-vae-bf16.safetensors`, `ltx-2.5-audio-vae-bf16.safetensors` | `ltx-2.3_video_vae_bf16.safetensors`, LTX audio VAE | `wan_2.1_vae.safetensors` |
| LoRA strength | 1.0 | 1.0 | 1.3 |
| Sampling | euler_ancestral, 8 distilled steps, CFG 1 / 1 | Euler, 30 steps, CFG 4 | uni_pc / simple, 30 steps, CFG 4.5, shift 8 |
| Size | 1280x704, 30 fps | 864x480, 81 frames, 16 fps | 832x480, 33 frames, 16 fps |
| Output | video with voice | video with voice | silent video |

The full list of model paths for each LoRA is in its section further down:
[LTX 2.5](#1-ltx-25-personal-lora), [LTX 2.3](#2-ltx-23-lip-sync-lora), [Wan 2.1](#3-wan-21-lip-sync-lora).

### Prompt format

Every LoRA was trained on captions written as `Manish says "<spoken line>"`. Keeping that form in the prompt gives the
best likeness and lip sync. For LTX 2.5, describe the shot first, then the action, then the line:

```
Webcam video. Manish sits at home in front of a plain cream wall, facing the camera, framed from the chest up.
He wears a plain white T-shirt. Soft natural indoor light. Manish smiles and talks to the camera.
He says "Hi, I'm Manish. Welcome to my channel."
```

In the LTX 2.3 workflow, type only the words (no quotes) in the SPOKEN LINE box; the workflow wraps them as
`Manish says "<your words>"`. In the LTX 2.5 workflows, edit the text of the positive prompt node.

## Reproducing the videos

The finished videos are 50 seconds to 3 minutes long, but the model can only make a few seconds at a time. So none of
them is a single render. Each one is many short clips, one spoken line each (about 4 to 11 seconds), generated
separately and then joined.

The key to making the joins invisible is the **anchor image**: one still picture of Manish pinned to the **first and
the last frame** of every clip. Every clip starts on that picture, talks and moves freely in the middle, and comes back
to the same picture at the end. When the clips are placed back to back, the last frame of one clip and the first frame
of the next are the same image, so there is no visible cut. The anchors used are in
[`anchor_images/`](ltx25-audio-video-lora/anchor_images), with a table of which video used which.

### What you need

- ComfyUI with LTX 2.5 distilled (int8), the Gemma 4 12B text encoder and the LTX 2.5 video and audio VAEs, as in the
  [LTX 2.5 section](#1-ltx-25-personal-lora).
- The personal LoRA in `models/loras/` (not included in this repository).
- The anchor image for the video, copied into `ComfyUI/input/`.
- The workflow [`ltx25_anchored_talking_head.json`](ltx25-audio-video-lora/comfyui/ltx25_anchored_talking_head.json).

### The workflow, part by part

| Part | What it does | Setting used |
|---|---|---|
| Load LTX 2.5 + Personal LoRA | Loads the video model and adds Manish's face, movement and voice | LTX 2.5 22B distilled int8, LoRA 1.0 |
| Text encoder, Prompt, Negative prompt | Turns the prompt into conditioning for the model | Gemma 4 12B |
| Conditioning | Tells the model the frame rate so mouth and speech move at the right speed | 30 fps |
| Video size / length, Audio latent | The empty video and soundtrack to be filled in; the voice is generated with the picture | 1280x704, 8k+1 frames |
| Anchor image, Resize, Preprocess | Loads the anchor and prepares it like a video frame | lanczos, compression 18 |
| Pin first frame, Pin last frame | Pins the anchor at frame 0 and at the last frame | strength 1.0 at both ends |
| Join video + audio latents | Generates picture and sound together, which keeps the lips in sync | |
| Guider, Sampler, Sigmas, Seed | How strongly the prompt is followed, the sampler and the 8 distilled steps | CFG 1 / 1, 8 steps |
| Sample, Split video / audio, Remove guide frames | Runs the generation, then separates picture and sound and drops the helper frames | |
| Decode video (tiled), Decode audio, Create video, Save Video | Turns the result into an MP4 with sound | 30 fps, H.264 |

### Step by step

1. **Write the script and split it into lines.** One line becomes one clip. Lines of 10 to 16 words (4 to 7 seconds)
   work best; up to 11 seconds still worked. Reword words his generated voice says unclearly (for example "cable"
   instead of "cord").
2. **Work out each clip's length.** Seconds = words / 2.6 + 0.9. LTX needs 8k+1 frames, so at 30 fps a 6-second line
   becomes 185 frames.
3. **Write one prompt per line.** A fixed pose description, then one action, then the words:

   ```
   Manish sits in the middle of the webcam frame, facing the camera, head and shoulders in view. Manish smiles,
   waves, then raises his eyebrows. He says "Hey everyone, I'm Manish. And here's the fun part: this isn't really me talking."
   ```

   Quiet pause clips use "pauses silently with his mouth closed, smiles slightly".
4. **Render 3 takes per line**: seeds 42 and 7 with euler_ancestral, and seed 123 with euler.
5. **Pick the best take.** Run Whisper speech-to-text on each take and keep the one with the fewest word errors. If
   that is a tie, prefer more mouth motion, then less flicker.
6. **Fix the colour.** LTX 2.5 makes the lips slightly magenta; a small colour pass pulls them back to a natural red
   and adds a mild warm white balance.
7. **Join the clips.** Put the picked clips back to back in script order, with no gap. Ease the first 4 frames of each
   clip in from the last frame of the previous one, and give each clip's audio a very short fade in and out so the
   joins do not click. Insert the pause clips between slides or before an answer.
8. **Add the graphics.** Slides, captions, name bars and tickers were drawn in Python and laid over or around the
   clips; the model cannot write readable text on screen.

Every finished video in [`production_ready_videos/`](ltx25-audio-video-lora/production_ready_videos/) has a `_prompts.txt` listing its clips in play order with
their full prompts, and a `clips/` folder with every clip and its `.json` settings record (prompt, seed, size,
frames, LoRA, anchor), for example [`03_safety_quiz/clips/`](ltx25-audio-video-lora/production_ready_videos/03_safety_quiz/clips). To render one clip again,
open the workflow and enter the values from its `.json`. To join clips without the original editing scripts, any video
editor works, or ffmpeg:

```
# list.txt
file '01_L01_s123.mp4'
file '02_L02_s42.mp4'
file '03_P3_s42.mp4'

ffmpeg -f concat -safe 0 -i list.txt -c:v libx264 -crf 18 -c:a aac out.mp4
```

## Sample clips

Four single clips from each LoRA, each made from one prompt in one render. The previews are short silent GIFs;
click one to open the full clip (the LTX clips have sound). The caption is the line the prompt asked for.

### LTX 2.5

Video with voice, 8 sampling steps. Clips from the [33 experiments](ltx25-audio-video-lora/results/experiments/README.md).

<table>
<tr>
<td width="25%"><a href="ltx25-audio-video-lora/results/experiments/09_backgrounds/clips/9_backgrounds__cafe_s42.mp4"><img src="previews/ltx25_cafe.gif" width="200"></a></td>
<td width="25%"><a href="ltx25-audio-video-lora/results/experiments/03_facial_expressions/clips/3_faces__laugh_s42.mp4"><img src="previews/ltx25_laugh.gif" width="200"></a></td>
<td width="25%"><a href="ltx25-audio-video-lora/results/experiments/13_props_and_actions/clips/13_props__coffee_s7.mp4"><img src="previews/ltx25_coffee.gif" width="200"></a></td>
<td width="25%"><a href="ltx25-audio-video-lora/results/experiments/08_languages/clips/8_languages__spanish_s123.mp4"><img src="previews/ltx25_spanish.gif" width="200"></a></td>
</tr>
<tr>
<td width="25%" align="center"><sub>In a cafe: &quot;Hi, I'm Manish. Welcome to my channel.&quot;</sub></td>
<td width="25%" align="center"><sub>A big laugh: &quot;Ha ha, no way! That's so funny.&quot;</sub></td>
<td width="25%" align="center"><sub>Sips coffee: &quot;Okay, now I'm awake.&quot;</sub></td>
<td width="25%" align="center"><sub>In Spanish: &quot;Hola, me llamo Manish. Mucho gusto.&quot;</sub></td>
</tr>
</table>

### LTX 2.3

Video with voice, 864x480, 30 steps.

<table>
<tr>
<td width="25%"><a href="ltx23-audio-video-lora/results/result_1.mp4"><img src="previews/ltx23_result_1.gif" width="200"></a></td>
<td width="25%"><a href="ltx23-audio-video-lora/results/result_3.mp4"><img src="previews/ltx23_result_3.gif" width="200"></a></td>
<td width="25%"><a href="ltx23-audio-video-lora/results/result_4.mp4"><img src="previews/ltx23_result_4.gif" width="200"></a></td>
<td width="25%"><a href="ltx23-audio-video-lora/results/result_5.mp4"><img src="previews/ltx23_result_5.gif" width="200"></a></td>
</tr>
<tr>
<td width="25%" align="center"><sub>&quot;I got lots of classes today, so I will see you all in the evening.&quot;</sub></td>
<td width="25%" align="center"><sub>&quot;Welcome to my LinkedIn guys.&quot;</sub></td>
<td width="25%" align="center"><sub>&quot;Hello guys, I am Manish Katel&quot;</sub></td>
<td width="25%" align="center"><sub>&quot;Today I am going to show you my new project.&quot;</sub></td>
</tr>
</table>

### Wan 2.1

Silent video, 832x480, 30 steps.

<table>
<tr>
<td width="25%"><a href="wan21-video-lora/results/result_1.mp4"><img src="previews/wan21_result_1.gif" width="200"></a></td>
<td width="25%"><a href="wan21-video-lora/results/result_3.mp4"><img src="previews/wan21_result_3.gif" width="200"></a></td>
<td width="25%"><a href="wan21-video-lora/results/result_4.mp4"><img src="previews/wan21_result_4.gif" width="200"></a></td>
<td width="25%"><a href="wan21-video-lora/results/result_5.mp4"><img src="previews/wan21_result_5.gif" width="200"></a></td>
</tr>
<tr>
<td width="25%" align="center"><sub>&quot;Welcome to my portfolio website.&quot;</sub></td>
<td width="25%" align="center"><sub>&quot;This is a beautiful world&quot;</sub></td>
<td width="25%" align="center"><sub>&quot;I got a wonderful life.&quot;</sub></td>
<td width="25%" align="center"><sub>&quot;Video model takes lots of resources.&quot;</sub></td>
</tr>
</table>

---

## What this project is

A **LoRA** is a small add-on file that teaches a big video model something new without retraining the whole model.
Here, each LoRA teaches a video model one person: **Manish**, his face, the way he moves and (for LTX) his voice.

You write the line he should say, and the model makes the video:

```
Manish says "I am doing my assignment today."
```

<div align="center">

[![What is a LoRA? Watch the explainer](ltx25-audio-video-lora/images/thumbnails/04_what_is_a_lora.jpg)](ltx25-audio-video-lora/production_ready_videos/04_what_is_a_lora/04_what_is_a_lora.mp4)

**See it first:** in this explainer, every word Manish says and every frame of him was made by the LTX 2.5 LoRA.
Click the picture to watch it with sound.

</div>

The project has three LoRAs. LTX 2.5 is the main result. The project began with Wan 2.1 and moved on to LTX 2.3
before reaching it:

1. **LTX 2.5 LoRA**: the main result. A 22B model that makes the video and his voice together, trained for 10,000 steps.
   It is fast, looks like a real webcam, and was good enough to make **10 finished videos** (talks, a quiz, a podcast,
   a news show, cartoons).
2. **LTX 2.3 LoRA**: the second try. The same kind of 22B model, making the **video and his voice together** in one pass.
3. **Wan 2.1 LoRA**: where the project began. A small 1.3B model, silent video of Manish mouthing the words.

At the end, the [comparison](#comparison-and-evaluation) shows how the models were measured against each other and why
LTX 2.5 was chosen for the finished videos.

## The three LoRAs at a glance

| | [1. LTX 2.5](#1-ltx-25-personal-lora) | [2. LTX 2.3](#2-ltx-23-lip-sync-lora) | [3. Wan 2.1](#3-wan-21-lip-sync-lora) |
|---|---|---|---|
| **Base model** | LTX-Video 2.5 22B (trained on dev, run on distilled) | LTX-Video 2.3 22B dev | Wan 2.1 T2V 1.3B |
| **Output** | Video **+ voice** | Video **+ voice** | Video only (silent) |
| **LoRA rank** | 32 | 32 | 16 |
| **Training steps** | 10,000 | 3,000 | 3,000 |
| **Dataset** | 19 clips | 19 clips | 13 clips |
| **Sampling** | 8 steps, CFG 1 / 1 | 30 steps, CFG 4 | 30 steps, CFG 4.5 |
| **Typical output** | 1280x704, 30 fps, up to 20 s | 864x480, 81 frames, 16 fps | 832x480, 33 frames, 16 fps |
| **What came out of it** | 33 experiments, 10 finished videos | 6 sample clips | 6 sample clips |
| **Folder** | [`ltx25-audio-video-lora/`](ltx25-audio-video-lora) | [`ltx23-audio-video-lora/`](ltx23-audio-video-lora) | [`wan21-video-lora/`](wan21-video-lora) |

## Contents

- [Finished videos](#finished-videos)
- [How to use these LoRAs](#how-to-use-these-loras)
- [Reproducing the videos](#reproducing-the-videos)
- [Sample clips](#sample-clips)
- [What this project is](#what-this-project-is)
- [Repository guide](#repository-guide)
- [1. LTX 2.5 personal LoRA](#1-ltx-25-personal-lora)
- [2. LTX 2.3 lip-sync LoRA](#2-ltx-23-lip-sync-lora)
- [3. Wan 2.1 lip-sync LoRA](#3-wan-21-lip-sync-lora)
- [Comparison and evaluation](#comparison-and-evaluation)
- [Known limitations](#known-limitations)
- [Notes](#notes)
- [Citation](#citation)

## Repository guide

Every LoRA folder follows the same layout, so once you know one you know them all.

```
Digital-Twin-LoRA/
├── README.md                     # you are here
│
├── ltx25-audio-video-lora/       # 1. LTX 2.5 LoRA (video + voice, main result)
│   ├── comfyui/                  ComfyUI workflows (+ a .txt explaining each one)
│   ├── dataset/                  the training clips and their captions
│   ├── images/                   training screenshots, loss graph, workflow screenshots
│   ├── training/                 ai-toolkit training config (+ log / samples)
│   ├── results/                  videos made with the LoRA
│   │   ├── experiments/          33 capability tests (LTX 2.5 only)
│   │   ├── benchmarks/           render-time measurements (LTX 2.5 only)
│   │   └── settings_sweeps/      how the final settings were picked (LTX 2.5 only)
│   ├── production_ready_videos/  10 finished videos (LTX 2.5 only)
│   └── anchor_images/            the start / end pictures pinned to clips (LTX 2.5 only)
│
├── ltx23-audio-video-lora/       # 2. LTX 2.3 LoRA (video + voice)
├── wan21-video-lora/             # 3. Wan 2.1 LoRA (video only)
│
├── comparison/                   LTX 2.3 vs LTX 2.5 measurements
└── previews/                     short GIF previews used in the Sample clips section
```

| Folder | What you will find | Start with |
|---|---|---|
| `*/comfyui/` | The ComfyUI workflow(s) for that LoRA | drag the `.json` into ComfyUI |
| `*/dataset/` | The talking clips the LoRA learned from, each with a caption `.txt` | the caption examples in this README |
| `*/training/` | The exact ai-toolkit config used to train | `*.yaml` / `*.json` |
| `*/images/` | Pictures used in this README | |
| `*/results/` | Generated videos; each video has a `.txt` with its prompt and settings | the result tables below |
| [`ltx25-audio-video-lora/production_ready_videos/`](ltx25-audio-video-lora/production_ready_videos) | Finished videos with their script, prompts and every clip used | [its README](ltx25-audio-video-lora/production_ready_videos/README.md) |
| [`ltx25-audio-video-lora/anchor_images/`](ltx25-audio-video-lora/anchor_images) | The 14 anchor pictures pinned to the first / last frame of clips, and what each was used for | [its README](ltx25-audio-video-lora/anchor_images/README.md) |
| [`comparison/`](comparison) | Settings records, contact sheets and scores comparing LTX 2.3 and LTX 2.5 | [its README](comparison/README.md) |
| [`previews/`](previews) | 320 px GIF previews of the sample clips, each linking to its MP4 | the [Sample clips](#sample-clips) section |

---

## 1. LTX 2.5 personal LoRA

This LoRA makes video and voice at production quality. It was trained for 10,000 steps and used to make 10 finished videos.

### Overview

| | |
|---|---|
| **Base model** | LTX-Video 2.5 22B: trained on the dev model, run on the 8-step distilled model (int8) |
| **Output** | Video with his voice, 1280x704, 30 fps |
| **LoRA file** | `personal_lora.safetensors` (10,000 steps, not in the repo) |
| **Folder** | [`ltx25-audio-video-lora/`](ltx25-audio-video-lora), full details in [its README](ltx25-audio-video-lora/README.md) |

### What is in the folder

| Path | What it is |
|---|---|
| [`comfyui/`](ltx25-audio-video-lora/comfyui) | 4 workflows, each as a ready-to-open UI `.json`, an API `.json` and a `.txt` explaining it |
| [`dataset/character_lora_dataset/`](ltx25-audio-video-lora/dataset/character_lora_dataset) | Training dataset: 19 clips + captions |
| [`training/`](ltx25-audio-video-lora/training) | ai-toolkit config and the training log (loss every 250 steps) |
| [`anchor_images/`](ltx25-audio-video-lora/anchor_images) | The 14 anchor pictures pinned to clips, with what each was used for |
| [`images/`](ltx25-audio-video-lora/images) | Loss graph, workflow screenshots, video thumbnails |
| [`results/experiments/`](ltx25-audio-video-lora/results/experiments) | 33 experiments: what the LoRA can and cannot do |
| [`results/benchmarks/`](ltx25-audio-video-lora/results/benchmarks) | Render time by resolution, frame rate and steps |
| [`results/settings_sweeps/`](ltx25-audio-video-lora/results/settings_sweeps) | The tests that picked the final settings |
| [`production_ready_videos/`](ltx25-audio-video-lora/production_ready_videos) | 10 finished videos with scripts, prompts and every clip |

### Dataset

19 clips recorded for the LTX 2.5 LoRA. This is a different set from the LTX 2.3 dataset. The clips are unzipped in
[`dataset/character_lora_dataset/`](ltx25-audio-video-lora/dataset/character_lora_dataset), each with a caption such as `Manish says "<spoken line>"`.

### Training

Trained with [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit).

| Setting | Value |
|---|---|
| Network | LoRA, rank 32 / alpha 32, conv 16 / 16 |
| Steps | 10,000 (batch size 1), checkpoint every 250 |
| Learning rate | 1e-4, AdamW 8-bit, weight decay 1e-4 |
| Quantization | qfloat8 (model and text encoder) |
| Buckets | 512 / 768 / 1024, 24 fps, 73 to 169 frames |
| Caption dropout | 0.05 |
| Audio | trained together with the video (`do_audio: true`) |

![LTX 2.5 training loss](ltx25-audio-video-lora/images/training_loss.png)

The overall loss falls from about 1.0 to about 0.4 and the audio loss from about 0.7 to about 0.15 over the 10,000
steps, so the voice was still improving near the end.

### ComfyUI workflows

All four use LTX 2.5 distilled (int8), the Gemma 4 12B text encoder, 8-step distilled sigmas and CFG 1 / 1.
Open the plain `.json` (UI format) in ComfyUI to get exactly the layout shown.

| Workflow | Used for |
|---|---|
| [`ltx25_anchored_talking_head`](ltx25-audio-video-lora/comfyui/ltx25_anchored_talking_head.json) | **Main one.** The same anchor image on the first AND last frame, so separate clips join with no visible cut. All narrators in the finished videos. |
| [`ltx25_text_to_video`](ltx25-audio-video-lora/comfyui/ltx25_text_to_video.json) | Plain text-to-video with speech: most experiments, vlog and story clips |
| [`ltx25_image_to_video`](ltx25-audio-video-lora/comfyui/ltx25_image_to_video.json) | First frame pinned to an image |
| [`ltx25_lipsync_to_audio`](ltx25-audio-video-lora/comfyui/ltx25_lipsync_to_audio.json) | Lip sync to a given audio file: the audio is kept, only the picture is made |

**Anchored talking head**

![Anchored talking-head workflow](ltx25-audio-video-lora/images/ltx25_anchored_talking_head.png)

<details>
<summary><b>Text to video</b></summary>

![Text-to-video workflow](ltx25-audio-video-lora/images/ltx25_text_to_video.png)

</details>

<details>
<summary><b>Image to video</b></summary>

![Image-to-video workflow](ltx25-audio-video-lora/images/ltx25_image_to_video.png)

</details>

<details>
<summary><b>Lip sync to a given audio</b></summary>

![Lip-sync-to-audio workflow](ltx25-audio-video-lora/images/ltx25_lipsync_to_audio.png)

</details>

**Final recipe:** LoRA 1.0, 1280x704, 30 fps, 8 steps, CFG 1 / 1, the same anchor at both ends (strength 1.0),
3 takes per line (seeds 42 and 7 with euler_ancestral, 123 with euler), best take picked by speech-to-text word
errors and sharpness / mouth-motion scores.

### Anchor images

An anchor image is a still picture pinned to the **first and last frame** of a clip, so every clip starts and ends on the
same pose and separate clips join with no visible cut. These are the pictures used. Full table with every use and the
original file names: [anchor images README](ltx25-audio-video-lora/anchor_images/README.md).

| | | | |
|:---:|:---:|:---:|:---:|
| <img src="ltx25-audio-video-lora/anchor_images/narrator_construction_safety_v1.png" width="160"><br><sub>safety talk v1</sub> | <img src="ltx25-audio-video-lora/anchor_images/narrator_construction_safety_v2.png" width="160"><br><sub>safety talk v2</sub> | <img src="ltx25-audio-video-lora/anchor_images/narrator_quiz_and_explainer.png" width="160"><br><sub>quiz, LoRA explainer, benchmarks</sub> | <img src="ltx25-audio-video-lora/anchor_images/webcam_room_experiments.png" width="160"><br><sub>experiments 1-8, 11</sub> |
| <img src="ltx25-audio-video-lora/anchor_images/podcast_host.png" width="110"><br><sub>podcast / reacts host</sub> | <img src="ltx25-audio-video-lora/anchor_images/podcast_site_guest.png" width="110"><br><sub>podcast site guest</sub> | <img src="ltx25-audio-video-lora/anchor_images/news_desk_anchor.png" width="160"><br><sub>news anchor</sub> | <img src="ltx25-audio-video-lora/anchor_images/news_field_reporter.png" width="160"><br><sub>news field reporter</sub> |
| <img src="ltx25-audio-video-lora/anchor_images/flf_test_real_frame.png" width="160"><br><sub>LTX 2.3 vs 2.5 test (A)</sub> | <img src="ltx25-audio-video-lora/anchor_images/flf_test_ltx23_generated_frame.png" width="160"><br><sub>LTX 2.3 vs 2.5 test (B)</sub> | <img src="ltx25-audio-video-lora/anchor_images/webcam_room_guide_strength_test.png" width="160"><br><sub>guide strength sweep</sub> | <img src="ltx25-audio-video-lora/anchor_images/cartoon_avatar_square.png" width="110"><br><sub>website avatar loops</sub> |

| Anchor | Used for |
|---|---|
| `narrator_construction_safety_v1` | Video 01 |
| `narrator_construction_safety_v2` | Video 02, sweep h1 |
| `narrator_quiz_and_explainer` | Videos 03 and 04, all benchmarks, sweeps h1 and k1, the anchored talking-head workflow |
| `webcam_room_experiments` | Experiments 01-08 and 11, the image-to-video workflow |
| `webcam_room_guide_strength_test` | Sweep g1 |
| `podcast_host`, `podcast_site_guest` | Videos 05 and 06 (host), video 05 (site guest) |
| `news_desk_anchor`, `news_field_reporter` | Video 07 |
| `flf_test_real_frame`, `flf_test_ltx23_generated_frame` | The LTX 2.3 vs 2.5 first + last frame test, sweep i1 |
| `cartoon_avatar_square`, `cartoon_avatar_wide`, `cartoon_avatar_blue_background` | Experiment 32 (website avatar loops) |

### Results: 33 experiments

Every experiment is a folder with a showcase video and every take, each with its exact prompt and settings.
Every spoken line was checked with Whisper speech-to-text. Full list: [experiments README](ltx25-audio-video-lora/results/experiments/README.md).

| Works well | Works with care | Does not work |
|---|---|---|
| Head movement, hand gestures, 12 facial expressions | Lighting changes (drop "webcam / cream wall" from the prompt) | Other people in the shot take his face |
| Whisper / loud voice, slow / fast speech, emotions in the voice | Cartoon versions (needs a balanced LoRA strength and a detailed style prompt) | Art styles (anime, oil, clay) at full LoRA strength turn back into real video |
| English and Spanish exact, Hindi close, Nepali close | Dancing blurs the face | Child and old-age versions |
| Backgrounds, clothing, framing, weather, time of day | True side profile becomes a 3/4 view | |
| Props, eating, drinking, guitar, walking, two of him in one frame | Shop-window reflection adds a second person | |
| Singing, long takes up to 20 s, close-ups, his name written on signs | | |
| Lip sync to a given song, looping website avatars | | |

### Results: finished videos

All 10 finished videos are shown at the [top of this page](#finished-videos).

---

## 2. LTX 2.3 lip-sync LoRA

This LoRA makes video and voice: the model makes the video and Manish's speech together, in one pass.

### Overview

| | |
|---|---|
| **Base model** | LTX-Video 2.3 22B dev |
| **Output** | Video with his voice, 864x480, 81 frames, 16 fps (MP4 with audio) |
| **LoRA file** | `lip_sync_lora.safetensors` (643 MB, not in the repo) |
| **Folder** | [`ltx23-audio-video-lora/`](ltx23-audio-video-lora) |

### What is in the folder

| Path | What it is |
|---|---|
| [`comfyui/ltx23_lipsync_lora.json`](ltx23-audio-video-lora/comfyui/ltx23_lipsync_lora.json) | ComfyUI workflow (text to video + audio) |
| [`training/lip_sync_lora.yaml`](ltx23-audio-video-lora/training/lip_sync_lora.yaml) | ai-toolkit training config |
| [`training/samples.zip`](ltx23-audio-video-lora/training/samples.zip) | Sample videos made every 250 steps during training |
| [`dataset/character_lora_dataset.zip`](ltx23-audio-video-lora/dataset/character_lora_dataset.zip) | Training dataset: 19 clips + captions |
| [`images/`](ltx23-audio-video-lora/images) | Training screenshot and workflow picture |
| [`results/`](ltx23-audio-video-lora/results) | 6 generated videos (`.mp4` with audio) with `.gif` previews |

### Dataset

19 short clips (`video_N.mp4`) of Manish talking to the camera, each with a caption file:

```
Manish says "Hello guys, I am Manish Katel"
Manish says "I made coffee for myself"
Manish says "I went to the walk and came back to my work again."
```

### Training

Trained with [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit) v0.13.43 on one **NVIDIA A100-SXM4-80GB**.

| Setting | Value |
|---|---|
| Network | LoRA, rank 32 / alpha 32 |
| Steps | 3,000 (batch size 1) |
| Learning rate | 1e-4, AdamW 8-bit |
| Frames | 81 frames at 16 fps |
| Audio | trained together with the video (`do_audio: true`) |
| Samples during training | 853x480 |

Sample prompts used during training: `Manish says "I am doing my assignment today."`,
`Manish says "I am tired right now."` and `Manish says "Training LoRA is hard."`

![LTX 2.3 training run](ltx23-audio-video-lora/images/training_screenshot.png)

### ComfyUI workflow

![LTX 2.3 ComfyUI workflow](ltx23-audio-video-lora/images/comfyui_workflow.png)

In the **SPOKEN LINE** box type only the words (no quotes); the workflow turns them into `Manish says "<your words>"`.
About 2 minutes per clip on an RTX 4090.

| Node | Setting |
|---|---|
| Diffusion model | `ltx-2.3-22b-dev.safetensors`, loaded as fp8_e4m3fn |
| LoRA | `lip_sync_lora.safetensors`, strength 1.0 |
| Text encoder | Gemma 3 12B |
| VAE | LTX 2.3 video VAE, LTX audio VAE |
| Size | 864x480, 81 frames, 16 fps |
| Sampler | Euler, 30 steps, LTXVScheduler, CFG 4 |

<details>
<summary><b>Model files to download</b></summary>

```
models/diffusion_models/ltx-2.3-22b-dev.safetensors
models/checkpoints/ltx-2.3-22b-dev.safetensors        (same file, used by the audio VAE / text encoder loaders)
models/loras/lip_sync_lora.safetensors
models/text_encoders/gemma_3_12B_it_bf16.safetensors
models/vae/ltx-2.3_video_vae_bf16.safetensors
```

</details>

### Results

Click a preview to open the video **with sound** (the GIF previews are silent).

| # | Spoken line | Preview |
|---|---|---|
| 1 | "I got lots of classes today, so I will see you all in the evening." | [![result 1](ltx23-audio-video-lora/results/result_1.gif)](ltx23-audio-video-lora/results/result_1.mp4) |
| 2 | "I am tired right now." | [![result 2](ltx23-audio-video-lora/results/result_2.gif)](ltx23-audio-video-lora/results/result_2.mp4) |
| 3 | "Welcome to my LinkedIn guys." | [![result 3](ltx23-audio-video-lora/results/result_3.gif)](ltx23-audio-video-lora/results/result_3.mp4) |
| 4 | "Hello guys, I am Manish Katel" | [![result 4](ltx23-audio-video-lora/results/result_4.gif)](ltx23-audio-video-lora/results/result_4.mp4) |
| 5 | "Today I am going to show you my new project." | [![result 5](ltx23-audio-video-lora/results/result_5.gif)](ltx23-audio-video-lora/results/result_5.mp4) |
| 6 | "Thank you so much for watching, see you next time." | [![result 6](ltx23-audio-video-lora/results/result_6.gif)](ltx23-audio-video-lora/results/result_6.mp4) |

**What we learned:** the voice and the words came out right, but each clip took minutes, skin looked over-sharpened,
and clips could not be joined smoothly into a longer video. LTX 2.5 fixed all three, which is why it replaced LTX 2.3.

---

## 3. Wan 2.1 lip-sync LoRA

This LoRA makes video only: a silent video of Manish mouthing the line. It was the first LoRA of the project, where the work began.

### Overview

| | |
|---|---|
| **Base model** | Wan 2.1 T2V 1.3B (`Wan-AI/Wan2.1-T2V-1.3B-Diffusers`) |
| **Output** | Silent video, 832x480, 16 fps |
| **LoRA file** | `my_first_lora_v1.safetensors` (42 MB, not in the repo) |
| **Folder** | [`wan21-video-lora/`](wan21-video-lora) |

### What is in the folder

| Path | What it is |
|---|---|
| [`comfyui/lip_sync_lora.json`](wan21-video-lora/comfyui/lip_sync_lora.json) | ComfyUI workflow (text to video) |
| [`training/my_first_lora_v1.yaml`](wan21-video-lora/training/my_first_lora_v1.yaml) | ai-toolkit training config |
| [`training/samples.zip`](wan21-video-lora/training/samples.zip) | Sample videos made every 250 steps during training |
| [`dataset/resized_character_dataset.zip`](wan21-video-lora/dataset/resized_character_dataset.zip) | Training dataset: 13 clips + captions |
| [`images/`](wan21-video-lora/images) | Training screenshot and workflow picture |
| [`results/`](wan21-video-lora/results) | 6 generated videos (`.mp4`) with `.gif` previews |

### Dataset

13 short clips (`video_N.mp4`, 854x480, 30 fps) of Manish talking to the camera, each with a caption file:

```
Manish says "I made coffee for myself"
Manish says "and I had some good coffee and bread."
Manish says "I went to the walk and came back to my work again."
```

### Training

Trained with [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit).

| Setting | Value |
|---|---|
| Network | LoRA, rank 16 / alpha 16 |
| Steps | 3,000 (batch size 1), checkpoint every 250 |
| Learning rate | 1e-4, AdamW 8-bit |
| Frames | 16 fps, `auto_frame_count` |
| Buckets | 512 / 768 / 1024 |
| Quantization | qfloat8 (model and text encoder) |
| Samples during training | 768x512, 41 frames, 30 steps |

Sample prompts used during training: `Manish says "Random forest is the best model."` and `Manish says "LoRA training is hard"`.

![Wan 2.1 training run](wan21-video-lora/images/training_screenshot.png)

### ComfyUI workflow

![Wan 2.1 ComfyUI workflow](wan21-video-lora/images/comfyui_workflow.png)

| Node | Setting |
|---|---|
| Diffusion model | `wan2.1_t2v_1.3B_fp16.safetensors` |
| LoRA | `my_first_lora_v1.safetensors`, strength 1.3 |
| Text encoder | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` (type `wan`) |
| VAE | `wan_2.1_vae.safetensors` |
| Size | 832x480, 33 frames, 16 fps |
| Sampler | KSampler, uni_pc / simple, 30 steps, CFG 4.5, ModelSamplingSD3 shift 8 |

<details>
<summary><b>Model files to download</b></summary>

```
models/diffusion_models/wan2.1_t2v_1.3B_fp16.safetensors
models/loras/my_first_lora_v1.safetensors
models/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors
models/vae/wan_2.1_vae.safetensors
```

</details>

### Results

Click a preview to open the video.

| # | Prompt | LoRA / CFG | Preview |
|---|---|---|---|
| 1 | `Manish says "Welcome to my portfolio website."` | 1.0 / 6.0 | [![result 1](wan21-video-lora/results/result_1.gif)](wan21-video-lora/results/result_1.mp4) |
| 2 | `Manish says "The cat watched the cup, and it was round"` | 1.0 / 6.0 | [![result 2](wan21-video-lora/results/result_2.gif)](wan21-video-lora/results/result_2.mp4) |
| 3 | `Manish says "This is a beautiful world"` | 1.0 / 6.0 | [![result 3](wan21-video-lora/results/result_3.gif)](wan21-video-lora/results/result_3.mp4) |
| 4 | `Manish says "I got a wonderful life."` | 1.3 / 6.0 | [![result 4](wan21-video-lora/results/result_4.gif)](wan21-video-lora/results/result_4.mp4) |
| 5 | `Manish says "Video model takes lots of resources."` | 1.3 / 5.0 | [![result 5](wan21-video-lora/results/result_5.gif)](wan21-video-lora/results/result_5.mp4) |
| 6 | `Manish says "I got lots of classes today"` | 1.3 / 4.5 | [![result 6](wan21-video-lora/results/result_6.gif)](wan21-video-lora/results/result_6.mp4) |

**What we learned:** a 1.3B video-only model can learn his face, but it cannot make his voice. This is why the
project moved on to LTX, which makes video and audio together.

---

## Comparison and evaluation

### The three LoRAs side by side

| | LTX 2.5 | LTX 2.3 | Wan 2.1 |
|---|:---:|:---:|:---:|
| Makes his voice | Yes | Yes | No |
| Words spoken correctly (Whisper) | Yes, word-perfect | Yes, word-perfect | No audio |
| Looks like a real webcam | Yes | Partly, over-sharpened skin | Not measured |
| Clips join without a visible cut | Yes | No, the face freezes | Not tested |
| Sampling steps | **8** | 30 | 30 |
| Time for one ~5 s clip (RTX 4090) | **~25 s at 480p, ~55 s at 720p** | ~2.5 min at 480p | Not measured |
| Used for the finished videos | Yes | No | No |

### Evaluation: LTX 2.3 vs LTX 2.5

The same personal LoRA was run on both models with the same prompt, seed and **the same anchor image on the first and
last frame** (the setup that lets clips join seamlessly). Each video was scored automatically:
face and mouth sharpness, flicker between frames, how much the mouth moves, and Whisper speech-to-text.
Raw scores: [`comparison/ltx23_vs_ltx25_first_last_frame/sweep_log.txt`](comparison/ltx23_vs_ltx25_first_last_frame/sweep_log.txt).

| Take (anchor A, strength 1.0) | Mouth motion (higher is better) | Face sharpness | Flicker | Result |
|---|:---:|:---:|:---:|---|
| LTX 2.3, seed 42 | **0.10** | 94.1 | 0.14 | Fails: the face freezes, the mouth barely moves |
| LTX 2.5, seed 42 | **1.98** | 73.0 | 0.38 | Works: talks normally |
| LTX 2.5, seed 7 | **1.98** | 76.2 | 0.39 | Works: talks normally |

**LTX 2.3**: six frames across the clip, with the mouth enlarged below. The face hardly changes:

![LTX 2.3 with first + last frame anchors](comparison/ltx23_vs_ltx25_first_last_frame/f1_23_flfA_str1.0_s42_sheet.jpg)

**LTX 2.5**: the same setup. The mouth opens and closes with the words:

![LTX 2.5 with first + last frame anchors](comparison/ltx23_vs_ltx25_first_last_frame/f1_25_flfA_str1.0_s42_sheet.jpg)

Other findings from the LTX 2.3 settings sweeps ([`comparison/`](comparison)):

- LTX 2.3 skin and teeth were over-sharpened (face sharpness about 330, against about 150 for the real clips); LTX 2.5 was about 105, closer to a real webcam.
- Both models said every test line word for word.
- Best LTX 2.3 settings found: 1280x704, 30 fps, LoRA 1.0, CFG 4, 30 steps, euler.

### Speed: LTX 2.5 render time

One ~5 s sentence, LoRA 1.0, 8 steps, on an RTX 4090. Whisper heard the sentence word for word at every setting.
Details: [benchmarks README](ltx25-audio-video-lora/results/benchmarks/README.md).

| Resolution | 16 fps | 24 fps | 30 fps |
|---|:---:|:---:|:---:|
| 480p (864x480) | 17 s | 22 s | 25 s |
| 576p (1024x576) | 21 s | 29 s | 36 s |
| 720p (1280x704) | 30 s | 43 s | 55 s |
| 1080p (1920x1088) | 78 s | 125 s | 167 s |
| 1440p (2560x1440) | 174 s | 297 s | 432 s |

### Conclusion

**LTX 2.5 is the model to use.** It makes the voice, needs 8 steps instead of 30, looks more like a real webcam, and is
the only one that keeps talking naturally when the first and last frames are pinned. That last point is what made the
10 finished videos possible: every narrator clip starts and ends on the same pose, so the clips cut together into one
smooth video.

---

## Known limitations

The LoRAs work well for short talking-head clips, but they have clear limits. Each one is tracked as an open
[GitHub issue](https://github.com/Manishkatel/Digital-Twin-LoRA/issues); comments and ideas are welcome there.

| Limitation | In short | Issue |
|---|---|:---:|
| Long single takes | Speech breaks down past about 30 seconds in one prompt, so long videos are built from short clips | [#2](https://github.com/Manishkatel/Digital-Twin-LoRA/issues/2) |
| Joining clips | Lighting, head position or voice tone can jump where two clips meet | [#3](https://github.com/Manishkatel/Digital-Twin-LoRA/issues/3) |
| Hardware and speed | On an RTX 4090, long videos only fit at 640x352 and 16 fps, and training took about 38 hours | [#4](https://github.com/Manishkatel/Digital-Twin-LoRA/issues/4) |
| Lip sync | Good for normal English speech, but slips with fast speech, singing and other languages | [#5](https://github.com/Manishkatel/Digital-Twin-LoRA/issues/5) |
| Voice | Less stable for cartoon voices, strong emotions and other languages | [#6](https://github.com/Manishkatel/Digital-Twin-LoRA/issues/6) |
| Dataset | Trained on about 20 clips of one person; untested on other people or recording setups | [#7](https://github.com/Manishkatel/Digital-Twin-LoRA/issues/7) |
| Ethics and consent | A realistic digital twin of a real person can be misused; use it only with the subject's consent | [#8](https://github.com/Manishkatel/Digital-Twin-LoRA/issues/8) |
| Evaluation | A full, systematic evaluation is not finished yet | [#9](https://github.com/Manishkatel/Digital-Twin-LoRA/issues/9) |

---

## Notes

- **LoRA weights are not included due to privacy concerns**.
- **Every generated video has its recipe next to it**: a `.txt` (and usually a `.json`) with the exact prompt, seed and settings.
- **Hardware**: generation was done on an NVIDIA RTX 4090 (24 GB) with ComfyUI 0.42.5. The LTX 2.3 LoRA was trained on an NVIDIA A100 80 GB.
- **Training tool**: [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit) for all three LoRAs.

---

## Citation

```bibtex
@misc{katel2026digitalinstructor,
  author       = {Katel, Manish and Kamari, Mirsalar},
  title        = {Digital Instructor LoRA: An Audio-Video Diffusion Adapter for Realistic Construction Safety Training Videos},
  year         = {2026},
  howpublished = {\url{https://github.com/Manishkatel/Digital-Twin-LoRA}}
}
```

---

*All videos in this repository, apart from the training dataset clips, were generated by AI.*
