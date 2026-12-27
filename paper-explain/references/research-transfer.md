# Research transfer: from paper method to a new proposal or dataset

## Step 0. Read the actual new material
If the user supplies a grant, codebook, concept note, dataset, research question, or previous methodology, inspect it directly. Do not assume variables, samples, units, waves, data access or geography that are not documented.

## Step 1. Construct a feasibility table
Columns: source dataset, unit, geographic precision, frequency/time window, sample size, outcome/proxy, treatment/exposure, covariates, missingness, limitations. Label unresolved items as requiring validation.

## Step 2. State a hierarchy of estimands
- Preferred substantive causal estimand and counterfactual.
- What the actual data identify under weaker assumptions (e.g., within-city spatial gradient relative to an outer reference rather than absolute treatment effect).
- A descriptive fallback if identification is not credible.
- Clarify partial equilibrium, welfare, displacement and external validity.

## Step 3. Propose a baseline and an ambitious specification
For each give equation, variable table, source of identifying variation, sample support, inferential procedure, and failure modes. Do not confuse multiple robustness checks with proof of identification. More complex need not be better.

## Step 4. Diagnose assumptions
Create a threat → evidence → remedy → residual uncertainty matrix. Common checks: pre-treatment gradients, balance, placebo timing, anticipation, seasonality, exposure overlap, misaligned geographies, coverage, spillovers, and sensitivity to reference area. Separate "can be tested" from "can only be argued."

## Step 5. Make the design executable
Checklist: geocode/project correctly; harmonize space/time; predefine outcomes; compute exposure; build data panel; validate counts; inspect support; estimate benchmark; estimate preferred model; produce coefficient plots and uncertainty; robustness/interpretation; disclosure of limitations.

## Step 6. Write grant-ready prose with calibration
Use "estimate relative differences" if untreated external reference not defensible; "associated with" for descriptive results; reserve "causal effect" for designs whose assumptions can plausibly identify it. Don't assign welfare meaning to proxies of phone presence unless validated for that use.

## Example: multi-station spatial DiD adaptation
User has hexagons around many transit stations with limited pre/post waves:

`Y_it = alpha_i + lambda_t + sum_{j=1}^{J-1} beta_j [1(distance_i in band_j)*Post_t] + e_it`

If feasible, consider station-neighborhood-by-wave effects to absorb differing local shocks. Explain their support requirements: the same neighborhood must contain observations in the relevant distance bands. In a dense transit network, the reference band may be exposed, and coefficients are then **differences relative to reference exposure**, not effects compared with no transit. Choosing outer radius via pre-period gradients helps scrutinize common untreated trends but cannot prove that the radius has zero treatment effect. Few stations, proximity and spatial dependence complicate standard inference.

## Final decision memo
Recommend one design, not a menu of equally weighted models. State: what can be claimed now, what cannot, what must be checked first, lowest-cost next analytical step, and future extensions needing new data.
