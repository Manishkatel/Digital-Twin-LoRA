<div align="center">

# Manish Lip-Sync LoRAs

**Three character LoRAs that turn a line of text into a video of Manish saying it.**

Wan 2.1 &nbsp;·&nbsp; LTX-Video 2.3 &nbsp;·&nbsp; LTX-Video 2.5

![Wan 2.1](https://img.shields.io/badge/Wan_2.1-video_only-6c757d)
![LTX 2.3](https://img.shields.io/badge/LTX_2.3-video_+_voice-1f6feb)
![LTX 2.5](https://img.shields.io/badge/LTX_2.5-video_+_voice-2ea043)
![ComfyUI](https://img.shields.io/badge/ComfyUI-core_nodes_only-f0883e)
![ai-toolkit](https://img.shields.io/badge/trained_with-ai--toolkit-8250df)

</div>

---

## What this project is

A **LoRA** is a small add-on file that teaches a big video model something new without retraining the whole model.
Here, each LoRA teaches a video model one person: **Manish**, his face, the way he moves and (for LTX) his voice.

You write the line he should say, and the model makes the video:

```
Manish says "I am doing my assignment today."
```

The project was done in three steps, each one building on what the last one taught:

1. **Wan 2.1 LoRA**: the first try. A small 1.3B model, silent video of Manish mouthing the words.
2. **LTX 2.3 LoRA**: a 22B model that makes the **video and his voice together** in one pass.
3. **LTX 2.5 LoRA**: the same idea on LTX 2.5, trained much longer. It is faster, looks more like a real webcam,
   and was good enough to make **10 finished videos** (talks, a quiz, a podcast, a news show, cartoons).

At the end, the [comparison](#comparison-and-evaluation) shows how the models were measured against each other and why
LTX 2.5 was chosen for the finished videos.
