# Original-order section teaching playbook

Build a faithful table of contents, then for every substantive original section use the seven-part micro-lesson: **question → intuition → formal claim → evidence/figure → assumptions → limitation → bridge**. Scale the level of math and visuals to user interest.

| Paper section type | What to teach | Typical visualization / worked illustration |
|---|---|---|
| Abstract | Question, method, unit, headline finding, author claim vs verified result | One-line design schematic |
| Introduction | Puzzle, causal or statistical challenge, why previous methods inadequate, contribution | Counterexample before method |
| Institutional background | Treatment timing, who/where affected, assignment mechanism, external validity | Annotated event timeline or map if grounded |
| Literature | What comparator papers establish; what is genuinely new | 3-column contribution matrix |
| Data | Observation unit, sample, panel/cross-section, measurement, aggregation, missingness, linkages | Dataset flow and variable dictionary |
| Theory/Model | Objective function or outcome model, notation, assumptions, identification | Symbol table, stepwise derivation, causal/spatial diagram |
| Estimation | Exact regression/estimator, how calculated, tuning, FE, inferential method | Estimation pipeline or synthetic numeric example |
| Results | Design/table/figure interpretation, point estimate, unit, SE/CI, heterogeneity | True figure walkthrough; labeled redrawn schematic |
| Robustness | Which failure mode each check probes; why it does or does not validate assumptions | Sensitivity table; explicit null / alternative |
| Discussion | Mechanisms, policy claims, bounded conclusions, alternative explanations | Evidence-strength matrix |
| Conclusion | Claims actually established vs more speculative policy implications | What we learned / still don't know |
| Appendices | Proofs, simulation details, data cleaning, extra figures needed for core result | Proof ladder or DGP-to-estimator flow |

## Practical choreography
1. Start with paper identity, purpose, and a **one-minute intuition** before equations.
2. State what a conventional or tempting alternative does wrong; this creates motivation for the new method.
3. For every equation: annotate variables, units, and indices; show one toy observation; explain why the algebra is important for identification. Do not skip from model to estimate without the assumptions.
4. Use a clean hypothetical numerical example with easy arithmetic. Label the example as invented, and keep synthetic numbers visibly distinct from reported results.
5. Walk the user's eyes around a major original figure: x-axis → y-axis → groups/lines → uncertainty → author's takeaway → qualification.
6. Close a section by explaining how the next section solves the problem it raised.
7. Include a small reading check only if teaching is requested; do not interrogate users when they want a quick explanation.

## Difficulty ladder
- **Beginner:** everyday intuition + definition of symbols + 1 simple calculation.
- **Intermediate:** equation derivations, assumptions, estimands, interpretation of regression coefficients.
- **Advanced:** identification proofs, asymptotic arguments, estimator consistency, post-selection inference, finite-sample behavior, alternative DGPs, replication diagnostics.

Do not inflate a quick summary. Do not dilute a detailed methodological request into a generic abstract paraphrase.

## Learning checkpoint examples
- "What does the control group estimate in this specification?"
- "Which assumption would be violated if the untreated outcome trend changed with distance?"
- "How does replacing a continuous distance by a binary buffer change the estimand?"
- "Would a flat pre-trend prove the identifying assumption? Why not?"

Answers should be given if requested; preserve a collaborative teaching tone.
