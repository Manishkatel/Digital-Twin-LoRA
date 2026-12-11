# Dataset

Training dataset for the LTX 2.5 personal LoRA: 19 short clips of Manish talking to the camera, each with a caption
`.txt` in the form:

```
Manish says "<spoken line>"
```

The clips and their captions are in `character_lora_dataset/` (`video_1.mp4` ... `video_19.mp4`, each with a matching `.txt`).

Training settings that used it (see `../training/personal_lora_config.json`): caption dropout 0.05, buckets 512 / 768 / 1024,
24 fps, `auto_frame_count` (clips of 73 to 169 frames), audio trained jointly with the video (`do_audio: true`).
