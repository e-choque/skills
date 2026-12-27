# ============================================================================
# Build a Beamer deck and its speaking guide, and check both
# ============================================================================
#
# Purpose:
#     Compiles one .tex file into two PDFs (the slides and the speaking guide)
#     and looks for the problems that LaTeX does not report: text that overlaps
#     or runs off the page, a clock that does not add up, a button that leads
#     nowhere, notes too long for their time. It also draws every page in small
#     size, so that all of them can be looked at quickly.
#
# Inputs:
#     A .tex file made from the skill's template.tex (it needs the \shownotes
#     switch and the commands \say, \goto and \goback).
#
# Outputs:
#     In the build folder: <deck>.pdf, <deck>_notes.pdf, and sheets of page
#     images (sheet_slides_1.png, sheet_notes_1.png, ...). With --install, the two
#     PDFs are also copied next to the .tex file, replacing earlier ones.
#
# Notes:
#     python build_deck.py path/to/deck.tex [--build-dir FOLDER] [--install]
#     Needs pdflatex. The page checks and the images need PyMuPDF; without it,
#     the script says so and checks the rest.
#     Exit code: 0 = no problem found; 1 = LaTeX failed; 2 = something to fix.
#     The checks help, but do not replace looking at the pages: a drawing can
#     be wrong without any word overlapping.
# ============================================================================

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

# ----------------------------------------------------------------------------
# ### 1. Compile
# ----------------------------------------------------------------------------


def compile_pdf(tex, build, jobname, notes, passes):
    """Runs pdflatex `passes` times. Returns the lines of the error, or []."""
    # The speaking guide is the same file, with \shownotes defined first.
    source = r"\def\shownotes{1}\input{%s}" % tex.name if notes else tex.name
    command = ["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
               "-output-directory=" + str(build), "-jobname=" + jobname, source]
    for _ in range(passes):
        run = subprocess.run(command, cwd=tex.parent, capture_output=True, text=True,
                             encoding="utf-8", errors="replace")
        if run.returncode != 0:
            return [line for line in run.stdout.splitlines() if re.match(r"!|l\.\d+", line)][:6] or ["unknown error"]
    return []


def log_problems(log_file):
    """Overfull boxes above 2 pt, broken references and missing characters."""
    text = log_file.read_text(encoding="utf-8", errors="replace")
    problems = []
    for kind, size, where in re.findall(r"Overfull \\([hv])box \(([\d.]+)pt too \w+\)([^\n]*)", text):
        if float(size) > 2:
            side = "wide" if kind == "h" else "high"
            problems.append("too %s by %s pt%s" % (side, size, where))
    problems += re.findall(r"(?:Reference|Hyper reference|Citation) `[^']*'[^\n]*undefined", text)
    problems += sorted(set(re.findall(r"Missing character: [^\n]*", text)))
    return sorted(set(problems))


# ----------------------------------------------------------------------------
# ### 2. Check the source: clock, buttons, speaking speed
# ----------------------------------------------------------------------------


def read_arguments(text, position, count):
    """Reads `count` {arguments} that start at `position`, matching braces."""
    arguments = []
    for _ in range(count):
        while position < len(text) and text[position] in " \n\t%":
            position += 1
        if position >= len(text) or text[position] != "{":
            return None
        depth, start = 0, position + 1
        while position < len(text):
            character = text[position]
            if character == "\\":                 # skip escaped characters such as \{
                position += 2
                continue
            if character == "{":
                depth += 1
            elif character == "}":
                depth -= 1
                if depth == 0:
                    break
            position += 1
        arguments.append(text[start:position])
        position += 1
    return arguments


def seconds(clock):
    minutes, secs = clock.split(":")
    return 60 * int(minutes) + int(secs)


def spoken_words(note):
    """Words said aloud: without the grey \\gy{...} remarks and LaTeX commands."""
    position = note.find(r"\gy{")
    while position >= 0:
        argument = read_arguments(note, position + 3, 1)
        if argument is None:
            break
        note = note[:position] + note[position + len(argument[0]) + 5:]
        position = note.find(r"\gy{")
    note = note.replace("[Click]", " ")
    note = re.sub(r"\\[a-zA-Z]+\*?", " ", note)
    return len(re.findall(r"[A-Za-z0-9'\u00c0-\u024f]+", note))


def source_problems(tex_text):
    """Returns (problems, remarks) found in the .tex file."""
    problems, remarks = [], []
    # Comments and the definitions of the commands are not part of the talk.
    text = re.sub(r"(?<!\\)%[^\n]*", "", tex_text)
    body = text[text.find(r"\begin{document}"):]

    clock, notes = 0, 0
    for match in re.finditer(r"\\say(?=\s*\{)", body):
        arguments = read_arguments(body, match.end(), 4)
        if arguments is None or not re.fullmatch(r"\d+:\d\d", arguments[1]) or not re.fullmatch(r"\d+:\d\d", arguments[2]):
            problems.append("a \\say note is not {slide}{m:ss}{m:ss}{text}")
            continue
        title, time, end, note = arguments
        notes += 1
        clock += seconds(time)
        if clock != seconds(end):
            problems.append("clock of '%s': it says %s, the times add up to %d:%02d" % ((title, end) + divmod(clock, 60)))
        speed = 60 * spoken_words(note) / max(seconds(time), 1)
        if seconds(time) >= 30 and speed > 150:
            problems.append("'%s' is too long: %d words a minute (aim for 90 to 130)" % (title, speed))
    remarks.append("the talk lasts %d:%02d, with notes for %d slides" % (divmod(clock, 60) + (notes,)))

    labels = re.findall(r"\\begin\{frame\}[^\n]*?label=([\w-]+)", body)
    targets = re.findall(r"\\go(?:to|back)\{([\w-]+)\}", body) + re.findall(r"\\hyperlink\{([\w-]+)(?:<\d+>)?\}", body)
    for target in sorted(set(targets) - set(labels)):
        problems.append("a button leads to '%s', which does not exist" % target)
    for label in sorted(set(label for label in labels if labels.count(label) > 1)):
        problems.append("two slides have the label '%s'" % label)

    # Every slide of the talk has a note; every appendix slide has a button to it.
    talk, _, appendix = body.partition(r"\appendix")
    frames = len(re.findall(r"\\begin\{frame\}", talk))
    if frames != len(re.findall(r"\\say(?=\s*\{)", talk)):
        problems.append("the talk has %d slides but %d pages of notes" % (frames, len(re.findall(r"\\say(?=\s*\{)", talk))))
    for label in re.findall(r"\\begin\{frame\}[^\n]*?label=([\w-]+)", appendix):
        if label not in targets and "ref" not in label:
            problems.append("no button leads to the appendix slide '%s'" % label)
    return problems, remarks


# ----------------------------------------------------------------------------
# ### 3. Check the pages: text off the page or on top of other text
# ----------------------------------------------------------------------------


def page_problems(pdf_file, fitz):
    """Compares the position of every word with the page and with the others."""
    problems, seen = [], set()
    flags = fitz.TEXT_PRESERVE_LIGATURES | fitz.TEXT_PRESERVE_WHITESPACE      # keeps the text outside the page too
    with fitz.open(pdf_file) as document:
        for number, page in enumerate(document, start=1):
            width, height = page.rect.width, page.rect.height
            words = [w for w in page.get_text("words", flags=flags) if len(re.findall(r"\w", w[4])) >= 2]
            for x0, y0, x1, y1, word in (w[:5] for w in words):
                if x0 < -1 or x1 > width + 1 or y0 < -1 or y1 > height + 1:
                    key = ("off", word)
                    if key not in seen:
                        seen.add(key)
                        problems.append("page %d: '%s' is off the page" % (number, word))
            for i, a in enumerate(words):
                for b in words[i + 1:]:
                    across = min(a[2], b[2]) - max(a[0], b[0])
                    down = min(a[3], b[3]) - max(a[1], b[1])
                    if across <= 1.5 or down <= 0:
                        continue
                    if down > 0.5 * min(a[3] - a[1], b[3] - b[1]) and across > 0.12 * min(a[2] - a[0], b[2] - b[0]):
                        key = tuple(sorted((a[4], b[4])))
                        if key not in seen:                  # once, not on every click
                            seen.add(key)
                            problems.append("page %d: '%s' overlaps '%s'" % (number, a[4], b[4]))
    return problems


def draw_sheets(pdf_file, build, name, fitz, columns=2, rows=3):
    """Draws the pages in groups of six, to look at all of them quickly."""
    for old in build.glob("sheet_%s_*.png" % name):
        old.unlink()
    sheets = []
    with fitz.open(pdf_file) as document:
        width, height, gap = document[0].rect.width, document[0].rect.height, 8
        for first in range(0, len(document), columns * rows):
            sheet = fitz.open()
            page = sheet.new_page(width=columns * width + gap, height=rows * height + 2 * gap)
            page.draw_rect(page.rect, color=(0, 0, 0), fill=(0, 0, 0))
            for k in range(first, min(first + columns * rows, len(document))):
                row, column = divmod(k - first, columns)
                left, top = column * (width + gap), row * (height + gap)
                spot = fitz.Rect(left, top, left + width, top + height)
                page.draw_rect(spot, color=(1, 1, 1), fill=(1, 1, 1))
                page.show_pdf_page(spot, document, k)
            file = build / ("sheet_%s_%d.png" % (name, first // (columns * rows) + 1))
            page.get_pixmap(dpi=85).save(file)
            sheets.append(file)
    return sheets


# ----------------------------------------------------------------------------
# ### 4. Run everything
# ----------------------------------------------------------------------------


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Build and check a Beamer deck and its speaking guide.")
    parser.add_argument("tex", help="the .tex file")
    parser.add_argument("--build-dir", help="folder for the compiled files (default: _build next to the .tex)")
    parser.add_argument("--passes", type=int, default=2, help="times to run LaTeX (default 2)")
    parser.add_argument("--install", action="store_true", help="copy the two PDFs next to the .tex, replacing earlier ones")
    options = parser.parse_args()

    tex = Path(options.tex).resolve()
    if not tex.is_file():
        sys.exit("Not found: %s" % tex)
    if shutil.which("pdflatex") is None:
        sys.exit("pdflatex is not installed or not in the PATH.")
    build = Path(options.build_dir).resolve() if options.build_dir else tex.parent / "_build"
    build.mkdir(parents=True, exist_ok=True)

    total = 0
    outputs = [("slides", tex.stem, False), ("notes", tex.stem + "_notes", True)]
    for name, jobname, notes in outputs:
        errors = compile_pdf(tex, build, jobname, notes, options.passes)
        if errors:
            print("LaTeX FAILED (%s):" % name)
            print("\n".join("  " + line for line in errors))
            sys.exit(1)

    try:
        import pymupdf as fitz
    except ImportError:
        try:
            import fitz
        except ImportError:
            fitz = None
            print("PyMuPDF is not installed: the pages are not checked or drawn.")

    problems, remarks = source_problems(tex.read_text(encoding="utf-8"))
    print("\n".join("- " + remark for remark in remarks))
    for problem in problems:
        print("  FIX:", problem)
    total += len(problems)

    reported = []
    for name, jobname, _ in outputs:
        pdf = build / (jobname + ".pdf")
        # The guide also typesets the slides, so it repeats their warnings.
        found = [p for p in log_problems(build / (jobname + ".log")) if p not in reported]
        reported += found
        if fitz is not None:
            found += page_problems(pdf, fitz)
            sheets = draw_sheets(pdf, build, name, fitz)
            with fitz.open(pdf) as document:
                print("- %s: %d pages, %s" % (name, len(document), pdf))
            print("  look at: " + ", ".join(sheet.name for sheet in sheets))
        for problem in found:
            print("  FIX (%s):" % name, problem)
        total += len(found)

    if options.install:
        for _, jobname, _ in outputs:
            shutil.copy2(build / (jobname + ".pdf"), tex.parent / (jobname + ".pdf"))
        print("- copied next to the .tex: %s.pdf, %s_notes.pdf" % (tex.stem, tex.stem))
    print("Problems to fix: %d" % total)
    sys.exit(2 if total else 0)


if __name__ == "__main__":
    main()
