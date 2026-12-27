# paper-animation

Turns an academic paper, working paper or project report into an **animated explainer video of up to 2 minutes** (usually 60–120 seconds), with narration, for people who are not specialists: decision makers, donors and the general public.

**You get:** a 1920×1080 MP4 video, separate `.srt` subtitles, an editable script, a storyboard page and voice samples.

## What you need

**Required**
- **The paper or report.** The PDF is enough: the skill reads it and extracts the problem, the method, 2–4 key numbers, the result and its policy relevance.

**Strongly recommended**
- **The official presentation** (`.pptx` or PDF), if there is one. The skill compares every number with it and tells you if the sources disagree. It can also extract images and videos embedded in a `.pptx`.
- **Photos of the place or project**, used mainly in the opening (8–10 seconds, with a slow zoom).
- **Logos** of the partners and institutions, and photo credits if the audience requires them.

**Optional**
- **High-resolution figures** (original PNG or PDF) or the **data behind the charts**. Without them, the skill crops the figures from the PDF or redraws low-resolution charts from their values.
- **LaTeX source or plain text.** It can make the text and figures easier to extract, but the PDF is enough.
- **Your own voice recording**, if you choose that option.

**Not needed**
- **A script.** The skill writes it from the paper, at about 145 words per minute (about 290 words for 2:00), and you edit it. To get ahead, you can fill in [`assets/script-template.md`](assets/script-template.md).
- **Music.** It is composed in code and never downloaded.

## How it works: four stages, each with your approval

The skill stops at the end of each stage and waits for your approval, unless you tell it to skip one.

| Stage | What it produces | What you do |
|---|---|---|
| **0. Plan** | Structure with timings, visual approach, voice options and a list of missing materials | Approve or adjust; choose the voice and language; send the materials |
| **1. Script** | Editable document with one table per part (Scene · Narration · On screen · Visual), the source of each number and the open points | Edit the narration in the document |
| **2. Storyboard** | One still frame per scene and a review page with narration, animation notes and sources | Correct the design here, where it is cheaper than in the video |
| **3. Video** | MP4 and SRT, then new versions from your comments, with every change logged in the script | Give comments; each new version is numbered (`_v2`, `_v3`…) |

The story always follows **hook → body → closer** and covers the problem, what the work contributed and why it matters.

**Voice:** you can choose an offline AI voice (Piper), your own recording, or files you generate with a cloud text-to-speech service. For your own recording, the skill gives you a script with one take per scene, named `s1`, `s2`, …, `sN`, and fits the video to your takes.

## Example prompt

> Use paper-animation. I attach the paper (PDF) and the workshop presentation (pptx). I want a 90-second video in Spanish for city officials, with an AI voice. I also attach 3 photos of the study area and the partners' logos.

## Safeguards

- Every number on screen points to a page, table, figure or slide.
- The video never claims more than the paper does. If you ask to remove a caveat, the skill rephrases it positively without reversing the finding.
- Subtitles stay in the `.srt` file, not in the picture.
- Before delivery, it checks for cut-off text, overlapping elements, the year or period on every map and chart, the duration, and the balance between voice and music.

## Requirements and time

The assistant must be able to run code, with Python, ffmpeg and Playwright available, because the video is rendered frame by frame. A full render (about 3,000 frames for 100 seconds) takes about 30 minutes and runs in the background. Changes to the audio alone do not need a new render.

## License

[MIT](../LICENSE)
