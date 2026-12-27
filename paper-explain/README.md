# paper-explain

Explains academic papers section by section, with intuition, equations, small worked examples and diagrams. It is designed for **economics, econometrics, causal inference and policy research**, and it always separates what the paper says from what the assistant adds.

## When to use it

| Situation | Use this skill |
|---|---|
| Understand a paper in depth, in its original order | ✅ |
| Derive an equation or understand an estimator and its assumptions | ✅ |
| Interpret a figure or table, and what it does not show | ✅ |
| Judge whether the evidence supports the claims | ✅ |
| Adapt a published method to your own data or proposal | ✅ |
| Look up a single fact | ❌ |

## How it works

For each important section, the skill follows the same path:

**source claim → intuition → equation → derivation → small example → picture → interpretation → limits**

You choose the depth: a short overview, a full explanation, a close look at the method, an adaptation to your own study, or a critical review.

![Example diagram: an inner treated ring and an outer comparison ring around an intervention](assets/rings-illustrative.svg)

*One of the teaching diagrams included with the skill. The data are invented. See also the [example lesson](examples/spatial-did-mini-lesson.md).*

## Example prompts

- `Use paper-explain to explain this PDF in depth, section by section. Show key equations, a synthetic worked example and visual diagrams.`
- `Use paper-explain in methods-lab mode to derive the estimator in Section 4 and explain its identifying assumptions.`
- `Use paper-explain to read this research paper and my concept note; propose an empirical strategy that fits my actual variables.`
- `Use paper-explain to explain Figure 2 and tell me which claims are directly supported by the plotted evidence.`

## Safeguards

- Invented examples and diagrams are always labeled as such, never presented as results of the paper.
- Claims about the paper point to its section, page, equation, figure or table.
- The skill says when it cannot read or verify something.
- It does not call a result causal only because the method is sophisticated.

## Files

| File or folder | Purpose |
|---|---|
| `SKILL.md` | The instructions the assistant follows |
| `references/` | Guidance on teaching, methods, sources, visuals, transfer and quality |
| `templates/` | Outlines for a full lesson, an evidence ledger and a research design |
| `examples/` | A short lesson on spatial difference-in-differences, with invented data |
| `assets/` | Two original teaching diagrams |
| `scripts/` | Optional: regenerate the diagrams and check the folder |

## Requirements

None to use the skill. The optional scripts need only Python 3, with no extra packages.

## Credits

The text, examples and diagrams were written for this skill. It uses ideas from:

- [study-paper](https://github.com/v0lka/skills/tree/main/research/study-paper) (v0lka): adapting the depth to the reader, checking claims against evidence, and separating the paper's claims from the reviewer's.
- [academic-paper-review](https://github.com/bytedance/deer-flow/tree/main/skills/public/academic-paper-review) (ByteDance DeerFlow): reading the full methods and results, and structured criticism of the method.
- [paper-reading-skill](https://github.com/xiaofengShi/paper-reading-skill) (xiaofengShi): visual explanations tied to the source, and separate brief and deep readings.
- Butts, Kyle (2023). "JUE Insight: Difference-in-differences with geocoded microdata." *Journal of Urban Economics* 133, 103493. [doi.org/10.1016/j.jue.2022.103493](https://doi.org/10.1016/j.jue.2022.103493). Explaining this paper shaped the teaching pattern; the example lesson is invented, not copied from it.

The folder structure follows the [Agent Skills specification](https://agentskills.io/specification) and OpenAI's [guide to building skills](https://learn.chatgpt.com/docs/build-skills). More detail in [references/inspirations.md](references/inspirations.md).

## License

[MIT](../LICENSE)
