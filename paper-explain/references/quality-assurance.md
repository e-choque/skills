# Quality rubric and checks

Score each 0 (missing/incorrect), 1 (partial), or 2 (strong), aiming for ≥ 16/18 on a detailed technical explanation.

| Dimension | 2-point standard |
|---|---|
| Source completeness | Actually examined the full relevant paper, captions, appendices and figures; no unverified attribution |
| Fidelity | Exact section/notation/equation mapping; empirical facts/metrics anchored |
| Economic intuition | Explains why estimator is needed with a convincing simple story |
| Mathematical clarity | Defines variables, equation type, transformations, identifying step, consistent units |
| Identification | Specifies estimand, counterfactual, substantive assumptions and what fails |
| Evidence literacy | Interprets axes/table metrics, comparison groups, uncertainty and actual results |
| Visual usefulness | At least one visual where it helps, faithfully labeled as source/adapted/synthetic |
| Critical honesty | Prioritizes limitations, counterexamples, remaining uncertainty, no false causal claims |
| Transfer value | Offers feasible adaptation with data requirements, formula, diagnostics and next steps |

## Fail-fast errors
- Claims to have read unavailable pages or outside sources.
- Invents a citation, equation, number, software package, or paper result.
- Uses a synthetic plot as an unlabeled empirical plot.
- Calls a regression "causal" while ignoring an obvious violation of the only identifying assumption.
- Confuses units/percent/log points, outcome counts vs shares, or repeated cross-sections vs panel data.
- Treats an outer normalized reference as evidence it has a zero treatment effect.
- Promises replicability without checking data and code.

## Self-review prompts
- Can a student reconstruct the key coefficient from one example?
- Can a reviewer identify the assumption that makes it causal?
- Can the user name one case where the method fails?
- Is a recommendation genuinely feasible with the user's actual data?
- Are the visuals optional support, rather than a source of evidence?
