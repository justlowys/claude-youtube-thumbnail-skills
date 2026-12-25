# YouTube thumbnail skills for Claude Code

Make YouTube thumbnails from a menu of 17 named, proven styles. Each style has a sample, what video it is for, when to use it and a build recipe with working HTML. Claude reads your video, picks the style that fits, builds the thumbnail from real frames, renders it at 1280x720 and checks it at phone feed size.

Page with every sample: https://systems.justscale.io/thumbnail-kit/

## Install

In Claude Code:

```
claude plugin marketplace add justlowys/claude-youtube-thumbnail-skills
claude plugin install youtube-thumbnails@justscale-thumbnails
```

Then open Claude Code in a folder with your video. Say: "Make thumbnail options for this video."

## What is inside

| You want to | Skill |
|---|---|
| Make thumbnails for one video, start to finish | `make-thumbnail` |
| See the styles, or build in one named style | `thumbnail-styles` |
| Check a thumbnail before it goes live | `check-thumbnail` |

- `styles/STYLES.md` lists every style. `styles/<id>/` holds its `STYLE.md` recipe, `sample.jpg` and `example.html`.
- `scripts/kit.py` does the repeat work: frames from your video, rival thumbnails, and the check sheets.
- `scripts/render.py` turns a thumbnail made in HTML into a 1280x720 PNG and a 168 px copy.
- `scripts/cutout.py` cuts the person out of a video frame (Apple Vision on a Mac, rembg elsewhere).

## The rules it keeps

- A real person's face never goes into an image generator. Faces come only from frames of their own video.
- The words name a stake, not the topic. 2 to 5 words. Never the title again.
- Every word reads at 168 px wide.
- Only real numbers and real screenshots.

## Needs

Claude Code, Python 3.10 or newer with Pillow (`python3 -m pip install pillow`), Google Chrome (or Chromium or Edge), ffmpeg.

The people and places in the samples are made with AI. Nobody real is shown.

From JustScale. MIT licence.
