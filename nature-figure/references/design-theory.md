# Social Science Figure Design Theory

Design principles for publication-quality social-science figures, derived from
conventions in *Nature Human Behaviour*, *PNAS*, *Science Advances*, *AER*, *QJE*,
and other top social-science venues.

---

## 1) Typography

### Font stack (priority order)
- **Standard**: `font.family = 'sans-serif'`, `font.sans-serif = ['Arial']`
- **Fallback stack**: `['Arial', 'Helvetica', 'DejaVu Sans', 'sans-serif']`
- SVG/PDF editable text: always set `svg.fonttype = 'none'`, `pdf.fonttype = 42`
- LaTeX math labels: `text.usetex = True` only when LaTeX is installed

### Font size hierarchy
| Context | font.size | axes.linewidth |
|---------|-----------|---------------|
| Journal-final dense multi-panel figure at publication width | 6–8 | 0.6–0.8 |
| Standard two-column figure | 7–9 | 0.8–1.0 |
| Single-column figure | 8–10 | 1.0 |
| Slide-sized panels (presentations) | 14–18 | 1.5–2.0 |
| Axis labels (override per-label) | 8–10 | — |
| Legend text | 6–8 | — |
| Tick labels | 6–8 | — |
| Panel letter labels | 10–12 | — |

Social-science journals typically use smaller text than ML/bioinformatics venues.
Start with 7pt base size for two-column Nature Human Behaviour figures.

---

## 2) Axes & Spines

```python
plt.rcParams['axes.spines.right'] = False   # always off
plt.rcParams['axes.spines.top'] = False     # always off
plt.rcParams['legend.frameon'] = False      # frameless legends everywhere
```

- Keep only left + bottom spines — minimalist, standard across social-science journals.
- No grid lines by default; use sparse y-ticks to guide the eye.
- For coefficient plots and forest plots, consider removing the left spine and using
  only horizontal reference lines.

---

## 3) Color Palette

Social-science figures prioritize **colorblind accessibility** over visual drama.
The primary palette is based on Tableau 10 (colorblind-safe by design).

```python
PALETTE = {
    # Categorical groups — colorblind-safe
    "group_1":  "#4E79A7",   # steel blue
    "group_2":  "#F28E2B",   # warm orange
    "group_3":  "#E15759",   # soft red
    "group_4":  "#76B7B2",   # teal
    "group_5":  "#59A14F",   # sage green
    "group_6":  "#EDC948",   # gold

    # Treatment / control
    "treatment":  "#4E79A7",
    "control":    "#BAB0AC",

    # Significance
    "significant":     "#E15759",
    "not_significant": "#BAB0AC",

    # Directional (use sparingly)
    "positive":  "#59A14F",
    "negative":  "#E15759",

    # Neutral support
    "neutral_light": "#D9D9D9",
    "neutral_mid":   "#969696",
    "neutral_dark":  "#4D4D4D",
}
```

### Color rules for social science

1. **Colorblind safety is mandatory.** Test with a CVD simulator before submission.
   Avoid relying on red/green distinction alone.
2. **Treatment vs control**: use one saturated color (treatment) and one grey (control).
   This is the most common binary encoding.
3. **Significance shading**: significant coefficients in color, non-significant in grey.
   This replaces p-value stars with a visual encoding.
4. **Sequential maps**: use `YlGnBu`, `viridis`, or `Blues` for choropleth intensity.
   Avoid rainbow colormaps.
5. **Diverging maps**: use `RdBu_r` or `BrBG` when the midpoint is meaningful (e.g., zero effect).
6. **Consistency across panels**: the same group/variable keeps the same color in every panel.
7. **Maximum categories**: if you have more than 6–7 categories, consider grouping or
   using shape/pattern encoding in addition to color.

### Likert palette (5-point diverging)

```python
LIKERT_5 = ["#CA0020", "#F4A582", "#F7F7F7", "#92C5DE", "#0571B0"]
LIKERT_7 = ["#B2182B", "#D6604D", "#F4A582", "#F7F7F7", "#92C5DE", "#4393C3", "#2166AC"]
```

Use ColorBrewer `RdBu` diverging palette for Likert scales. The neutral center should
be near-white to clearly separate agreement from disagreement.

---

## 4) Layout and Composition

### Figure sizes

| Figure type | Typical figsize (inches) |
|-------------|-------------------------|
| Single-column (most social-science journals) | (3.3–3.5, 2.5–4.0) |
| Two-column / full-width (Nature, PNAS) | (7.0–7.4, 4.0–6.0) |
| Multi-panel regression summary | (7.2, 5.5) |
| Map + supporting panels | (7.2, 5.0) |
| Event study single panel | (5.0, 3.5) |
| Coefficient plot single panel | (3.5, 4.0) |

**Rule**: social-science figures tend to be compact and clean, not sprawling dashboards.
A two-column figure should not exceed ~7.5 inches wide.

### Panel labels and gutters

- Use small bold lowercase panel letters near the top-left edge (a, b, c).
- Keep gutters consistent; 0.3–0.5 inches between panels.
- Leave extra bottom clearance for dense captions.
- No decorative panel boxes.

### Legend economy

- Prefer direct labels when categories are few and spatially stable.
- Use one shared legend for multi-panel figures rather than repeating.
- Legends should be inside the plot area when space permits, or immediately adjacent.
- Always `frameon=False`.

---

## 5) Statistical Annotation Rules (Social Science Specific)

### Default: 95% confidence intervals

Social-science journals increasingly discourage p-value star notation. Default to:

```python
# Coefficient plot with 95% CI
ax.plot([ci_low, ci_high], [y, y], color=color, lw=1.5)
ax.plot(estimate, y, 'o', color=color, ms=5)
```

### What to annotate

| Element | When to include | How |
|---------|----------------|-----|
| 95% CI | Always on coefficient/effect plots | Error bars or bands |
| N (observations) | Always | In caption, subtitle, or annotation |
| Clustering level | When clustered SEs used | Note below figure: "SEs clustered at X" |
| Fixed effects | When used | Note: "Includes X and Y FE" |
| R² or pseudo-R² | Optional | In caption |
| Significance threshold | If stars used (discouraged) | Note: "* p<0.1, ** p<0.05, *** p<0.01" |
| Pre-treatment parallel trends | Event study | Visual + test statistic |

### What NOT to do

- Do not use `***` stars as the primary significance indicator in figures.
  (Tables may still use them by convention.)
- Do not report only point estimates without uncertainty.
- Do not use "significant" and "not significant" as the only dimension of distinction
  when effect sizes vary meaningfully.

---

## 6) Chart-Specific Design Rules

### Coefficient plots
- Horizontal layout (variables on y-axis, estimates on x-axis) is standard.
- Reference line at 0 (or 1 for odds ratios/hazard ratios).
- Sort variables by effect size or by logical grouping, not alphabetically.
- Gray out non-significant coefficients.
- Use `geom_pointrange()` in R or custom errorbar in Python.

### Event study / DID plots
- X-axis: periods relative to treatment (with period -1 normalized to 0).
- Pre-treatment estimates should be visually distinct (grey) to show parallel trends.
- Vertical line at treatment onset.
- Horizontal line at 0 (null effect).
- Include confidence bands, not just point estimates.

### Choropleth maps
- Use sequential palettes for unidirectional data, diverging for bidirectional.
- Include a color bar or legend with clear units.
- Grey for missing data.
- Minimal or no axis decorations.
- Consider insets for small but important regions.

### Likert charts
- Diverge from center (neutral response).
- Negative responses extend left, positive extend right.
- Use a consistent diverging palette (RdBu from ColorBrewer).
- Order items by strength of agreement or by thematic grouping.

---

## 7) Export Policy

### SVG is the required primary format

```python
fig.tight_layout(pad=2)
fig.savefig('./figures/name.svg', bbox_inches='tight')   # primary
fig.savefig('./figures/name.pdf', bbox_inches='tight')   # secondary
fig.savefig('./figures/name.png', dpi=300, bbox_inches='tight')  # preview
plt.close(fig)
```

### R export

```r
ggsave("figures/name.pdf", plot, width = 183, height = 120, units = "mm")
ggsave("figures/name.svg", plot, width = 183, height = 120, units = "mm")
ggsave("figures/name.png", plot, width = 183, height = 120, units = "mm", dpi = 300)
```

**DPI guide (raster only)**: `dpi=300` standard for all figure types.

---

## 8) Multi-Panel Information Architecture

### Rule: Every panel must answer a unique question

In a multi-panel social-science figure, each panel should contribute a distinct piece
of evidence. Common structures:

| Position | Role | Example |
|----------|------|---------|
| Panel a | Main result | Coefficient plot from preferred specification |
| Panel b | Heterogeneity | Subgroup effects (by gender, region, income) |
| Panel c | Mechanism | Mediator analysis or marginal effects |
| Panel d | Robustness | Alternative specifications, placebo tests |

### Anti-redundancy checklist

- [ ] Each panel shows a different dependent variable, specification, or subgroup
- [ ] No two panels display the same regression in different visual forms
- [ ] The reader gains new information from each panel

---

## 9) Reproduction Checklist

- [ ] **MANDATORY first lines**: `font.family='sans-serif'`, `svg.fonttype='none'`
- [ ] **Save as SVG/PDF** (primary). PNG dpi=300 as optional raster preview.
- [ ] Top and right spines off; frameless legend
- [ ] Figure archetype chosen intentionally: regression summary, spatial, survey, temporal, network
- [ ] Font size 7–9 for journal figures
- [ ] Colors from colorblind-safe palette (Tableau 10 or ColorBrewer)
- [ ] White background for all panels
- [ ] Statistical annotations use 95% CI, not p-value stars
- [ ] N, clustering level, and fixed-effects specification noted
- [ ] Y-limits tightened to data range
- [ ] Legend shared or direct-labeled where possible
- [ ] `tight_layout(pad=2)` before save
- [ ] `plt.close(fig)` after save
