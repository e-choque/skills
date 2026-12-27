# AI skills for economists

Three skills that help researchers read, present and share academic papers with an AI assistant. A skill is a folder of instructions that the assistant follows when a task calls for it.

| Skill | What it does | Ideas from |
|---|---|---|
| [paper-explain](paper-explain/) | Explains a paper section by section, with intuition, math, small worked examples and diagrams | [study-paper](https://github.com/v0lka/skills/tree/main/research/study-paper), [DeerFlow](https://github.com/bytedance/deer-flow), [paper-reading-skill](https://github.com/xiaofengShi/paper-reading-skill), [Butts (2023)](https://doi.org/10.1016/j.jue.2022.103493) |
| [deck-beamer](deck-beamer/) | Makes Beamer slides and a speaking guide from a single `.tex` file | [beamer-tips](https://github.com/paulgp/beamer-tips) by Paul Goldsmith-Pinkham |
| [paper-animation](paper-animation/) | Turns a paper or project report into a narrated, animated video of up to two minutes | – |

The README of each skill explains when to use it, what it needs and who is credited.

## Install

First, download this repository (**Code → Download ZIP**, then extract it) or clone it:

```bash
git clone https://github.com/e-choque/skills.git
```

**Claude Code.** Copy the folder of the skill you want into `~/.claude/skills/` (all your projects) or into `.claude/skills/` inside one project:

```bash
mkdir -p ~/.claude/skills
cp -r skills/paper-explain ~/.claude/skills/
```

Then type `/paper-explain`, or describe your task and let Claude choose the skill.

**Claude app.** Make a ZIP of one skill folder, with the folder itself at the root of the ZIP. In the sidebar, open **Plugins → Add → Upload plugin** and choose the ZIP. Code execution must be turned on in **Settings → Capabilities**. If your sidebar shows **Customize** instead, see [Claude's help page](https://support.claude.com/en/articles/12512180-using-skills-in-claude).

**OpenAI Codex.** Copy the folder into `~/.agents/skills/`, or into `.agents/skills/` inside a repository. Type `$` to mention the skill.

## Use with care

AI assistants make mistakes. Check every number, equation and citation against the original paper before you use it.

## Author and license

Designed by [Edison Choque-Sanchez](https://e-choque.github.io) and written with the help of AI. Released under the [MIT License](LICENSE).
