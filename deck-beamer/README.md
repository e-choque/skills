# deck-beamer

Makes a Beamer (LaTeX) presentation together with its **speaking guide**. One `.tex` file produces two PDFs: the slides, and a guide with what to say on each slide, a running clock, and background pages for the speaker to study.

## When to use it

| Situation | Use this skill |
|---|---|
| Prepare a talk, seminar or conference presentation in Beamer | ✅ |
| Add, change, move or fix a slide in an existing `.tex` deck | ✅ |
| Understand a slide well enough to present it | ✅ |
| PowerPoint files, Google Slides or posters | ❌ |

## How it works

1. **Asks and plans.** Who listens, for how long, which example and which results. You approve a table of slides before anything is written.
2. **Tells one story.** The idea, the ingredients, one real case worked by hand, the equation with the same numbers, the result, one honest limit.
3. **Writes the slides and the guide** from `assets/template.tex`.
4. **Builds and checks both PDFs.** The script looks for problems that LaTeX does not report: overlapping words, text off the page, a clock that does not add up, notes too long for their time, and buttons that lead nowhere.

## Example result

These pages come from the template included with the skill. The data are invented.

**Slides**

![Six example slides: title, main idea, a figure, and a table revealed in three steps](examples/slides.png)

**Speaking guide**

![Six example pages of the speaking guide, with the words to say, the time for each slide and a running clock](examples/speaking-guide.png)

## Example prompt

> Use deck-beamer to make a 15-minute seminar presentation of this paper for an audience of economists.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The instructions the assistant follows |
| `assets/template.tex` | Preamble and one example of each slide pattern, with invented data |
| `references/design-rules.md` | Design rules and LaTeX pitfalls |
| `scripts/build_deck.py` | Compiles both PDFs, checks them and draws every page |
| `examples/` | The page images shown above |

## Requirements

- A LaTeX installation with `pdflatex` and Beamer.
- Python 3 for the build script.
- [PyMuPDF](https://pymupdf.readthedocs.io) for the page checks and images. Without it, the script checks the rest and says so.

## Credits

The design rules summarize, in our own words, ideas from [beamer-tips](https://github.com/paulgp/beamer-tips) by Paul Goldsmith-Pinkham. No files from that project are included.

## License

[MIT](../LICENSE)
