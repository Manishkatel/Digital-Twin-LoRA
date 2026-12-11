# Anchor images

An **anchor image** is a still picture of Manish that is pinned to a clip while it is generated. With the
[anchored talking-head workflow](../comfyui/ltx25_anchored_talking_head.json), the same image is pinned on the **first
and the last frame**, so every clip starts and ends on exactly the same pose. Separate clips can then be cut together
into one long video with no visible jump. The [image-to-video workflow](../comfyui/ltx25_image_to_video.json) pins an
anchor on the first frame only.

The files were renamed for this folder. The clip records (`.json` / `.txt` next to every video) still use the
**original name**, so search for that name to find every clip made with an image.

## Narrators (webcam room, white T-shirt)

| Image | File | Original name | Used for |
|---|---|---|---|
| <img src="narrator_construction_safety_v1.png" width="160"> | `narrator_construction_safety_v1.png` (1280 × 704) | `ANCHOR_final.png` | Video [01 construction safety v1](../production_ready_videos/01_construction_safety_v1); the [seamless first + last frame template](../comfyui/ltx25_lora_seamless_flf_template_api.json) |
| <img src="narrator_construction_safety_v2.png" width="160"> | `narrator_construction_safety_v2.png` (1280 × 704) | `ANCHOR_v3.png` | Video [02 construction safety v2](../production_ready_videos/02_construction_safety_v2); sweep [h1](../results/settings_sweeps/h1) |
| <img src="narrator_quiz_and_explainer.png" width="160"> | `narrator_quiz_and_explainer.png` (1280 × 704) | `ANCHOR_v4.png` | Videos [03 safety quiz](../production_ready_videos/03_safety_quiz) and [04 what is a LoRA](../production_ready_videos/04_what_is_a_lora); all [benchmarks](../results/benchmarks) ([resolution / fps](../results/benchmarks/resolution_fps_bench), [speed settings](../results/benchmarks/speed_settings)); sweeps [h1](../results/settings_sweeps/h1) and [k1](../results/settings_sweeps/k1); the [anchored talking-head workflow](../comfyui/ltx25_anchored_talking_head.json) |
| <img src="webcam_room_experiments.png" width="160"> | `webcam_room_experiments.png` (1024 × 576) | `ANCHOR_web.png` | Experiments [01](../results/experiments/01_head_movement), [02](../results/experiments/02_hand_gestures), [03](../results/experiments/03_facial_expressions), [04](../results/experiments/04_ways_of_speaking), [05](../results/experiments/05_speaking_pace), [06](../results/experiments/06_emotion_in_voice), [07](../results/experiments/07_silent_behavior), [08](../results/experiments/08_languages) and [11](../results/experiments/11_framing); the [image-to-video workflow](../comfyui/ltx25_image_to_video.json) |
| <img src="webcam_room_guide_strength_test.png" width="160"> | `webcam_room_guide_strength_test.png` (1280 × 704) | `ANCHOR_v2.png` | Sweep [g1](../results/settings_sweeps/g1) (end-frame guide strength) |

## Characters in the finished videos

| Image | File | Original name | Used for |
|---|---|---|---|
| <img src="podcast_host.png" width="120"> | `podcast_host.png` (640 × 704) | `ANCHOR_host.png` | The host in videos [05 Hard Hat Talk podcast](../production_ready_videos/05_hard_hat_talk_podcast) and [06 Hard Hat Talk reacts](../production_ready_videos/06_hard_hat_talk_reacts) |
| <img src="podcast_site_guest.png" width="120"> | `podcast_site_guest.png` (640 × 704) | `ANCHOR_site.png` | The second Manish, on site in a hard hat and hi-vis vest, in video [05 Hard Hat Talk podcast](../production_ready_videos/05_hard_hat_talk_podcast) |
| <img src="news_desk_anchor.png" width="160"> | `news_desk_anchor.png` (1024 × 576) | `ANCHOR_news_desk.png` | The studio news anchor in video [07 Site News Tonight](../production_ready_videos/07_site_news_tonight) |
| <img src="news_field_reporter.png" width="160"> | `news_field_reporter.png` (1024 × 576) | `ANCHOR_news_field.png` | The field reporter at the construction site in video [07 Site News Tonight](../production_ready_videos/07_site_news_tonight) |

## Model comparison tests

| Image | File | Original name | Used for |
|---|---|---|---|
| <img src="flf_test_real_frame.png" width="160"> | `flf_test_real_frame.png` (1280 × 704) | `A_real_v16_f2.png` | A frame from a real webcam clip (anchor "A"): the LTX 2.3 vs 2.5 [first + last frame test](../../comparison/ltx23_vs_ltx25_first_last_frame) (`flfA` takes); sweep [i1](../results/settings_sweeps/i1) |
| <img src="flf_test_ltx23_generated_frame.png" width="160"> | `flf_test_ltx23_generated_frame.png` (1280 × 704) | `B_gen23_L07_f0.png` | The first frame of a clip made with LTX 2.3 (anchor "B"): the same [first + last frame test](../../comparison/ltx23_vs_ltx25_first_last_frame) (`flfB` takes); sweep [i1](../results/settings_sweeps/i1) |

## Cartoon avatars

| Image | File | Original name | Used for |
|---|---|---|---|
| <img src="cartoon_avatar_square.png" width="120"> | `cartoon_avatar_square.png` (768 × 768) | `avatar_wanchor.png` | Experiment [32 portfolio avatar loops](../results/experiments/32_portfolio_avatar_loops): the idle, wink and tongue loops |
| <img src="cartoon_avatar_wide.png" width="160"> | `cartoon_avatar_wide.png` (1024 × 768) | `avatar_wanchor_wide.png` | Experiment [32 portfolio avatar loops](../results/experiments/32_portfolio_avatar_loops): the wave loop (wide, so the hand fits) |
| <img src="cartoon_avatar_blue_background.png" width="120"> | `cartoon_avatar_blue_background.png` (768 × 768) | `avatar_anchor.png` | Experiment [32 portfolio avatar loops](../results/experiments/32_portfolio_avatar_loops): the talk loop |

To use an image in ComfyUI, copy it into `ComfyUI/input/` and pick it in the **Load Image** node of the workflow.
