# Technical method reconstruction for quantitative economics

## Rebuild a model before interpreting it
Specify indexes (i,t,g,s), unit of observation, treatment assignment/exposure, timing, outcome units, raw vs transformed variables, and the estimand in potential-outcomes or model notation. Do not assume a regression coefficient is the same as the desired policy estimand.

## Equation walkthrough procedure
1. Reproduce the author's equation with the same number, no silent repairs.
2. Define **all** symbols below the equation, including zero/one indicator conditions, expectations and conditional distributions.
3. State if it is a **definition**, **behavioral model**, **identifying assumption**, **estimating equation**, or **asymptotic result**.
4. Derive each term or transformed outcome (e.g., first differences remove time-invariant FE).
5. Give a toy, unit-consistent example and confirm signs and magnitudes.
6. Explain which parameter is identified, under which assumption, and what is not separately identifiable.
7. Explain where sampling noise and uncertainty enter.

## Identification audit
- Assignment: randomized, quasi-experimental, observational selection, spatial targeting, staggered adoption?
- Comparability: untreated potential outcome trends/levels, instrument exclusion, RD continuity, parallel trends, common shocks, no anticipation?
- Interference: controls exposed indirectly, treatment on a network, overlapping catchments, spillovers, partial interference?
- Measurement: does a proxy measure visits, residents, workers, outcomes, or something else? Is aggregation consistent?
- Overlap/support: are all required treatment/control cells actually observed at relevant locations and periods?
- Functional form: parametric vs nonparametric and consequences of bandwidth/bin/regularization.
- Estimand: ATT, dose–response, heterogeneity, local relative gradient, average association, forecast accuracy.
- Inference: clustering level, heteroskedasticity, spatial/serial dependence, few clusters, MHT, confidence intervals, uncertainty induced by selected nuisance parameters.

## Econometric families
**DiD:** time, treated/comparator, parallel trends, timing, anticipation, spillovers, composition, heterogeneity; show four-cell arithmetic first. For staggered adoption, discuss heterogeneous treatment effects and the estimator's weighting; do not assume two-way FE is universally valid.

**IV:** endogenous treatment, instrument relevance, exclusion, monotonicity/heterogeneity, first-stage diagnostics, interpretation of LATE.

**RDD:** running variable, cutoff, discontinuity, local estimand, bandwidth, sorting/manipulation, covariate continuity, robust bias-corrected inference.

**Synthetic control:** donor pool, pre-treatment fit, weights, aggregate treatment timing, inference and placebo interpretation.

**Panel FE:** within-unit transformation and identification; remember that adding fixed effects does not solve time-varying unobserved confounding.

**Spatial methods:** distance computation and CRS; units of distance; spatial weights, network proximity, exposure overlap, clustering/spatial HAC, reference contamination.

**Nonparametric:** define function and support, smoothing/partition tuning, bias/variance, boundary effects, confidence bands, uniform vs pointwise inference. A binscatter does not automatically identify a causal effect.

**Structural models:** equilibrium conditions, identification via moments or likelihood, calibrated vs estimated parameters, counterfactual policy assumptions, validation.

## Results: precise numerical literacy
For every key coefficient, include:
- value and outcome unit, base category/comparator, period, population, and statistical uncertainty;
- log-point vs exact percentage interpretation when relevant: `100*(exp(beta)-1)` for a binary treatment in a log-outcome model;
- whether weights or normalization change the reported scale;
- not-statistically-significant vs zero distinction;
- if a plotted coefficient is normalized to reference 0, remind reader that it is not independent confirmation of no effect.

## A canonical synthetic difference-in-differences check
- Treatment: before 100, after 120 → +20.
- Control: before 100, after 108 → +8.
- DiD estimate: 20−8=12 outcome units (not 12% unless outcomes are rates appropriately defined).
- If control experiences an unrecognized spillover of +3, then this observed DiD understates the treated effect *under additive, equal counterfactual trends and positive spillover*.
- Outside those conditions, do not assert bias direction.

## Derivation hygiene
Separate algebraic identities from stochastic or identifying assumptions. In a proof, state the expectation operator, moment restrictions, limiting sequence (n→∞, bin count growth, etc.), and whether consistency is pointwise/uniform. Do not substitute a heuristic for a reported proof; call it intuition if it is intuition.
