# Visual communication protocol for quantitative paper explanation

## Purpose
Use visualizations as an instrument of **conceptual identification**, not decoration. For a spatial design, for example, combine treatment rings, distance-response curves, fixed-band vs nonparametric approximations, and carefully labeled numeric examples.

## Selection matrix
- **Where is treatment?** Ring/buffer map, network diagram, exposure overlap sketch.
- **When did treatment occur?** Timeline with measured pre-, anticipatory-, and post-periods.
- **How does a mechanism work?** Simple causal flowchart; mark assumptions instead of drawing unsupported causal arrows.
- **How does effect vary with continuous exposure?** Dose-response plot; include zero line and confidence interval when empirical.
- **What does an estimator do?** Side-by-side predicted mean changes, differences, and normalization.
- **What does tuning trade off?** Smooth signal vs histogram bins, bias-variance sketches.
- **How do groups differ?** Small table, slope graph, or separate series; preserve distinct measures and denominators.
- **How is uncertainty quantified?** CI/error-bar plot; do not present a naked point estimate as certain.
- **Where does bias arise?** Two-panel control contamination vs dilution illustration; note when bias direction is ambiguous.

## Mandatory provenance labels
- `Source figure, Figure N, page P`: faithful presentation of the actual article's figure/caption.
- `Adapted schematic of Figure N`: same logic, with explicit changes and no invented empirical values.
- `Synthetic illustration (not an estimate from the paper)`: fabricated data for instruction.

## Rendering rules
1. Reuse source images only when accessible and permission/host rules permit; inspect them yourself first.
2. Prefer native diagrams/charts supported by the host; avoid making unsupported components. If host supports SVG, use simple original vectors and readable labels. If not, use tables, Mermaid diagrams or explanatory prose.
3. Always title and caption the diagram, including what axes/units mean, and distinguishing observed data vs scenario.
4. Do not overplot; avoid arbitrary colorful styling and magic numbers.
5. For spatial rings, draw **nested** circles with center, inner treated ring, outer comparison ring, and indicate excluded areas; ensure the graphic agrees with the defined distances.
6. For treatment response, draw x=distance with an effect axis and clearly label the hypothetical zero cutoff. A flat line at zero is a model assumption unless supported by evidence.
7. For curves changing sign, show a horizontal zero line and both positive/negative regions.
8. If a figure has standard errors/CI, interpret whether bands cross zero; do not say that insignificant estimates prove no effect.
9. Check mobile readability: short labels, good contrast, not-too-small type. Use multiple diagrams rather than squeezing everything together.

## Portable bundled visuals
- `assets/rings-illustrative.svg` — two nested rings, center, sample units, treatment and control with a provenance caption.
- `assets/response-illustrative.svg` — original synthetic declining effect with zero baseline and a transparent provenance note.
- `scripts/generate_visuals.py` — regenerate these original SVGs or place them in an analysis directory; no third-party dependencies.

## Common visual mistakes
- Mapping a geographic radius based on coordinates in degrees without projection.
- Using a source image query as an allegedly exact scientific figure.
- Presenting generated plots with fictitious data labels and implying they are paper results.
- Hiding counterfactual baseline assumptions in the final bin; if the last bin is normalized to zero, say so explicitly.
- Showing a zero line without defining what a positive or negative effect means.
