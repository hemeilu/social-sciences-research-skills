# Social Science Journal Figure Observations

This note captures page-level figure patterns observed from social-science papers
in *Nature Human Behaviour*, *PNAS*, *Science Advances*, *American Economic Review*,
and related high-impact venues.

## Archetype 1: Regression Summary

The most common figure type in empirical social science. Presents coefficient estimates
with confidence intervals, often across multiple model specifications.

Actionable rules:

- The coefficient plot (coefplot) is the hero panel. Give it the most space.
- Use horizontal layout: variables on y-axis, estimates on x-axis.
- Sort variables by effect size or by logical grouping (demographics, treatment, controls).
- Reference line at 0 (or at 1 for odds ratios / hazard ratios).
- Gray out non-significant coefficients rather than removing them.
- When comparing specifications, use different markers or colors per model.
- Keep axis limits consistent across panels showing the same outcome.

Typical multi-panel structure:

| Panel | Purpose |
|-------|---------|
| a | Main coefficients from preferred specification |
| b | Heterogeneity by subgroup (gender, income, region) |
| c | Marginal effect of key variable or interaction |
| d | Robustness (alternative specs, sample restrictions, placebo) |

## Archetype 2: Event Study / Policy Evaluation

Central to causal inference in economics and political science.

Actionable rules:

- X-axis: periods relative to treatment (integer scale).
- Period -1 is the reference period (normalized to 0).
- Pre-treatment estimates in grey — visually communicates parallel trends assumption.
- Post-treatment estimates in a saturated color (e.g., steel blue).
- Vertical line at treatment onset (dashed red or similar).
- Horizontal line at 0 (null effect).
- Always show confidence intervals, not just point estimates.
- Annotate key events (policy dates, interventions) with small text.
- Include a note about clustering level and fixed effects below the figure.

## Archetype 3: Spatial / Map Composite

Used when geographic variation is central to the story.

Actionable rules:

- Use sequential palettes (`YlGnBu`, `viridis`, `Blues`) for unidirectional variables.
- Use diverging palettes (`RdBu_r`, `BrBG`) when the midpoint matters.
- Grey fill for missing data — always distinguish "missing" from "zero".
- Remove all axis decorations from the map panel.
- Pair the map with 1–2 supporting quantitative panels (e.g., top/bottom regions bar,
  histogram of the mapped variable, scatter of map variable vs outcome).
- Consider insets for small but important geographic units.
- Include a color bar with clear unit labels.

## Archetype 4: Survey / Experimental Results

Standard in psychology, political science, and sociology.

Actionable rules:

- Likert data: use diverging stacked bars with a ColorBrewer RdBu palette.
- Treatment effects: simple bar or dot plot with CI, comparing treatment vs control.
- Response distributions: consider violin plots or histograms faceted by condition.
- Order survey items by strength of effect or by thematic grouping.
- Always report sample sizes and (for experiments) randomization checks.
- Use a clean, restrained design — social-science journals favor simplicity over density.

## Archetype 5: Temporal Narrative

Historical trends, structural breaks, and longitudinal patterns.

Actionable rules:

- Line plots with markers at data points (many social-science datasets have annual observations).
- Use `fill_between` sparingly for confidence bands.
- Annotate major events, policy changes, or structural breaks on the timeline.
- When showing before/after, use color to distinguish treatment from control groups.
- Keep the number of lines manageable (3–5 max). Use small multiples for more groups.
- Consider slope charts or bump charts for rank changes.

## Cross-Cutting Rules from Social-Science Journals

- **Simplicity over density.** Social-science figures are cleaner and less dense than
  biomedical figures. A two-panel figure is often sufficient.
- **Colorblind safety is non-negotiable.** Reviewers will flag inaccessible palettes.
- **95% CI over stars.** Modern social-science style strongly prefers visual confidence
  intervals over significance stars on figures. Tables may still use stars.
- **White backgrounds always.** No dark backgrounds, no imaging plates.
- **Compact figure sizes.** Single-column: ~3.5 inches wide. Two-column: ~7 inches wide.
  Figures should not feel sprawling.
- **Specification transparency.** Notes below the figure should state: N, SE type,
  clustering level, fixed effects, controls included.
- **Panel labels are small bold lowercase letters** (a, b, c), consistent with Nature style.
- **Legends are minimal.** Direct labels or shared legends are preferred.
- **Data source attribution.** When using survey data, always note the survey name and wave.

## Palette Guidance by Figure Type

- **Regression / coefficient plots**: steel blue for significant, warm grey for non-significant.
- **Treatment/control**: one saturated color (treatment) + grey (control).
- **Subgroup comparisons**: Tableau 10 first 4–6 colors.
- **Maps**: sequential (`YlGnBu`, `Blues`) or diverging (`RdBu_r`, `BrBG`).
- **Likert surveys**: diverging RdBu from ColorBrewer.
- **Time series**: Tableau 10, limiting to 3–5 distinct series.

## What NOT to Do in Social-Science Figures

- Do not use 3D effects, shadows, or decorative elements.
- Do not use rainbow colormaps.
- Do not rely on red/green distinction for critical information.
- Do not report only p-values without effect sizes and confidence intervals.
- Do not use pie charts (social-science reviewers will reject them).
- Do not crowd too many panels — 2–4 panels per figure is typical.
- Do not use dark backgrounds or image-plate layouts.
