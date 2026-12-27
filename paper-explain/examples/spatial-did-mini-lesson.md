# Example mini-lesson: spatial DiD around a hypothetical public investment

**This entire example is synthetic. It demonstrates the paper-explain teaching style; it is not a reproduction or quotation of Butts (2023).**

## 1. The puzzle
A city improves a vacant public space. Nearby houses may appreciate, but the benefit plausibly fades with distance. Comparing average prices today across near and far houses confounds intervention effects with pre-existing neighborhood differences.

## 2. The model
Let `Y_it` denote the value of house `i` at time `t`, `d_i` distance to the improvement, `tau(d_i)` the average intervention effect, `lambda(d_i)` the change that would have occurred without the intervention, and `mu_i` an unchanging property-specific component.

`Y_it = mu_i + 1(t=post)[tau(d_i)+lambda(d_i)] + e_it`

Taking first differences removes `mu_i`:

`Delta Y_i = tau(d_i) + lambda(d_i) + Delta e_i`.

Identification does **not** follow from first differencing alone. We need credible assumptions about the counterfactual `lambda(d)`.

## 3. An illustrative estimator
Suppose the mean observed price changes in three distance bands are:

| Distance | Mean price change | Reference trend | Relative effect |
|---|---:|---:|---:|
| 0–300 m | +12 units | +4 | +8 |
| 300–700 m | +7 units | +4 | +3 |
| 700–1200 m | +4 units | +4 | 0 (defined reference) |

Under a common untreated trend and **if** the outer band is unaffected, the first band's causal effect is `12−4=8 units`. If the outer band is *also* affected by +2, these differences instead measure the **near-vs-outer spatial gradient**, not an absolute effect against no intervention.

## 4. Visual
Use `assets/rings-illustrative.svg` to show inner/outer geography. Use `assets/response-illustrative.svg` to show a hypothetical distance response; show a zero line and an explicit synthetic-data caption. Do **not** call the images the paper's original figures.

## 5. Counterexample
If the treated band changes by +12 and the outer band by +6 (including +2 exposure in the outer band), a naïve researcher might report `12−6=6`. The appropriate interpretation is a relative difference of 6. A causal effect on the inner band requires an additional benchmark or a credible zero-effect assumption.

## 6. Transfer checklist
To use this approach in a real project, validate accurate coordinates; enough observations per band; pre-treatment comparability; treatment timing; reference spillover assumptions; seasonal shifts; spatial dependence in the uncertainty estimator; and consistency between the outcome's units and policy claim.

## 7. Comprehension check
Question: "If the outer band is normalized to an estimated zero, does that prove it is unaffected?" Answer: **No**. It is the reference against which differences are defined; unaffectedness remains an assumption.
