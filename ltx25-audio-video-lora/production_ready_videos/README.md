# Production-ready videos

Ten finished videos; every Manish clip in them was generated with the LTX 2.5 personal LoRA. Each folder has:

- `<name>.mp4`: the finished video
- `<name>_script.md` (or `_script.txt`): the script that was spoken
- `<name>_prompts.txt`: every generated clip used in the video with its full prompt
- `script/`: the spoken lines and the edit plan the editing tool read
- `clips/`: every generated clip used, each with a `.json` (exact settings) and a `.txt` (prompt + settings)

| Video | What it is |
|---|---|
| `01_construction_safety_v1` | Construction safety talk: narrator over slides |
| `02_construction_safety_v2` | Same talk with natural pauses between lines |
| `03_safety_quiz` | Interactive quiz "Spot the Safe Choice" |
| `04_what_is_a_lora` | Explainer "What is a LoRA?" |
| `05_hard_hat_talk_podcast` | Podcast: two Manish characters on a split-screen call |
| `06_hard_hat_talk_reacts` | Host reacts to AI-made safety "fail" scenes |
| `07_site_news_tonight` | TV news bulletin with an anchor and a field reporter |
| `08_safety_walk_vlog` | Walk-and-talk safety vlog |
| `09_night_before_inspection` | 3D cartoon story |
| `10_wheres_my_helmet` | Kids cartoon with a baby voice |

The clips were cut together with small Python + ffmpeg tools (compose, podcast, react, news, vlog, story); slides and
graphics were drawn in Python, not generated.
