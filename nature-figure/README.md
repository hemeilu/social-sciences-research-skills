# nature-figure skill — Social Science Edition

Submission-grade scientific figures for social-science journals and high-impact
academic venues, with both Python and R plotting tracks.

The skill starts from a figure contract: core argument, evidence hierarchy, archetype,
backend choice, journal/export constraints, statistics, and source-data traceability.
Plotting templates are used only after the scientific logic is clear.

R (`ggplot2`, `patchwork`, `sf`, `ggdag`, `marginaleffects`, `fixest`) is the recommended
default for social-science work. Python (`matplotlib`, `seaborn`, `geopandas`) is fully
supported as an alternative.

---

## Example output gallery

The images below would be simulated data mockups generated with this skill's rules:
editable SVG-first export, colorblind-safe palettes, lowercase panel labels, and
multi-panel information architecture. *(Gallery images to be regenerated for social-science
archetypes.)*

| Figure | What the skill demonstrates |
|--------|-----------------------------|
| Regression summary | Multi-panel: coefficient plot (hero), heterogeneity forest, marginal effects, robustness checks |
| Event study / DID | Dynamic treatment effects with pre/post distinction, parallel trends, policy annotation |
| Survey experimental results | Likert diverging bars, treatment effect comparison, response distributions |
| Spatial analysis | Choropleth map with sequential palette, top-region bar panel, geographic inset |
| Social network & flow | Network graph with node attributes, Sankey/alluvial transition diagram |

---

## Chart-type atlas

| Type | Common use |
|------|------------|
| Coefficient plot (coefplot) | Regression results, multi-specification comparison, subgroup heterogeneity |
| Marginal effect plot | Interaction effects, nonlinear relationships, conditional predictions |
| Event study / DID plot | Policy evaluation, dynamic treatment effects, parallel trends |
| Likert / diverging stacked bar | Survey response distributions, attitude measurement |
| Choropleth map | Geographic variation, spatial distribution, regional comparisons |
| Sankey / alluvial diagram | Flows, transitions, categorical shifts |
| DAG (Directed Acyclic Graph) | Causal identification strategy, confounding visualization |
| Predicted probability plot | Logit/probit model results, dose-response relationships |
| Slope chart / bump chart | Rank changes, before-after comparisons |
| Grouped bar chart | Treatment/control comparisons, multi-group outcomes |
| Line / trend chart | Time series, longitudinal trajectories, parallel trends |
| Heatmap | Correlation matrices, cross-tabulations |
| Forest / interval plot | Meta-analysis results, subgroup effects, multi-study comparison |
| Distribution plots | Histograms, violin plots, ridgelines for outcome distributions |
| Scatter plot | Bivariate relationships, regression diagnostics |

---

## File structure

```
nature-figure/
├── SKILL.md                                    ← skill trigger & overview
├── README.md                                   ← this file
├── assets/
│   ├── gallery/                                ← result-figure preview PNGs
│   └── chart-atlas/                            ← chart-type taxonomy preview PNGs
└── references/
    ├── figure-contract.md                      ← core argument, evidence hierarchy, panel map
    ├── backend-selection.md                    ← Python vs R decision rules
    ├── r-workflow.md                           ← R scaffold, patchwork, sf, export
    ├── r-template-index.md                     ← local R template atlas
    ├── qa-contract.md                          ← submission/revision QA checklist
    ├── api.md                                  ← PALETTE constants, helper function signatures
    ├── design-theory.md                        ← typography, color theory, layout, export policy
    ├── common-patterns.md                      ← reusable social-science layout patterns
    ├── tutorials.md                            ← end-to-end walkthroughs
    ├── chart-types.md                          ← coefplot, event study, Likert, choropleth, Sankey, DAG
    └── nature-social-science-observations.md   ← social-science journal figure conventions
```

---

## Backend and contract rules

Recommend **R** for social-science figures unless the user specifies Python.
If they ask for a recommendation, use `references/backend-selection.md`.

After a backend is selected, use it exclusively for plotting, previews, exports,
and visual QA. If the selected runtime or packages are missing, stop and report the
blocker; do not render a fallback preview with the other language.

Before plotting, write or infer the core argument, figure archetype, panel map,
evidence hierarchy, target output, statistics/source-data needs, and export bundle.
The figure must serve the scientific argument first. Aesthetic polish and template
matching are secondary.

---

## Python mandatory rules

### 1. Three required rcParams — editable SVG text

```python
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']
plt.rcParams['svg.fonttype'] = 'none'
```

### 2. Primary output format is SVG

```python
fig.savefig('figure.svg', bbox_inches='tight')        # primary — editable text
fig.savefig('figure.pdf', bbox_inches='tight')         # secondary — print-ready
fig.savefig('figure.png', dpi=300, bbox_inches='tight')  # optional raster preview
```

### 3. Always close the figure

```python
plt.close(fig)
```

---

## Quick-start template

```python
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# ── MANDATORY ─────────────────────────────────────────────────────────────────
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']
plt.rcParams['svg.fonttype'] = 'none'
plt.rcParams['pdf.fonttype'] = 42

# ── Style ──────────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'font.size': 8,
    'axes.spines.right': False,
    'axes.spines.top': False,
    'axes.linewidth': 0.8,
    'legend.frameon': False,
})

# ── Figure ──────────────────────────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(5, 3.5))

# ... your plot code ...

fig.tight_layout(pad=2)
fig.savefig('output.svg', bbox_inches='tight')
fig.savefig('output.pdf', bbox_inches='tight')
fig.savefig('output.png', dpi=300, bbox_inches='tight')
plt.close(fig)
```

---

## Color palette

```python
PALETTE = {
    # Categorical groups — colorblind-safe (Tableau 10)
    'group_1':  '#4E79A7',   # steel blue
    'group_2':  '#F28E2B',   # warm orange
    'group_3':  '#E15759',   # soft red
    'group_4':  '#76B7B2',   # teal
    'group_5':  '#59A14F',   # sage green
    'group_6':  '#EDC948',   # gold

    # Treatment / control
    'treatment':  '#4E79A7',
    'control':    '#BAB0AC',

    # Significance
    'significant':     '#E15759',
    'not_significant': '#BAB0AC',

    # Neutral support
    'neutral_light': '#D9D9D9',
    'neutral_mid':   '#969696',
    'neutral_dark':  '#4D4D4D',
}
```

**Semantic mapping convention**
`treatment` = treatment group / main variable. `control` = control group / baseline.
`significant` = significant coefficients. `not_significant` = non-significant.
Apply this consistently across every panel in the figure.

**Colorblind safety is mandatory.** Test palettes with a CVD simulator before
final submission. Default to Tableau 10 or ColorBrewer qualitative palettes.

---

## Supported chart types

| Chart | File | Key pattern |
|-------|------|-------------|
| Coefficient plot | `chart-types.md` | `make_coefplot()`, horizontal CI bars, significance shading |
| Marginal effect | `chart-types.md` | `plot_slopes()` in R, `fill_between` CI band in Python |
| Event study / DID | `chart-types.md` | Pre/post color split, treatment onset line |
| Likert / diverging bar | `chart-types.md` | Center-split stacked bars, RdBu palette |
| Choropleth map | `chart-types.md` | `geom_sf()` in R, `gdf.plot()` in Python |
| Sankey / alluvial | `chart-types.md` | `ggalluvial` in R, `matplotlib.sankey` in Python |
| DAG | `chart-types.md` | `ggdag` in R, `networkx` in Python |
| Predicted probability | `chart-types.md` | `plot_predictions()` in R, CI band in Python |
| Slope / bump chart | `chart-types.md` | Paired line segments with direct labels |
| Grouped bar | `api.md` | `make_grouped_bar()`, treatment/control colors |
| Trend / line | `api.md` | `make_trend()`, `fill_between` for uncertainty |
| Heatmap | `api.md` | `make_heatmap()`, `YlGnBu`, cell annotation |
| Forest / interval | `common-patterns.md` | Subgroup heterogeneity, overall diamond |
| Multi-panel GridSpec | `chart-types.md` | `GridSpec(rows, cols)` for composite figures |

---

## Multi-panel information architecture

Each panel in a multi-panel figure must answer a **unique** question related to the
central argument. Common social-science progression:

| Level | Question | Example panel |
|-------|----------|---------------|
| Main result | "What is the treatment effect?" | Coefficient plot |
| Heterogeneity | "Does the effect vary by subgroup?" | Forest-style subgroup plot |
| Mechanism | "Through what channel does it operate?" | Mediation or marginal effect |
| Robustness | "Is the result robust to alternative specs?" | Multi-model comparison |

### Anti-redundancy checklist

- [ ] No two panels show the same regression with different visual encoding
- [ ] Each panel contributes a distinct piece of evidence to the argument
- [ ] Variables/subgroups are colored consistently across panels

---

## Layout rules

### Figure sizes

| Type | `figsize` |
|------|-----------|
| Single-column (AER, QJE, AJPS) | (3.3–3.5, 2.5–4.0) |
| Two-column (NHB, PNAS, Science Advances) | (7.0–7.4, 4.0–6.0) |
| Multi-panel regression summary | (7.2, 5.5) |
| Map + supporting panels | (7.2, 4.0–5.0) |
| Single event study | (5.0, 3.5) |
| Single coefficient plot | (3.5–4.5, 3.5) |

### Panel labels

```python
ax.text(-0.06, 1.02, 'a', transform=ax.transAxes,
        fontsize=10, fontweight='bold', va='bottom', ha='left')
```

Use lowercase bold (`a`, `b`, `c`) at top-left of each subplot.

### Legend

- Always `frameon=False`.
- Prefer shared legends over per-panel legends.
- Use direct labels when feasible.

---

## Font size hierarchy

| Context | `font.size` |
|---------|-------------|
| Journal-final dense multi-panel | 7–8 |
| Standard two-column | 8–9 |
| Single-column | 9–10 |
| Slide presentations | 14–18 |
| Axis labels | 8–10 |
| Panel letter labels | 10–12 |
| Legend | 6–8 |
| Specification notes | 5–6 |

---

## Statistical annotation rules

- Default to **95% confidence intervals** (not p-value stars).
- Always report **N** (observations), **SE type** (robust, clustered), and **fixed effects**.
- Include specification notes below the figure.
- For event studies, note the reference period and pre-trend test results.

---

## Reproduction checklist

- [ ] Core argument and panel map are clear before styling
- [ ] Backend is explicitly Python or R (R recommended)
- [ ] **Lines 1–3**: `font.family`, `font.sans-serif`, `svg.fonttype = 'none'`
- [ ] Primary output is **SVG** and **PDF** (`bbox_inches='tight'`)
- [ ] Right and top spines off; `legend.frameon = False`
- [ ] Font size 7–9 for journal figures
- [ ] Colors from colorblind-safe palette (Tableau 10 or ColorBrewer)
- [ ] White background for all panels
- [ ] Statistical annotations: 95% CI, N, clustering, FE noted
- [ ] Y-limits tightened to data range
- [ ] Panel labels (`a`, `b`, `c`) are bold lowercase
- [ ] Multi-panel: each panel answers a **different** question
- [ ] Specification notes included below figure
- [ ] `tight_layout(pad=2)` before save
- [ ] `plt.close(fig)` after save
