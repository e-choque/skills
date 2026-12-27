# Design references and inspiration

Reviewed November 17, 2026. These sources informed design patterns, **not** paper-specific claims. The bundled `paper-explain` prose, examples and diagrams are newly written.

1. **Agent Skills open specification** — https://agentskills.io/specification
   - Adopted `SKILL.md` with frontmatter and focused on-demand references/assets/scripts; respects skill naming/description requirements and progressive disclosure.
2. **OpenAI: Build skills** — https://learn.chatgpt.com/docs/build-skills
   - Adopted targeted descriptions that support activation, self-contained skill folders and portable, optional resources.
3. **v0lka/skills: study-paper** — https://github.com/v0lka/skills/blob/main/research/study-paper/SKILL.md
   - Inspired by depth-sensitive teaching, claim-to-evidence checking and clearly distinguishing source claims from reviewer inference.
4. **ByteDance DeerFlow: academic-paper-review** — https://github.com/bytedance/deer-flow/blob/main/skills/public/academic-paper-review/SKILL.md
   - Inspired by reading the full methods/results and applying structured methodological criticism, rather than treating a summary as review.
5. **xiaofengShi/paper-reading-skill** — https://github.com/xiaofengShi/paper-reading-skill
   - Inspired by source-grounded visual readings and separating brief/deep analysis; `paper-explain` intentionally does not require its HTML renderer or copy its code.
6. **Kyle Butts (2023)** — https://doi.org/10.1016/j.jue.2022.103493
   - The paper whose explanation shaped the teaching pattern of this skill: nested rings; contaminated controls; spatial dose-response; first differencing; assumptions; interpretation; adaptation. The bundled worked example is synthetic, not copied from this article.

Citation: Butts, Kyle (2023). “JUE Insight: Difference-in-differences with geocoded microdata.” *Journal of Urban Economics* 133, 103493.
