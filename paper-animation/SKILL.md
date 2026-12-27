---
name: "paper-animation"
description: "Turn an academic paper or project report into a short (≤2 min) animated explainer video with narration, from plan to script doc, storyboard and rendered MP4."
---

# Paper → animated explainer video

Use when the user wants a short video (typically 60–120 s) that explains an academic paper, working paper or project report to a non-specialist audience (policy makers, donors, the public). The output is a 1920×1080 MP4 with narration, plus a separate SRT. The workflow has approval gates; never skip one unless the user says so.

## Principles (non-negotiable)

1. **Every number traces to a page, table, figure or slide.** Keep a source line per scene. When an official presentation or deck exists alongside the paper, cross-check every figure and claim against it and flag any discrepancy to the user (e.g. two sources giving different unit sizes) instead of picking one silently.
2. **Keep the paper's own hedging, phrased positively.** Never claim more than the paper does. If the user asks to drop a caveat, remove the negative phrasing but do not invert the finding; say what the finding supports.
3. **No burned-in captions.** Clean picture; deliver subtitles as a separate `.srt`.
4. **Music is composed, never downloaded.** Generate a royalty-free cue in code (see Audio). Never fetch tracks from the web.
5. **Three parts the story must carry:** the problem, what the work changed (method/result/product/capacity), why it matters. Map them onto Hook → Body → Closer.

## Workflow

### Gate 0 — Plan (chat)
Read the paper and every attachment (reports, decks, images, embedded videos: unzip `.pptx` and inspect `ppt/media/`). Extract: the problem, the method in one sentence, 2–4 concrete numbers, the result, any capacity-building or policy uptake, partners, logos, usable photos/figures. Propose: structure with timings, visual approach, voice option, and the list of assets needed from the user. Ask the user to choose narration: AI voice (Piper, offline), their own recording, or files from a cloud TTS they generate. Ask language. Wait for approval.

### Gate 1 — Script doc
Create an editable doc (Claude Docs when available; otherwise a markdown file) with one table per part: Scene · Narration · On screen · Visual, plus a source line and open points per section (`assets/script-template.md` has this layout). Target ≈145 words/min (≈290 words for 2:00). The user edits the narration there; re-read the doc before every re-cut.

### Gate 2 — Storyboard
Build one static 1920×1080 frame per scene as HTML/CSS, render with Playwright, and publish a review page (frame + narration + animation notes + assets + sources per scene, timing table, open points). Fix layout here, not in the video.

### Gate 3 — Video
Animate, voice, music, render. Deliver MP4 + SRT. Then iterate from feedback; log every change in the script doc.

## Production method (works offline in the sandbox)

- **Animation:** one `anim.html` with all scenes absolutely positioned; every motion is a paused Web Animation (`el.animate(..., {fill:'both'})`) plus per-frame functions for counters; a global `window.seek(t)` sets `currentTime` on all animations. **Use exactly one keyframe track per scene for fade in/out** (an extra fade-out animation back-fills opacity 1 and covers earlier scenes).
- **Timeline follows the audio:** synthesize narration first, measure each take with `ffprobe`, set `scene length = narration + 1.0 s`, voice starts at scene start + 0.4 s. Keep the whole timeline in one `TIMELINE` object exported from the page; all in-scene offsets are relative to the scene start.
- **Render:** Playwright screenshots frame by frame at 30 fps (`seek(n/fps)` then `screenshot`), then `ffmpeg -framerate 30 -i f%05d.png -i audio.m4a -c:v libx264 -pix_fmt yuv420p -crf 18`. ~3,000 frames ≈ 30 min; run in background and tell the user.
- **Embedded video clips:** Playwright's Chromium has no H.264; convert to VP9 webm (`libvpx-vp9`, background, slow) and seek the `<video>` element inside `seek()` awaiting `seeked`.
- **Figures from a report:** crop map panels *below* their embedded titles and write your own captions (embedded titles get cut off). Redraw low-resolution charts (e.g. 640×480) natively from their values instead of pasting them.
- **Opener:** 8–10 s with no voice: a place photo with slow push-in, eyebrow line, two-line title, one-line subtitle arriving in stages. It is the attention hook; give it time.
- **Spot-check** 8–10 timestamps as a contact sheet before the full render; look for overlaps and cut-off labels.

## Audio

- **AI voice:** Piper (`rhasspy/piper` GitHub releases; binary `piper_linux_x86_64.tar.gz`, voices from release `v0.0.2`, e.g. `voice-en-us-ryan-high`). Cloud TTS and Hugging Face are usually blocked; GitHub releases work. Use `--length_scale 0.94 --sentence_silence 0.3`; one WAV per scene. Offer 3–4 voice samples on the same sentence and let the user pick.
- **Own voice / cloud TTS:** give the user a recording script with one take per scene, named `s1…sN`; fit the timeline to the takes.
- **Music:** compose in numpy (pad chords from detuned soft saws through a 2nd-order low-pass, a plucked arpeggio, a slow sub pulse; e.g. Am–F–C–G, 4 s per bar), full level in the opener, ducked to ~0.3 under every narration segment (gain envelope from the timeline, smoothed 250 ms), 2 s fade in, 5 s fade out. Mix with ffmpeg `amix` + `alimiter`.
- **SRT:** one cue per scene from the timeline (start = scene start + lead, end = start + take duration).

## Deliverables
`<Project>_video_vN.mp4`, `<Project>_video_vN.srt`, the script doc, the storyboard page, voice samples. Version every re-cut; audio-only changes do not need a re-render.

## Checklist before sending
- Every on-screen number matches the source line; discrepancies between sources flagged.
- No wording stronger than the paper; no caveat silently inverted.
- No cut-off labels, no overlapping elements, year/period visible on every map or chart.
- Duration within the requested limit; voice starts after the opener; music ducks under voice.
- Photo credits and partner logos requested if the audience requires them.