# Digital Instructor LoRA project page

Project page for the paper *Digital Instructor LoRA: An Audio-Video Diffusion Adapter for Multi-Format Construction Safety Training Videos* (Manish Katel and Mirsalar Kamari, University of Southern Mississippi).

It is a static site (plain HTML, CSS and JS, no build step), based on the
[Academic Project Page Template](https://github.com/eliahuhorwitz/Academic-project-page-template).

## Run it locally

```
cd docs
python serve.py
```

Then open http://localhost:8000. `serve.py` is a small static server that supports byte ranges, so the videos can be seeked.

## Deploy on Vercel

1. Import this repository in Vercel (Add New, Project).
2. Set **Root Directory** to `docs`.
3. Set **Framework Preset** to `Other`, and leave the build command empty.
4. Deploy.

`vercel.json` serves the folder as it is, and `.vercelignore` leaves out `serve.py` and this README.

## Contents

- `index.html`: the page
- `static/videos/`: the teaser, the six finished format videos and six capability clips
- `static/images/`: paper figures, video posters and the join comparison frames
- `static/pdfs/paper.pdf`: the paper
