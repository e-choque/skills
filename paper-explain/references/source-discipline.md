# Source verification, claim discipline, and evidence tracing

## Four types of claims
1. **SOURCE FACT** — the article explicitly states/reports something: cite exact page/section/equation/figure/table. Preserve the authors' uncertainty and units.
2. **MATHEMATICAL CONSEQUENCE** — algebra or logic obtained from stated assumptions: display sufficient steps and name the assumption.
3. **SYNTHETIC ILLUSTRATION** — made-up numerical or diagrammatic example to teach. Mark "illustrative, not results from the paper" adjacent to it.
4. **ANALYST ASSESSMENT / PROPOSED EXTENSION** — a critical interpretation, transfer design, or suggestion. Label whose interpretation it is. Specify evidence needed to verify.

Never blur these types. If a source is silent, do not present context from general knowledge as a reported fact.

## Evidence ledger minimum fields
- Reference: complete source metadata and verified link/DOI, or document label.
- Locator: printed page + PDF page if different; section/equation/table/figure caption.
- Claim or value: quoted only very briefly or faithfully paraphrased.
- Evidence: design/data/formula/result and what supports it.
- Confidence: verified in source, inferred from source, or requires verification.
- Pedagogical illustration: yes/no.
- Limits and exceptions.

See `templates/evidence-ledger.md`.

## PDF and diagram reading
- Confirm that all pages are accessible, including the text of appendices.
- Compare extracted equations with rendered pages. PDF extraction can lose bars, indicator subscripts, inequality signs, footnote numbers, and Greek letters.
- A plot's color, line style and relative magnitudes can matter: inspect its image and read the caption. Never infer point estimates from a low-resolution plot unless clearly approximate.
- When a table is normalized or reports relative ratios, explain what the baseline denominator means.
- Distinguish publication date, online date, revision date; do not invent current status.
- If the document is a proposal with tracked changes, verify inserted/deleted content from the actual formatted version where feasible.

## Causal language checklist
- "Author estimates" or "paper reports" does not mean the design is correct.
- An identifying assumption is not the same as evidence for it.
- Pretrends can challenge an assumption; flat pretrends do not prove future parallel trends.
- Null estimates are not proof of zero effects without precision assessment.
- "Statistically significant" is not "economically important."
- Repeated observations of locations are not individual-level panels.
- A group share can fall even when its absolute count rises.
- Effects relative to an exposed reference are not automatically absolute effects relative to no treatment.

## Browsing
When authorized and useful, verify original journal DOI, official replication repository, package docs, corrigenda, and referenced studies. Clearly separate these from findings in the user's paper. Never quote extended copyrighted passages or reproduce entire figure images without rights; prefer user-provided figures, brief labeled paraphrases and novel diagrams.

## When verification fails
Say "I cannot confirm this from the supplied source"; report specifically which source/page is unavailable. Offer a conditional explanation, not a fabricated quotation or estimate. If the paper's equation conflicts with its narrative, quote equation number and show alternative interpretations only as alternatives.
