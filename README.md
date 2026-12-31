# Manish Digital-Twin LoRAs

Character LoRAs for LTX-Video 2.5, LTX-Video 2.3 and Wan 2.1 that turn a line of text into a video of Manish saying
it. The LTX LoRAs generate his voice together with the picture; Wan 2.1 is silent. The finished videos below were made
with the LTX 2.5 LoRA by generating many short clips and joining them.

**Note: All the experiments are finished as of December 28, and we are in the paper writing process now.**
**Each star on the project would help us motivate further improve our work.**

### Video Gallery

Click on any thumbnail to watch the corresponding video with sound.

All 10 production-ready videos, including their scripts, generation prompts, and individual clips, are available in [`production_ready_videos/`](ltx25-audio-video-lora/production_ready_videos).

**Full Videos:** Watch all 10 complete videos on [YouTube](https://youtube.com/playlist?list=PLTmgwfQrJg7o&si=MEvJQEw_0_j6AApO).

**Experimental Videos:** All experimental results, intermediate generations, and testing clips are available in the [Experiments YouTube Playlist](https://youtube.com/playlist?list=PLcaADP9uc7qc&si=W4qRS2vuT475Q45G).

<table>
<tr>
<td width="25%"><a href="ltx25-audio-video-lora/production_ready_videos/03_safety_quiz/03_safety_quiz.mp4"><img src="ltx25-audio-video-lora/images/thumbnails/03_safety_quiz.jpg" width="200"></a></td>
<td width="25%"><a href="ltx25-audio-video-lora/production_ready_videos/04_what_is_a_lora/04_what_is_a_lora.mp4"><img src="ltx25-audio-video-lora/images/thumbnails/04_what_is_a_lora.jpg" width="200"></a></td>
<td width="25%"><a href="ltx25-audio-video-lora/production_ready_videos/05_hard_hat_talk_podcast/05_hard_hat_talk_podcast.mp4"><img src="ltx25-audio-video-lora/images/thumbnails/05_hard_hat_talk_podcast.jpg" width="200"></a></td>
<td width="25%"><a href="ltx25-audio-video-lora/production_ready_videos/06_hard_hat_talk_reacts/06_hard_hat_talk_reacts.mp4"><img src="ltx25-audio-video-lora/images/thumbnails/06_hard_hat_talk_reacts.jpg" width="200"></a></td>
</tr>
<tr>
<td width="25%" align="center"><sub><b>Safety quiz</b>, 3:01</sub></td>
<td width="25%" align="center"><sub><b>What is a LoRA?</b>, 3:10</sub></td>
<td width="25%" align="center"><sub><b>Hard Hat Talk podcast</b>, 1:41</sub></td>
<td width="25%" align="center"><sub><b>Hard Hat Talk reacts</b>, 1:16</sub></td>
</tr>
<tr>
<td width="25%"><a href="ltx25-audio-video-lora/production_ready_videos/07_site_news_tonight/07_site_news_tonight.mp4"><img src="ltx25-audio-video-lora/images/thumbnails/07_site_news_tonight.jpg" width="200"></a></td>
<td width="25%"><a href="ltx25-audio-video-lora/production_ready_videos/08_safety_walk_vlog/08_safety_walk_vlog.mp4"><img src="ltx25-audio-video-lora/images/thumbnails/08_safety_walk_vlog.jpg" width="200"></a></td>
<td width="25%"><a href="ltx25-audio-video-lora/production_ready_videos/09_night_before_inspection/09_night_before_inspection.mp4"><img src="ltx25-audio-video-lora/images/thumbnails/09_night_before_inspection.jpg" width="200"></a></td>
<td width="25%"><a href="ltx25-audio-video-lora/production_ready_videos/10_wheres_my_helmet/10_wheres_my_helmet.mp4"><img src="ltx25-audio-video-lora/images/thumbnails/10_wheres_my_helmet.jpg" width="200"></a></td>
</tr>
<tr>
<td width="25%" align="center"><sub><b>Site News Tonight</b>, 1:23</sub></td>
<td width="25%" align="center"><sub><b>Safety walk vlog</b>, 1:22</sub></td>
<td width="25%" align="center"><sub><b>Night before inspection</b>, 1:18</sub></td>
<td width="25%" align="center"><sub><b>Where&#39;s my helmet?</b>, 0:50</sub></td>
</tr>
</table>

## Sample clips

Four single clips from each LoRA, each made from one prompt in one render. The previews are short silent GIFs;
click one to open the full clip (the LTX clips have sound). The caption is the line the prompt asked for.

### LTX 2.5

Video with voice, 8 sampling steps. Clips from the [34 experiments](ltx25-audio-video-lora/results/experiments/README.md).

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

## Overall workflow

The paper (Figure 1 in [`Digital_Instructor_LoRA_Figures_v6.pptx`](presentations_documents/Digital_Instructor_LoRA_Figures_v6.pptx))
splits the work into four stages:

1. **Training.** The LoRA is trained on LTX-2.5 22B dev with 19 captioned phone clips (104 s in total), and the
   final 10,000-step checkpoint is kept. A look test with the LoRA gives the anchor image.
2. **Experiments.** Eight experiments set the limits of the LoRA: settings, render time, capability, clip length,
   joining clips, takes per line, hard construction words and video formats.
3. **Best settings.** The results fix one set of settings for the final videos (see [Final settings](#final-settings)).
4. **Long video generation.** A lecture video and a quiz video are made line by line. Each line is rendered once with
   the anchor pinned to its first and last frame, checked automatically and rendered again only if it fails. The
   passing clips are joined and combined with slides and captions.

## Experiment results

All eight experiments ran on one RTX 4090 (24 GB). The numbers are from the paper.

| # | Experiment | What was tested | Key result |
|---|---|---|---|
| 1 | Settings | model, LoRA strength, anchor, prompt style | Distilled model, LoRA 1.0 (0.8 loses the likeness, 1.2 turns the lips pink), anchor on the first and last frame |
| 2 | Render time | one ~5 s clip by resolution | 54.5 s at 720p, 166.8 s at 1080p, 432.0 s at 1440p |
| 3 | Capability | 29 tests, 2 takes each | 22 worked, 5 partly, 2 failed (other people take his face; art styles come out as real video) |
| 4 | Clip length | one render from 10 s to 4 min | Clean up to 30 s (WER 0-3%), loops at 60 s (21%), babble from 2 min |
| 5 | Joining clips | 15-clip talk with and without the anchor | Join jump 15.08 ± 2.61 without the anchor, 1.46 ± 0.22 with it |
| 6 | Takes per line | 112 lines, 3 takes each | 1 take: 23-24 lines fail (WER 1.4%). Best of 3: 10 fail (WER 0.7%) in 6.3 h. 1 take + re-render of failures: 10 fail (WER 0.7%) in 2.9 h |
| 7 | Hard construction words | 30 sentences, 110 terms, 120 checks | 108 of 120 terms said correctly (90%) |
| 8 | Format test | 6 finished videos, 84 lines | WER 0.8%; LSE-C 5.91 against 5.17 on the real clips; mouth sharpness 74 against 108 |

Format test per video (Table 3 of the paper):

| Format | Lines | WER (%) | LSE-C | LSE-D | Mouth sharpness | Join jump |
|---|---|---|---|---|---|---|
| Lesson | 14 | 2.8 | 6.35 | 8.31 | 83 | 0.63 |
| Quiz | 23 | 1.3 | 6.06 | 7.78 | 69 | 0.72 |
| Podcast | 16 | 0.5 | 6.02 | 7.74 | 58 | 1.85 |
| Reaction | 8 | 0.0 | 5.98 | 7.89 | 70 | 2.36 |
| News | 14 | 0.0 | 5.91 | 8.29 | 69 | 2.39 |
| Vlog | 9 | 0.0 | 5.15 | 8.83 | 92 | - |
| Real clips | 19 | 5.1 | 5.17 | 8.44 | 108 | - |

## Final settings

The settings fixed by the experiments, for making the final videos (last slide of
[`3_Experiment_Results_2026-12-21_with_recipe.pptx`](presentations_documents/3_Experiment_Results_2026-12-21_with_recipe.pptx)):

| Area | Use this | Why |
|---|---|---|
| Model and steps | LTX-2.5 distilled, 8 steps, CFG 1 / 1 | On 2.5 dev the mouth barely moves |
| LoRA | Final 10,000-step LoRA at strength 1.0 | 0.8 loses the likeness; 1.2 makes the lips pink |
| Resolution | 1280x704 (720p), 30 fps | 54.5 s per 5 s clip; 1080p is 3 times slower |
| Anchor | Same anchor frame on the first and last frame, strength 1.0 | Join jump 15.08 to 1.46 |
| Clip length | One script line per clip, 4-11 s, never over 30 s | Clean up to 30 s; loops at 60 s |
| Prompt | `Manish says "..."` plus one pose or action line | Same style as the training captions |
| Takes | Render 1 take, check, re-render only the failures (up to 3) | Same quality as best of 3: 2.9 h against 6.3 h |
| Fail check | WER above 5%, a wrong number or safety word, mouth motion below 1.9 | Catches the few bad lines automatically |
| Words | Say "cable", not "cord"; reword or check by ear: acetylene, toeboard, goggles, asbestos, benching, mezzanine | Misheard in the word tests |
| Capabilities | Gestures, expressions, props, hard hat and hi-vis, backgrounds. Avoid other people in the shot, art styles, fast motion, profiles, reflections | 22 work, 5 partly, 2 fail |
| Format | Lesson and quiz work best (sharpest mouth, smoothest joins); podcast, reaction and news are also fine; the vlog has the weakest lip sync | WER 2.8% or less in all six formats |
| Edit | Add slides, captions and on-screen text in the edit, not in the prompt | The model cannot write reliable text |

Cost: about 10-14 GPU minutes per finished minute with 1 take and re-renders of the failures (about 40 with 3 takes
of every line).

## What is in this repository

```
Digital-Twin-LoRA/
├── README.md
├── previews/                          # GIF previews used in this README
├── presentations_documents/           # slide decks, paper figures and documents (see Presentations and documents)
├── ltx25-audio-video-lora/            # LTX-Video 2.5 LoRA: video + voice (the main one)
│   ├── README.md                      # training settings, workflows and final recipe
│   ├── dataset/                       # 19 talking clips + caption .txt files
│   ├── training/                      # ai-toolkit config and training log
│   ├── comfyui/                       # 5 ComfyUI workflows (UI + API format), each with a .txt on its use
│   ├── images/                        # loss graph, workflow pictures, video thumbnails
│   ├── anchor_images/                 # 14 first/last-frame anchor pictures and what each was used for
│   ├── results/
│   │   ├── experiments/               # 38 experiments (01_head_movement ... 38_face_crop_and_redo)
│   │   ├── benchmarks/                # render time by resolution, fps and steps on an RTX 4090
│   │   └── settings_sweeps/           # sweeps that picked the final settings (records + contact sheets)
│   └── production_ready_videos/       # 10 finished videos, each with script, prompts and clips
├── ltx23-audio-video-lora/            # LTX-Video 2.3 LoRA: video + voice
│   ├── dataset/                       # character_lora_dataset.zip
│   ├── training/                      # lip_sync_lora.yaml, training samples (zip)
│   ├── comfyui/                       # ltx23_lipsync_lora.json
│   ├── images/                        # workflow picture, training screenshot
│   └── results/                       # 6 sample clips (.mp4 + .gif)
├── wan21-video-lora/                  # Wan 2.1 LoRA: silent video
│   ├── dataset/                       # resized_character_dataset.zip
│   ├── training/                      # my_first_lora_v1.yaml, training samples (zip)
│   ├── comfyui/                       # lip_sync_lora.json
│   ├── images/                        # workflow picture, training screenshot
│   └── results/                       # 6 sample clips (.mp4 + .gif)
└── comparison/                        # LTX 2.3 vs LTX 2.5 with the same LoRA
    ├── README.md
    ├── comfyui/                       # LTX 2.3 text-to-video workflow
    ├── ltx23_settings_sweeps/         # LTX 2.3 sweep rounds r1-r3 and the production test
    └── ltx23_vs_ltx25_first_last_frame/  # first + last frame anchor test on both models
```

## Presentations and documents

| File | What it is |
|---|---|
| [`2026-11-17_LoRA_Training_Results.pptx`](presentations_documents/2026-11-17_LoRA_Training_Results.pptx), [`_v2`](presentations_documents/2026-11-17_LoRA_Training_Results_v2.pptx) | Training results of the first LoRAs |
| [`2026-12-08_1_LoRA_Experiments_and_Evaluation.pptx`](presentations_documents/2026-12-08_1_LoRA_Experiments_and_Evaluation.pptx) | Experiments and evaluation |
| [`2026-12-08_2_LoRA_Applications_and_Conclusions.pptx`](presentations_documents/2026-12-08_2_LoRA_Applications_and_Conclusions.pptx) | Applications and conclusions |
| [`2026-12-15_Weekly_Progress.pptx`](presentations_documents/2026-12-15_Weekly_Progress.pptx) | Weekly progress |
| [`3_Experiment_Results_2026-12-21_with_recipe.pptx`](presentations_documents/3_Experiment_Results_2026-12-21_with_recipe.pptx) | All experiment results with editable graphs and tables, ending with the final settings |
| [`Digital_Instructor_LoRA_Figures_v6.pptx`](presentations_documents/Digital_Instructor_LoRA_Figures_v6.pptx) | The six paper figures as editable slides; Figure 1 is the overall workflow |
| [`Concept_Figures_Digital_Twin_LoRA.pptx`](presentations_documents/Concept_Figures_Digital_Twin_LoRA.pptx) | Concept figures for the paper (7 slides): dataset, anchor, joins with and without the anchor, long renders and render time, six video formats, takes per line, quality measures |
| [`Experiment_Results_Digital_Twin.pptx`](presentations_documents/Experiment_Results_Digital_Twin.pptx) | Experiment results (18 slides): the 10 experiments, how they were measured, conclusions and the final recipe |
| [`DigiInstructor_LoRA_Abstract_Katel_Kamari.docx`](presentations_documents/DigiInstructor_LoRA_Abstract_Katel_Kamari.docx) | Paper abstract |

## Reproducing the pipeline

### 1. Record the dataset

- Record 19 short clips of yourself talking to the camera (13 were used for Wan 2.1).
- Each clip about 3 to 8 seconds of you saying one line, with sound. The LTX 2.5 clips are 1080x1920 at 30 fps; the Wan 2.1 clips
  are 854x480 at 30 fps.
- Name them `video_1.mp4`, `video_2.mp4`, ... and give each a caption file with the same name (`video_1.txt`):

  ```
  Manish says "Hello guys, I am Manish Katel"
  ```

- Example dataset: [`ltx25-audio-video-lora/dataset/character_lora_dataset/`](ltx25-audio-video-lora/dataset/character_lora_dataset).

### 2. Train in ai-toolkit

- Install [ostris/ai-toolkit](https://github.com/ostris/ai-toolkit) and put the clips and captions in one dataset folder.
- Load the config for your model and point it at the folder:
  - LTX 2.5: [`personal_lora_config.json`](ltx25-audio-video-lora/training/personal_lora_config.json)
  - LTX 2.3: [`lip_sync_lora.yaml`](ltx23-audio-video-lora/training/lip_sync_lora.yaml)
  - Wan 2.1: [`my_first_lora_v1.yaml`](wan21-video-lora/training/my_first_lora_v1.yaml)
- Settings used:

  | | LTX 2.5 | LTX 2.3 | Wan 2.1 |
  |---|---|---|---|
  | Base model | LTX-Video 2.5 22B dev | LTX-Video 2.3 22B dev | Wan 2.1 T2V 1.3B |
  | Rank / alpha | 32 / 32 (conv 16 / 16) | 32 / 32 | 16 / 16 |
  | Steps | 10,000 | 3,000 | 3,000 |
  | Learning rate | 1e-4, AdamW 8-bit | 1e-4, AdamW 8-bit | 1e-4, AdamW 8-bit |
  | Batch size | 1 | 1 | 1 |
  | Frames | 24 fps, auto frame count | 81 frames, 16 fps | 16 fps, auto frame count |
  | Buckets | 512 / 768 / 1024 | | 512 / 768 / 1024 |
  | Audio | `do_audio: true` | `do_audio: true` | none |
  | Caption dropout | 0.05 | | |
  | Samples every | 250 steps | 250 steps | 250 steps |

- Add 2 or 3 sample prompts in the same caption form, for example `Manish says "I am tired right now."`.

### 3. Pick the checkpoint

- Watch the loss curve and the sample videos made every 250 steps.
- Keep the checkpoint where the loss is low and the samples look and sound most like you. For LTX 2.5 the loss fell
  from about 1.0 to about 0.4 (audio loss about 0.7 to 0.15) and the final 10,000-step checkpoint was used.
- Training log and samples: [`training_log.txt`](ltx25-audio-video-lora/training/training_log.txt),
  [LTX 2.3 samples](ltx23-audio-video-lora/training/samples.zip), [Wan 2.1 samples](wan21-video-lora/training/samples.zip).

![LTX 2.5 training loss](ltx25-audio-video-lora/images/training_loss.png)

### 4. Generate in ComfyUI

- Put the LoRA in `ComfyUI/models/loras/` and the base model files in the matching `ComfyUI/models/` folders.
- Drag the workflow `.json` into ComfyUI, write the line, press Run. Core nodes only, tested on ComfyUI 0.42.5 with
  an RTX 4090. For LTX 2.5 there are four workflows with different inputs: see step 5 for which one to use and
  what to change.

  | | LTX 2.5 | LTX 2.3 | Wan 2.1 |
  |---|---|---|---|
  | Workflow | [`ltx25_anchored_talking_head.json`](ltx25-audio-video-lora/comfyui/ltx25_anchored_talking_head.json), [`ltx25_text_to_video.json`](ltx25-audio-video-lora/comfyui/ltx25_text_to_video.json), [`ltx25_image_to_video.json`](ltx25-audio-video-lora/comfyui/ltx25_image_to_video.json), [`ltx25_lipsync_to_audio.json`](ltx25-audio-video-lora/comfyui/ltx25_lipsync_to_audio.json) | [`ltx23_lipsync_lora.json`](ltx23-audio-video-lora/comfyui/ltx23_lipsync_lora.json) | [`lip_sync_lora.json`](wan21-video-lora/comfyui/lip_sync_lora.json) |
  | Diffusion model | `ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors` | `ltx-2.3-22b-dev.safetensors` (fp8_e4m3fn) | `wan2.1_t2v_1.3B_fp16.safetensors` |
  | Text encoder | `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` | `gemma_3_12B_it_bf16.safetensors` | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` |
  | VAE | `ltx-2.5-video-vae-bf16.safetensors`, `ltx-2.5-audio-vae-bf16.safetensors` | `ltx-2.3_video_vae_bf16.safetensors`, LTX audio VAE | `wan_2.1_vae.safetensors` |
  | LoRA strength | 1.0 | 1.0 | 1.3 |
  | Sampling | 8 distilled steps, CFG 1 / 1 | Euler, 30 steps, CFG 4 | uni_pc, 30 steps, CFG 4.5, shift 8 |
  | Size | 1280x704, 30 fps | 864x480, 81 frames, 16 fps | 832x480, 33 frames, 16 fps |

- Prompt: describe the shot, then the action, then the line:

  ```
  Webcam video. Manish sits at home in front of a plain cream wall, facing the camera, framed from the chest up.
  He wears a plain white T-shirt. Soft natural indoor light. Manish smiles and talks to the camera.
  He says "Hi, I'm Manish. Welcome to my channel."
  ```

### 5. Generate with LTX 2.5: which workflow, and what to change

The four LTX 2.5 workflows are **not** used the same way. They share the same models, LoRA and 8-step sampling, but
each one takes a different input and is good for a different job:

| Workflow | Input you give it | What you get | Use it for |
|---|---|---|---|
| [`ltx25_text_to_video.json`](ltx25-audio-video-lora/comfyui/ltx25_text_to_video.json) | a prompt only | a clip with voice; the scene comes from the prompt | quick tests, new scenes, outfits, places, cartoon style |
| [`ltx25_image_to_video.json`](ltx25-audio-video-lora/comfyui/ltx25_image_to_video.json) | a prompt + one anchor image on the **first** frame | a clip with voice that starts exactly on your image | a fixed starting look (same room, framing, light) |
| [`ltx25_anchored_talking_head.json`](ltx25-audio-video-lora/comfyui/ltx25_anchored_talking_head.json) | a prompt + one anchor image on the **first and last** frame | a clip with voice that starts and ends on the same pose | every clip of a long video, so the clips join with no jump |
| [`ltx25_lipsync_to_audio.json`](ltx25-audio-video-lora/comfyui/ltx25_lipsync_to_audio.json) | a prompt + an audio file (song or recorded voice) | a clip whose mouth follows your audio; the audio is kept as it is | lip sync to a song or to a real recording |

Each workflow also has an `_api.json` copy (for scripts) and a `.txt` that lists every setting of a real take made with
it. A picture of each graph is in [`images/`](ltx25-audio-video-lora/images).

#### Set up once

1. Install a recent ComfyUI (tested on 0.42.5, RTX 4090 24 GB). Only core nodes are used, so no custom nodes are
   needed. If a node shows red, update ComfyUI.
2. Put these files in `ComfyUI/models/` (the names must match, or re-pick them in the loader nodes):

   | Folder | File |
   |---|---|
   | `diffusion_models/` | `ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors` |
   | `text_encoders/` | `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` |
   | `vae/` | `ltx-2.5-video-vae-bf16.safetensors` and `ltx-2.5-audio-vae-bf16.safetensors` |
   | `loras/` | your trained LoRA (ours is `personal_lora.safetensors`) |

3. Copy the anchor images you want to use into `ComfyUI/input/`. The workflows were saved with the images' old
   names (`ANCHOR_v4.png`, `ANCHOR_web.png`), so after copying, click each anchor / start image node and pick the
   new file. Do the same for the audio file in the lip sync workflow.

#### Anchor images

An anchor image is a still frame of you, in the room, outfit and framing you want. Use one of ours as a pattern, or
take a frame from one of your own clips (or from a good generated clip) at the size you will render. All 14 are in
[`anchor_images/`](ltx25-audio-video-lora/anchor_images), with what each was used for.

<table>
<tr>
<td width="25%"><img src="ltx25-audio-video-lora/anchor_images/narrator_quiz_and_explainer.png" width="200"></td>
<td width="25%"><img src="ltx25-audio-video-lora/anchor_images/webcam_room_experiments.png" width="200"></td>
<td width="25%"><img src="ltx25-audio-video-lora/anchor_images/news_desk_anchor.png" width="200"></td>
<td width="25%"><img src="ltx25-audio-video-lora/anchor_images/news_field_reporter.png" width="200"></td>
</tr>
<tr>
<td width="25%" align="center"><sub><code>narrator_quiz_and_explainer.png</code>, 1280x704: the anchored workflow, videos 03 and 04</sub></td>
<td width="25%" align="center"><sub><code>webcam_room_experiments.png</code>, 1024x576: the image-to-video workflow, experiments</sub></td>
<td width="25%" align="center"><sub><code>news_desk_anchor.png</code>, 1024x576: studio anchor, video 07</sub></td>
<td width="25%" align="center"><sub><code>news_field_reporter.png</code>, 1024x576: field reporter, video 07</sub></td>
</tr>
<tr>
<td width="25%"><img src="ltx25-audio-video-lora/anchor_images/podcast_host.png" width="140"></td>
<td width="25%"><img src="ltx25-audio-video-lora/anchor_images/podcast_site_guest.png" width="140"></td>
<td width="25%"><img src="ltx25-audio-video-lora/anchor_images/narrator_construction_safety_v1.png" width="200"></td>
<td width="25%"><img src="ltx25-audio-video-lora/anchor_images/cartoon_avatar_square.png" width="140"></td>
</tr>
<tr>
<td width="25%" align="center"><sub><code>podcast_host.png</code>, 640x704: podcast host, videos 05 and 06</sub></td>
<td width="25%" align="center"><sub><code>podcast_site_guest.png</code>, 640x704: on-site guest, video 05</sub></td>
<td width="25%" align="center"><sub><code>narrator_construction_safety_v1.png</code>, 1280x704: video 01</sub></td>
<td width="25%" align="center"><sub><code>cartoon_avatar_square.png</code>, 768x768: cartoon avatar loops</sub></td>
</tr>
</table>

#### What to change in each run

Node names below are the titles you see on the nodes when you open the workflow in ComfyUI.

| What | Node | Rule |
|---|---|---|
| The line and the scene | **Prompt** | describe the shot, then the action, then `He says "<your line>"`. Keep the trigger name (`Manish`) |
| Video size | **Video size / length**: width, height | multiples of 32, e.g. 1280x704 or 1024x576. With an anchor image, use the image's size and set the same size in its **Resize ...** node |
| Clip length | **Video size / length**: length, **and** **Audio latent (same length)**: frames_number | both must be the same number, and it must be 8k+1 (97, 129, 153, 185, 241 ...). Seconds = frames / 30 |
| Seed | **Seed** | we used 42 and 7 with euler_ancestral, and 123 with euler (set in **Sampler**) |
| LoRA strength | **Personal LoRA** (also pick your LoRA file here) | 1.0 for realistic video; 0.5 for cartoon styles |
| Anchor strength | **Pin first frame** / **Pin last frame**, or **Image to video (first frame)** | 1.0. Lower lets the first / last frame drift from the image |
| Output name | **Save Video** | any prefix; files go to `ComfyUI/output/` |

Leave the sampler, the 8 manual sigmas and the dual CFG (1 / 1) as they are: they belong to the distilled model.

#### Workflow by workflow

**Text to video** ([`ltx25_text_to_video.json`](ltx25-audio-video-lora/comfyui/ltx25_text_to_video.json))
1. Open the workflow, write your prompt in **Prompt**, and set size, length (the same number in both length fields) and seed.
2. Run. A 4.3 s clip at 1024x576 takes about 42 s on an RTX 4090.

**Image to video** ([`ltx25_image_to_video.json`](ltx25-audio-video-lora/comfyui/ltx25_image_to_video.json))
1. Pick your anchor in **Start image (first frame)**, for example `webcam_room_experiments.png`.
2. Set the video size to the image's size in both **Video size / length** and **Resize start image**.
3. Write a prompt that matches the image (same room, clothes and framing) and run. Only the first frame is fixed;
   the clip can move freely after that.

**Anchored talking head** ([`ltx25_anchored_talking_head.json`](ltx25-audio-video-lora/comfyui/ltx25_anchored_talking_head.json))
1. Pick the **same** image in **Anchor image (first frame)** and **Anchor image (last frame)**, for example
   `narrator_quiz_and_explainer.png`.
2. Set the size to the image's size in **Video size / length**, **Resize first-frame anchor** and
   **Resize last-frame anchor**.
3. Write the prompt as a person sitting still in that same shot who talks, for example:

   ```
   Manish sits in the middle of the webcam frame, facing the camera, head and shoulders in view. Manish smiles,
   waves, then raises his eyebrows. He says "Hey everyone, I'm Manish."
   ```

4. Set the length from the line (see step 6) and run. A 6.2 s clip at 1280x704 takes about 84 s. The guide frames are
   cut off again after sampling (**Remove guide frames**), so the output length is the one you set.

**Lip sync to audio** ([`ltx25_lipsync_to_audio.json`](ltx25-audio-video-lora/comfyui/ltx25_lipsync_to_audio.json))
1. Put your audio file (`.wav` or `.mp3`) in `ComfyUI/input/` and pick it in **Audio to lip-sync**.
2. Set the length to match the audio: frames = seconds x 30, rounded up to the next 8k+1, in both length fields.
   Longer audio is cut; trim it to the part you want first.
3. Describe the look and the singing or talking in **Prompt**; you do not need a `He says` line, because the words come
   from your audio. Our example is a cartoon song at LoRA 0.5 and video CFG 4 (in **Guider (video / audio CFG)**); for a realistic clip use
   LoRA 1.0 and video CFG 1.
4. Run. The audio is held fixed (**Mask 0** + **Keep audio fixed**), so it comes out unchanged and only the picture is generated.

### 6. Make a long video (LTX 2.5)

- Split the script into lines of 10 to 16 words. One line = one clip.
- Clip length in seconds = words / 2.6 + 0.9. Turn it into frames (seconds x 30) and round up to the next 8k+1
  (a 6 s line at 30 fps = 185 frames).
- Render every line with the **anchored talking head** workflow above and the **same anchor image** for every clip
  (strength 1.0 on the first and last frame). Every clip then starts and ends on the same pose, so the joins do not
  show. Use a different anchor only when the shot really changes, for example the news desk and the field reporter.
- Render 3 takes per line: seeds 42 and 7 with euler_ancestral, seed 123 with euler.
- Keep the take with the fewest Whisper speech-to-text word errors; on a tie, more mouth motion, then less flicker.
- Pull the slightly magenta lips back to red with a small colour pass.
- Join the clips in order with no gap, easing the first 4 frames of each clip in and fading each clip's audio in and
  out briefly. With ffmpeg:

  `list.txt` names the clips in play order, one per line:

  ```
  file 'L01_s42.mp4'
  file 'L02_s7.mp4'
  file 'L03_s42.mp4'
  ```

  ```
  ffmpeg -f concat -safe 0 -i list.txt -c:v libx264 -crf 18 -c:a aac out.mp4
  ```

- Add slides, captions and name bars afterwards; the model cannot write readable text.
- Every finished video folder has a `_prompts.txt` with each clip's prompt in play order and a `clips/` folder with
  each clip's `.json` settings, for example [`03_safety_quiz/clips/`](ltx25-audio-video-lora/production_ready_videos/03_safety_quiz/clips).

The LoRA weights are not included in this repository, for privacy reasons.

## Citation

```bibtex
@misc{katel2026digitalinstructor,
  author       = {Katel, Manish and Kamari, Mirsalar},
  title        = {Digital Instructor LoRA: An Audio-Video Diffusion Adapter for Realistic Construction Safety Training Videos},
  year         = {2026},
  howpublished = {\url{https://github.com/Manishkatel/Digital-Twin-LoRA}}
}
```

All videos in this repository, apart from the training dataset clips, were generated by AI.
