# 34 experiments with the LTX 2.5 personal LoRA

Each folder holds the showcase reel for that experiment and a `clips/` folder with every take shown in the reel.
Next to every video there is:

- `<video>.json`: the exact settings record written when the clip was rendered (prompt, seed, size, LoRA, sampler, sigmas, anchor images, render time)
- `<video>.txt`: the same information written out for reading, plus the ComfyUI workflow it used

Setup for experiments 1-29: LTX 2.5 distilled (int8), `personal_lora.safetensors` (10k steps) at 1.0, 1024x576, 30 fps, 8 steps,
2 takes each (seeds 42 and 7). Every spoken line was checked with Whisper speech-to-text.

| # | Experiment | Result |
|---|---|---|
| 1 | [`01_head_movement/`](01_head_movement) | All work. "Nod yes" first said "yes" out loud; "silently nods" fixed it. |
| 2 | [`02_hand_gestures/`](02_hand_gestures) | All 11 lines word-perfect; wave, thumbs up, count, pinch, shrug read clearly. |
| 3 | [`03_facial_expressions/`](03_facial_expressions) | 12 expressions, all word-perfect. |
| 4 | [`04_ways_of_speaking/`](04_ways_of_speaking) | Whisper and loud come through in the voice; all word-perfect. |
| 5 | [`05_speaking_pace/`](05_speaking_pace) | Same sentence slow / normal / fast, all word-perfect. |
| 6 | [`06_emotion_in_voice/`](06_emotion_in_voice) | Happy / angry / sad / nervous / confident, all word-perfect. |
| 7 | [`07_silent_behavior/`](07_silent_behavior) | Listening, thinking and idle stay silent. |
| 8 | [`08_languages/`](08_languages) | English and Spanish exact, Hindi exact apart from accent, Nepali close. |
| 9 | [`09_backgrounds/`](09_backgrounds) | All 7 scenes change (stage and studio needed fuller prompts). |
| 10 | [`10_clothing/`](10_clothing) | Suit, hoodie, hi-vis vest and hard hat, leather jacket all hold. |
| 11 | [`11_framing/`](11_framing) | Close-up, half body, portrait phone framing and zoom all work. |
| 12 | [`12_lighting/`](12_lighting) | Sunlight, laptop glow, ring light, warm lamp (after dropping "webcam / cream wall"). |
| 13 | [`13_props_and_actions/`](13_props_and_actions) | Mug, laptop typing, phone, whiteboard, sandwich; hands and objects hold. |
| 14 | [`14_whole_body_walking/`](14_whole_body_walking) | Full body and walking work; "stand up" needed a wide shot. |
| 15 | [`15_two_of_me/`](15_two_of_me) | Two of him in one frame, one talks while the other reacts. |
| 16 | [`16_weather_time_of_day/`](16_weather_time_of_day) | Rain, snow with visible breath, neon night street, beach sunset. |
| 17 | [`17_singing/`](17_singing) | Humming and two sung lines, word-perfect. |
| 18 | [`18_animals_names_places/`](18_animals_names_places) | Animals never replace him; another named man gets his face. |
| 19 | [`19_other_people_FAIL/`](19_other_people_FAIL) | FAILS: other men in the shot take his face. |
| 20 | [`20_art_styles_FAIL/`](20_art_styles_FAIL) | FAILS: cartoon / anime / oil / clay render as real video. |
| 21 | [`21_fast_motion/`](21_fast_motion) | Running and head turns fine; dancing blurs the face. |
| 22 | [`22_camera_angles/`](22_camera_angles) | Back turn, top-down, low angle OK; true profile becomes 3/4. |
| 23 | [`23_age_and_look/`](23_age_and_look) | Beard, bald, glasses OK; child and old age fail. |
| 24 | [`24_occlusion/`](24_occlusion) | Mask, sunglasses, hands, steam OK. |
| 25 | [`25_long_takes/`](25_long_takes) | 10 / 15 / 20 s single takes stay stable. |
| 26 | [`26_closeups/`](26_closeups) | Eyes, teeth, ear close-ups OK. |
| 27 | [`27_reflections/`](27_reflections) | Mirror and phone screen OK; shop window makes a second person. |
| 28 | [`28_name_text/`](28_name_text) | MANISH spelled right on sign, shirt and name tag. |
| 29 | [`29_hard_actions/`](29_hard_actions) | Drinking, noodles, guitar while singing OK. |
| 30 | [`30_cartoon_me/`](30_cartoon_me) | Cartoon versions (3D movie, anime, 2D TV) work when the LoRA strength and a detailed style prompt are balanced. |
| 31 | [`31_cartoon_voice/`](31_cartoon_voice) | Baby / boy / toddler voices by prompt and LoRA strength, plus pitch-shifted versions. |
| 32 | [`32_portfolio_avatar_loops/`](32_portfolio_avatar_loops) | Seamless 768x768 website avatar loops (idle, wave, wink, tongue, talk). |
| 33 | [`33_lipsync_to_given_audio/`](33_lipsync_to_given_audio) | Mouth follows a given song (audio_in): audio is kept, only the picture is generated. |
| 34 | [`34_photo_anchor_lora_off_vs_on/`](34_photo_anchor_lora_off_vs_on) | A real photo on the first and last frame keeps his look even with the LoRA off (likeness 0.89-0.92 off vs 0.90-0.92 on, all words correct), but the voice is not his and the face moves less without the LoRA. |
| 36 | [`36_seedvr2_upscaler/`](36_seedvr2_upscaler) | SeedVR2 7B video upscaler: lips, teeth and beard clearly sharper (x1.5 on 1280x704 clips, x3 on the 60 s video), but the mouth movement does not change. |
| 37 | [`37_latentsync_lipsync/`](37_latentsync_lipsync) | LatentSync 1.6 redraws the mouth from the audio, so it follows the words; the new mouth is a little softer than SeedVR2 alone. |
| 38 | [`38_face_crop_and_redo/`](38_face_crop_and_redo) | Face cut out, enlarged to 1024 px, re-rendered with the LoRA and pasted back: crisper lips and teeth on the 60 s video, but some mouth shapes change (lip sync not measured). |
