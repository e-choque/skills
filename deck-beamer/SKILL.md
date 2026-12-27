---
name: deck-beamer
description: Create or edit a Beamer (LaTeX) presentation together with its speaking guide - a second PDF, also in Beamer, with what to say on each slide, a running clock, and study pages for the speaker. Follows Paul Goldsmith-Pinkham's beamer-tips. Use it whenever the user wants slides, a deck, a presentation, a talk, a seminar or conference presentation, or a speaking guide or speaker notes, even if they never say "Beamer"; and whenever they ask to add, change, move, fix or explain a slide in an existing .tex deck, or ask what a slide means so they can present it. Not for PowerPoint (.pptx) files, Google Slides, or posters.
---

# Beamer deck + speaking guide

Every presentation is **one `.tex` file that makes two PDFs**: the slides, and a speaking guide. The guide matters as much as the slides. The speaker studies from it, often while still learning the method, and may present in a second language. So write both for a smart person hearing this for the first time.

- `assets/template.tex`: preamble and one example of each slide pattern. Compiles as it is.
- `scripts/build_deck.py`: compiles both PDFs, checks them, draws every page.
- `references/design-rules.md`: the design rules and LaTeX pitfalls. Read it before writing or restyling slides.

## 1. Ask, then plan

Ask two to four questions before starting, with a recommended answer for each. Skip what the conversation already settles:

- **Who listens, and for how many minutes?** This fixes the number of slides: about one per minute.
- **Which example** will carry the explanation? One real case worked by hand beats a general description.
- **Which results** go in the talk, and which wait in the appendix?
- **How should it end?** Usually one picture.

Then show the plan as a table (slide title, what is seen, time) and get a yes. Rearranging a table is cheap; rearranging finished slides is not. If the project already has a deck, reuse its preamble so the decks match.

Raise confidentiality early: if the slides show data under an agreement, ask whether they may be shown outside the team.

## 2. Tell one story

The order that works for explaining a method:

1. **The idea**, with an everyday analogy (a doctor and symptoms, a choir, an exam).
2. **The ingredients**: what goes in.
3. **One real case, worked by hand.** This is the key slide; give it the most time.
4. **The equation, right after its example**, with the same numbers. Then the audience recognises it instead of decoding it.
5. **The result.**
6. **Why believe it, and one honest limit.**
7. **One last picture.**

Anything else goes to the appendix, behind a button.

**Never use a word, label or axis before the audience knows it.** This is the mistake that confuses people most, and it hides well because the author already knows the word. Check each slide: could someone who has seen only the previous slides read it? If not, move it later or rename it. A slide on why an alternative failed usually belongs after the method, not before.

**One name per thing**, the same on slides, axes, tables and guide. Use the real name of a variable or category ("operating system") with its values as examples ("iPhone"), not a value as if it were the category. Write the unit next to every number ("6 points", not "6"). Avoid idioms ("counting heads"): say "counting how many people there are".

## 3. Write the slides

Copy `assets/template.tex` and replace its invented content. `references/design-rules.md` has the full list; what matters most:

- **One idea per slide**, and the title states it ("Streets near the park gained more cafes", not "Results").
- **Figure or drawing first**, few words. Never shrink the font to make things fit: cut, or move to the appendix.
- **Two or three colours, each with one meaning** in the whole deck. Colour-blind safe: blue and orange, not red and green.
- **Draw figures at the size they are shown**, with text as large as the slide's.
- **Highlight** the cell that matters in a table. Reveal steps with clicks only where they help the explanation.
- **Every likely question** gets an appendix slide, a button to it, and a Back button.

Numbers come from the analysis outputs, not from memory. Have a script write the numbers the slides quote, and check the deck against it. Sums shown on a slide must add up with the rounded numbers as printed.

Say only what the evidence supports. "No clear effect" is not "no effect". Label invented examples as invented, on the slide.

## 4. Write the speaking guide

Three kinds of page, already defined in the template. Put each one right after its frame.

| Command | For | Read aloud? |
|---|---|---|
| `\say{slide}{0:50}{3:20}{text}` | Every slide of the talk: its time, and the clock when it ends | Yes |
| `\background{title}{text}` | What the speaker needs to understand to answer questions | No |
| `\extra{title}{1 minute}{text}` | An appendix slide, if its button is pressed | Yes, if used |

**`\say` pages are speech, not prose.** Short sentences. Plain words. Say "you" and "we". Around 90 to 120 words a minute leaves room to breathe. Mark clicks with `\textbf{[Click]}`, where they happen. Say what to look at ("the blue line", "the first row"). Mark the key slide. End with one or two grey lines, `\gy{If asked ...}`, for likely questions.

**`\background` pages teach.** In this order, because it is the order in which people understand:

1. One sentence to say aloud (`\sayline{...}`).
2. An everyday analogy.
3. The same idea with the deck's own numbers, in a small table.

Useful ones: where does this number come from? Why this choice and not another? What could confuse people here? Keep titles short, so they fit on one line.

**When the speaker asks "what does this slide mean?"**, answer in the chat the same way (sentence, analogy, small table) and put the explanation in the guide. Change the slide only when asked; but when the slide itself is the cause of the confusion, say so and propose the change, because the audience sees the slide and not the guide.

## 5. Build and check

```
python <this skill's folder>/scripts/build_deck.py path/to/deck.tex --build-dir FOLDER
```

On Windows, use `py` in place of `python`. The page checks need PyMuPDF; if it is missing, ask before installing it. Use a folder inside the project for `--build-dir` (follow the project's rule for temporary files). It prints `FIX` lines for what LaTeX does not report: words on top of each other, text off the page, a clock that does not add up, notes too long for their time, buttons that lead nowhere, slides without notes. Fix and rerun until there are none.

Then **look at every page**: open all the `sheet_*.png` files. The checker sees words, not drawings. Look for shapes of uneven size, crowded slides, a lonely word on a line, and labels too small to read from the back of a room. Expect two or three rounds.

When it is clean, rerun with `--install` to put both PDFs next to the `.tex`. If the project archives old versions, archive the current ones first, because `--install` replaces them.

## 6. Deliver

Send both PDFs. Say what is on each slide in a short table, how long the talk lasts, the one or two questions the audience will probably ask with their answers, and anything to settle before presenting. Do not commit unless asked.

For later changes: archive, edit, rebuild, look again. When a slide moves, its number, its clock and those of all the following slides change; the checker catches the clock.
