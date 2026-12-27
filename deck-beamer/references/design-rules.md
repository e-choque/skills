# Design rules and LaTeX pitfalls

1. [Design rules](#1-design-rules): from Paul Goldsmith-Pinkham's beamer-tips, https://github.com/paulgp/beamer-tips (`slides.tex`), in our own words
2. [How to do it with the template](#2-how-to-do-it-with-the-template)
3. [Pitfalls](#3-pitfalls): mistakes made in real decks, and how to avoid them

## 1. Design rules

**Content**
- One point per slide. Better one point made well than a screen of text.
- Keep lines short (about 45 to 75 characters), and each sentence on one line if possible.
- Do not shrink the font to fit more text. Too much text means a backup slide with a link.
- In 16:9, two columns with a graphic on one side beat a list of bullets.

**Figures**
- Make the graphic the centre of the slide.
- Labels that look fine on a laptop are unreadable when projected. Make them larger than seems necessary.
- To walk through versions of a figure, swap them with `\only<n>` and keep the same axes, so only the data move.
- The figure's background should match the slide's.

**Tables**
- `booktabs` rules, no vertical lines, no `table` environment (it floats).
- Show only the rows that make the point. Highlight the cell to look at.
- Rows or columns can be revealed with clicks. It is fiddly: rehearse it, and weigh keeping the attention against showing the whole context.

**Colour**
- Two or three colours. Avoid pairs that colour-blind people confuse. Our palette: blue, orange, green, grey, with yellow for what to remember.
- In a very large room, consider a black background with white text.

**Equations**
- Do not overdo them. Colour the terms, and name them with `\underbrace{...}_{\text{...}}`.

**Overlays**
- A tool for figures and tables, not a habit. No transition effects.

**Structure and navigation**
- Remove the navigation symbols; keep the page number.
- Number the appendix apart (`appendixnumberbeamer`), so the total shown is the talk's.
- Link to backup slides from the talk, with a button, and back.
- In a long talk, a coloured divider slide between sections helps.

**Notes**
- `\note{...}` after the frame. `hide notes` makes the slides, `show only notes` makes the guide; `show notes on second screen=right` shows both.

## 2. How to do it with the template

| Want | Use |
|---|---|
| A message to remember | `\remember{...}` (yellow) |
| One big number | `\bignumber{cBlue}{98\%}` |
| Two or three ideas side by side | `\card{colour}{heading}{text}` inside `minipage`s |
| The date or sample of the data | `\datelabel{September 2022}` (top right) |
| Bullets that breathe | `wideitemize` |
| A step that appears, without moving the rest | `\uncover<2->{...}` |
| Text that is replaced in the same place | `\only<1>{...}\only<2>{...}` |
| A cell highlighted on a click | `\only<2->{\cellcolor{cBlue!18}}` at the start of the cell |
| A button and its return | `\goto{app-x}{Text}`, `\goback{x}` |
| Return to a slide after its clicks | `\hyperlink{x<3>}{\beamerreturnbutton{Back}}` |
| Rows of a table written by a script | `\makeatletter\@@input file\makeatother` (a plain `\input` breaks `\bottomrule`) |

Explaining ideas that work well as drawings:
- **Dots on a line with a cutoff**: what a threshold does, and what happens when it moves.
- **Pass or fail against a grade**: with and without a cutoff.
- **Cards joined by × and =**: a product of two ideas.
- **Two numbers in two boxes, then the gap**: a difference in differences.

## 3. Pitfalls

**Layout**
- Text inside a TikZ shape makes the shape grow. For shapes of equal size, draw an empty node with `minimum size` and `inner sep=0pt`, and put the text in a second node on top.
- Two labels on one line collide when the text grows: LaTeX gives no warning. Put them on separate lines, or say a repeated word once in a legend. `build_deck.py` finds these.
- Cards side by side get different heights if their texts differ in lines. Give them the same number of lines, or draw equal rectangles with TikZ.
- A table too wide: shorten the words first, then reduce `\tabcolsep`, then `\small`. Never smaller.
- A lonely word at the end of a paragraph: choose the line break with `\\`.
- Minus signs in text: `\textminus0.73` matches the slide's font; `$-0.73$` does not.
- A notes page that is too long is cut at the bottom of the page. Shorten it or split it in two.

**Editing `.tex` files**
- Shell tools damage backslashes: in `sed` and in heredocs, `\t` can become a TAB (so `\tabcolsep` prints as "abcolsep") and `\\` can become `\`. Edit with the editor tool, or with a Python script saved to a file, that stops if the text to replace is not found exactly once.
- `-output-directory=$variable` is not expanded in PowerShell, and creates a folder with that name. Write the folder literally, or use `build_deck.py`.
- `\newcommand` inside a frame needs `[fragile]` or doubled `##`; define commands in the preamble.

**Content**
- A rounded number that does not match the sum on screen. If 0.55 × 0.85 is shown, show the result those two numbers give.
- A number that coincides by chance with another one on the slide (72% twice, for different reasons). Choose another example, or say it is a coincidence.
- "It fell 2%" when what was estimated is a difference against a comparison group. Say what was measured.
- An index that is the same on every date because it is recalculated on each date. Fix the reference, and explain why.
