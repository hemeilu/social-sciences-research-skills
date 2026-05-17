---
name: nature-figure
description: >-
  Submission-grade social-science figure workflow for Python or R. Use whenever the user asks to create, revise, audit, or polish manuscript figures, multi-panel scientific plots, or journal-ready SVG/PDF/EPS outputs, especially for Nature Human Behaviour, PNAS, Science Advances, AER, QJE, APSR, or other high-impact social-science venues. Before plotting, define the figure's argument, evidence logic, export needs, and review risks. If the user has not chosen Python or R, recommend R (ggplot2 ecosystem) but confirm before proceeding. Supports matplotlib/seaborn and ggplot2/patchwork/sf/ggdag/marginaleffects. Not for dashboards, Illustrator/Figma-first infographics, or bioinformatics-specific visualizations.
---

# Nature Figure Making Skill — Social Science Edition

A guide for producing publication-quality social-science figures as a visual argument, not
as isolated pretty plots. Every figure starts from a claim, an evidence hierarchy, and a
review-risk check before code or aesthetics.

The skill supports both Python (`matplotlib`, `seaborn`, `geopandas`) and R (`ggplot2`,
`patchwork`, `sf`, `ggdag`, `marginaleffects`, `fixest`, `modelsummary`). R is the
recommended default for social-science work due to broader ecosystem support for
regression visualization, spatial analysis, and causal inference plots.

Color policy: prefer **colorblind-safe categorical palettes** (Tableau 10, ColorBrewer)
across all panels. Reserve red/green only for genuinely signed semantics (gains vs losses,
treatment vs control significance).

## First move: figure contract before plotting

Before generating or editing code, establish the contract below.

**Backend selection.** If the user has not explicitly chosen Python or R in the current
request, recommend R with a brief rationale (stronger ggplot2 + social-science package
ecosystem). If the user prefers Python, proceed with Python. Ask one concise question:
**"R is recommended for social-science figures — shall I use R, or do you prefer Python?"**
Then stop and wait for the user's answer. Do not generate mock data, write scripts, create
figures, or choose a backend by default.

**The selected backend is exclusive for all figure generation.** Once Python or R is
selected, every plotting script, preview image, SVG/PDF/EPS export, QA render,
and visual workaround must be produced by that same backend. Do not cross-render.

**Missing runtime/package rule.** After the backend is selected, check the selected
runtime early. If the selected runtime or required packages are unavailable, stop before
rendering and report the exact blocker. Do not fall back to the other language.

1. Core argument: write the one-sentence claim the figure must support.
2. Evidence chain: map each planned panel to the claim, and drop panels that do not carry
   a unique piece of evidence.
3. Archetype: classify the figure as `regression summary`, `spatial/map composite`,
   `survey/experimental panel`, `temporal narrative`, or `network/flow`.
4. Backend: use the selected Python or R track exclusively.
5. Journal/export contract: set final dimensions, editable text, source data, statistics,
   and export formats before styling.

The highest-priority rule is: **the chart serves the scientific argument**. Aesthetic polish,
template matching, and complex layout are subordinate to making the core claim clear,
defensible, and reviewable.

## Social-science figure archetypes

| Archetype | When to use | Typical panels |
|-----------|-------------|----------------|
| `regression summary` | Presenting regression results across models or specifications | Coefficient plot, marginal effect plot, subgroup heterogeneity, robustness checks |
| `spatial/map composite` | Geographic or spatial variation is central to the argument | Choropleth map, regional comparison bars, spatial autocorrelation |
| `survey/experimental panel` | Survey data or experimental results | Likert/diverging stacked bar, treatment effect, group comparisons, response distributions |
| `temporal narrative` | Change over time, policy evaluation, historical trends | Event study / DID plot, time series with intervention markers, parallel trends |
| `network/flow` | Relationships, flows, or transitions between categories | Social network graph, Sankey/alluvial diagram, transition matrix |

## User-facing privacy rule

Do not disclose private local paths, private filenames, chat-attachment names, internal
reference filenames, template identifiers, or the provenance of private working materials
in user-facing replies, generated code comments, figure legends, reports, or manuscript
text.

## Python quick-start

```python
import matplotlib as mpl
import matplotlib.pyplot as plt

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans", "sans-serif"],
    "svg.fonttype": "none",     # editable text in SVG
    "pdf.fonttype": 42,         # editable TrueType text in PDF
    "font.size": 7,             # use 15-24 only for large slide-sized panels
    "axes.spines.right": False,
    "axes.spines.top": False,
    "axes.linewidth": 0.8,
    "legend.frameon": False,
})

def save_pub_py(fig, filename, dpi=600):
    fig.savefig(f"{filename}.svg", bbox_inches="tight")
    fig.savefig(f"{filename}.pdf", bbox_inches="tight")
    fig.savefig(f"{filename}.png", dpi=dpi, bbox_inches="tight")
```

Use `text.usetex = True` only when LaTeX is installed and math-rich labels are required.

## R quick-start

```r
library(ggplot2)
library(patchwork)

theme_set(
  theme_classic(base_size = 6.5, base_family = "Arial") +
    theme(
      axis.line = element_line(linewidth = 0.35, colour = "black"),
      axis.ticks = element_line(linewidth = 0.35, colour = "black"),
      legend.title = element_text(size = 6.2),
      legend.text = element_text(size = 5.8),
      strip.text = element_text(size = 6.2, face = "bold"),
      plot.title = element_text(size = 7, face = "bold"),
      panel.grid = element_blank()
    )
)

save_pub_r <- function(plot, filename, width_mm = 183, height_mm = 120, dpi = 600) {
  w <- width_mm / 25.4
  h <- height_mm / 25.4
  svglite::svglite(paste0(filename, ".svg"), width = w, height = h)
  print(plot)
  dev.off()
  grDevices::cairo_pdf(paste0(filename, ".pdf"), width = w, height = h, family = "Arial")
  print(plot)
  dev.off()
  ragg::agg_tiff(paste0(filename, ".tiff"), width = w, height = h, units = "in", res = dpi)
  print(plot)
  dev.off()
}
```

### Key R packages for social science

| Package | Purpose |
|---------|---------|
| `ggplot2` + `patchwork` | Core plotting and multi-panel composition |
| `fixest` / `lfe` | Fixed-effects regression with `coefplot()` |
| `modelsummary` / `broom` | Tidy regression output for plotting |
| `marginaleffects` | Marginal effects, predictions, contrasts |
| `sf` + `tmap` / `ggplot2::geom_sf` | Spatial data and choropleth maps |
| `ggdag` | DAG (Directed Acyclic Graph) for causal inference |
| `ggalluvial` | Sankey / alluvial flow diagrams |
| `ggridges` | Ridge plots for distribution comparison |
| `ggrepel` | Non-overlapping text labels |
| `scales` | Axis formatting (percent, comma, dollar) |
| `svglite` / `ragg` | High-quality SVG and raster export |

## Default operating stance

- Start by classifying the requested figure into one of five archetypes:
  `regression summary`, `spatial/map composite`, `survey/experimental panel`,
  `temporal narrative`, or `network/flow`.
- Prefer one **hero panel** plus subordinate evidence panels over filling the canvas with equal-sized subplots.
- If the user asks for a single chart, still identify its role in the manuscript argument:
  identification, mechanism, heterogeneity, robustness, or policy implication.
- Keep the background white for all plots. No dark backgrounds in social-science figures.
- Prefer direct labels over legends when categories are spatially fixed.
- Use colorblind-safe palettes. Default to Tableau 10 or ColorBrewer qualitative sets.
- Statistical annotations should use **95% CI** by default, not p-value stars.
  Report N, clustering level, and fixed-effects specification when relevant.
- When the user asks for broad `Nature` style, read `references/nature-social-science-observations.md` before choosing layout.

## When to load this skill

- Python or R figures for **papers, slides, or reports** targeting Nature Human Behaviour,
  PNAS, Science Advances, AER, QJE, Econometrica, APSR, AJPS, Psychological Science,
  American Sociological Review, or similar venues.
- Requests involving **coefficient plots, event study plots, marginal effects, choropleth
  maps, Likert charts, Sankey diagrams, DAGs**, or **PDF/SVG/high-DPI** output.
- Any mention of "Nature style", "publication figure", "paper figure", "SCI figure",
  "R plotting template", or "high-quality scientific plot" in a social-science context.
- Requests to improve a figure's logic, aesthetics, panel layout, figure legend, export
  quality, or journal-readiness for social-science work.

## When NOT to load

- Bioinformatics-specific plots (volcano, UMAP, survival curves, gene heatmaps).
- Plotly, Altair, Bokeh, or other interactive/web-first plotting.
- EDA-only plots without a publication target.
- Primary workflow is 3D, GIS-only (beyond simple choropleths), or non-scientific illustration tooling.
- Illustrator / Figma–first layout.

## Related files

| File | Open when |
|------|-----------|
| [references/figure-contract.md](references/figure-contract.md) | Need to convert a user request into core argument, evidence hierarchy, panel map, and review-risk checks |
| [references/backend-selection.md](references/backend-selection.md) | User has not chosen Python/R, asks for a recommendation, or a mixed workflow is possible |
| [references/r-workflow.md](references/r-workflow.md) | User chooses R or provides R scripts/templates/data |
| [references/r-template-index.md](references/r-template-index.md) | Need to adapt a user-provided or private R template collection |
| [references/qa-contract.md](references/qa-contract.md) | Before final delivery, revision package, or journal-specific audit |
| [references/design-theory.md](references/design-theory.md) | Typography, color theory, layout rationale, export policy |
| [references/api.md](references/api.md) | Python PALETTE, helper function signatures, validation rules |
| [references/common-patterns.md](references/common-patterns.md) | Social-science layout patterns: coefficient plots, event studies, map composites |
| [references/nature-social-science-observations.md](references/nature-social-science-observations.md) | Real social-science journal figure archetypes and style conventions |
| [references/tutorials.md](references/tutorials.md) | End-to-end walkthroughs: coefficient plots, event studies, choropleths, Likert charts |
| [references/chart-types.md](references/chart-types.md) | Coefficient plot, DID/event study, Likert, choropleth, Sankey, DAG patterns |
