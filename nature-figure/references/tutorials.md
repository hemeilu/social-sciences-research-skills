# Tutorials — Social Science Figure Making

End-to-end walkthroughs for the most common social-science publication figure types.
All examples use helpers from [api.md](api.md) and patterns from [common-patterns.md](common-patterns.md).

---

## Tutorial 1: Coefficient Plot from Regression Results

**Goal**: Display regression coefficients with 95% CIs from multiple specifications.
The most common figure in empirical social science.

```python
import os
import numpy as np
import matplotlib.pyplot as plt

# --- Style ---
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial']
plt.rcParams['svg.fonttype'] = 'none'
plt.rcParams['pdf.fonttype'] = 42
plt.rcParams['font.size'] = 8
plt.rcParams['axes.spines.right'] = False
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.linewidth'] = 0.8

# --- Simulated regression results ---
variables = ['Education (years)', 'Experience', 'Experience²',
             'Female', 'Urban', 'Married']
estimates = np.array([0.085, 0.032, -0.0004, -0.12, 0.045, 0.028])
ci_low    = np.array([0.072, 0.018, -0.0008,  -0.16, 0.012, -0.005])
ci_high   = np.array([0.098, 0.046,  0.0001,  -0.08, 0.078,  0.061])

# --- Figure ---
fig, ax = plt.subplots(figsize=(4.5, 3.5))
y = np.arange(len(variables))[::-1]

for yi, est, lo, hi in zip(y, estimates, ci_low, ci_high):
    is_sig = (lo > 0) or (hi < 0)
    color = '#4E79A7' if is_sig else '#BAB0AC'
    ax.plot([lo, hi], [yi, yi], color=color, lw=1.5, solid_capstyle='round')
    ax.plot(est, yi, 'o', color=color, ms=5, zorder=5)

ax.axvline(0, color='grey', linestyle='--', lw=0.8, alpha=0.6)
ax.set_yticks(y)
ax.set_yticklabels(variables)
ax.set_xlabel('Coefficient (log wage)')

# Specification note
fig.text(0.02, -0.02,
         'Notes: 95% CI shown. OLS with robust SEs. N = 8,420. '
         'Controls: year FE, region FE.',
         fontsize=5.5, color='grey', va='top',
         transform=fig.transFigure)

fig.tight_layout(pad=2)
os.makedirs('./figures', exist_ok=True)
fig.savefig('./figures/coefplot.svg', bbox_inches='tight')
fig.savefig('./figures/coefplot.pdf', bbox_inches='tight')
fig.savefig('./figures/coefplot.png', dpi=300, bbox_inches='tight')
plt.close(fig)
```

---

## Tutorial 2: Event Study (Difference-in-Differences)

**Goal**: Dynamic treatment effects plot with pre/post distinction for a policy evaluation.

```python
import os
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial']
plt.rcParams['svg.fonttype'] = 'none'
plt.rcParams['pdf.fonttype'] = 42
plt.rcParams['font.size'] = 8
plt.rcParams['axes.spines.right'] = False
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.linewidth'] = 0.8

# --- Simulated event study estimates ---
periods = np.arange(-5, 6)
# Pre-treatment: near zero (parallel trends)
coefs = np.concatenate([
    np.random.normal(0, 0.015, 5),    # pre-treatment
    [0.0],                              # period 0 (normalized)
    np.array([0.03, 0.05, 0.07, 0.08, 0.085])  # post-treatment
])
coefs[4] = 0  # normalize period -1 to 0
se = np.full_like(coefs, 0.02)
ci_low = coefs - 1.96 * se
ci_high = coefs + 1.96 * se

# --- Figure ---
fig, ax = plt.subplots(figsize=(5, 3.5))

pre_mask = periods < 0
post_mask = periods >= 0

ax.errorbar(periods[pre_mask], coefs[pre_mask],
            yerr=[coefs[pre_mask] - ci_low[pre_mask],
                  ci_high[pre_mask] - coefs[pre_mask]],
            fmt='o', color='#BAB0AC', ms=4, lw=1.2, capsize=2,
            label='Pre-treatment')

ax.errorbar(periods[post_mask], coefs[post_mask],
            yerr=[coefs[post_mask] - ci_low[post_mask],
                  ci_high[post_mask] - coefs[post_mask]],
            fmt='o', color='#4E79A7', ms=4, lw=1.2, capsize=2,
            label='Post-treatment')

ax.axhline(0, color='grey', linestyle='--', lw=0.8, alpha=0.6)
ax.axvline(-0.5, color='#E15759', linestyle='-', lw=1.0, alpha=0.5)

ax.annotate('Policy enacted', xy=(-0.5, ax.get_ylim()[1] * 0.85),
            fontsize=6, color='#E15759', ha='center')

ax.set_xlabel('Periods relative to treatment')
ax.set_ylabel('Treatment effect')
ax.legend(fontsize=6, frameon=False, loc='upper left')

fig.text(0.02, -0.02,
         'Notes: 95% CI. Period -1 normalized to zero. '
         'SEs clustered at state level.',
         fontsize=5.5, color='grey', va='top',
         transform=fig.transFigure)

fig.tight_layout(pad=2)
os.makedirs('./figures', exist_ok=True)
fig.savefig('./figures/event_study.svg', bbox_inches='tight')
fig.savefig('./figures/event_study.pdf', bbox_inches='tight')
plt.close(fig)
```

---

## Tutorial 3: Choropleth Map with Supporting Bar Panel

**Goal**: Geographic variation in an outcome with top-10 regions highlighted.

```python
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import gridspec

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial']
plt.rcParams['svg.fonttype'] = 'none'
plt.rcParams['font.size'] = 7
plt.rcParams['axes.spines.right'] = False
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.linewidth'] = 0.8

# Note: requires geopandas and a shapefile
# import geopandas as gpd
# gdf = gpd.read_file('path/to/shapefile.shp')
# gdf = gdf.merge(data_df, on='region_id')

fig = plt.figure(figsize=(7.2, 4.0))
gs = gridspec.GridSpec(1, 2, width_ratios=[2.5, 1.0], wspace=0.05)

ax_map = fig.add_subplot(gs[0])
ax_bar = fig.add_subplot(gs[1])

# --- Map panel (simulated) ---
# gdf.plot(column='outcome', cmap='YlGnBu', ax=ax_map,
#          legend=True, edgecolor='white', linewidth=0.2,
#          missing_kwds={'color': '#D9D9D9'})
ax_map.set_axis_off()
ax_map.text(0.5, 0.5, '[Choropleth map\nrequires geopandas\nand shapefile]',
            ha='center', va='center', fontsize=8, color='grey',
            transform=ax_map.transAxes)

# --- Bar panel (simulated top 10) ---
regions = [f'Region {i}' for i in range(1, 11)]
values = np.sort(np.random.uniform(0.3, 0.9, 10))[::-1]
ax_bar.barh(range(10), values, color='#4E79A7', height=0.7)
ax_bar.set_yticks(range(10))
ax_bar.set_yticklabels(regions, fontsize=6)
ax_bar.invert_yaxis()
ax_bar.set_xlabel('Outcome value', fontsize=7)
ax_bar.set_title('Top 10 regions', fontsize=7, fontweight='bold')

# Panel labels
ax_map.text(-0.02, 1.02, 'a', transform=ax_map.transAxes,
            fontsize=10, fontweight='bold')
ax_bar.text(-0.15, 1.02, 'b', transform=ax_bar.transAxes,
            fontsize=10, fontweight='bold')

fig.tight_layout(pad=2)
os.makedirs('./figures', exist_ok=True)
fig.savefig('./figures/map_composite.svg', bbox_inches='tight')
fig.savefig('./figures/map_composite.pdf', bbox_inches='tight')
plt.close(fig)
```

---

## Tutorial 4: Likert Survey Results

**Goal**: Diverging stacked bar chart for 5-point Likert-scale survey data.

```python
import os
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial']
plt.rcParams['svg.fonttype'] = 'none'
plt.rcParams['font.size'] = 7
plt.rcParams['axes.spines.right'] = False
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.linewidth'] = 0.8

# --- Survey data (percentages) ---
items = ['Trust in institutions', 'Economic optimism',
         'Social cohesion', 'Policy satisfaction',
         'Future outlook']
# Columns: [Strongly disagree, Disagree, Neutral, Agree, Strongly agree]
responses = np.array([
    [15, 20, 25, 25, 15],
    [10, 15, 20, 35, 20],
    [ 5, 10, 30, 35, 20],
    [20, 25, 20, 20, 15],
    [ 8, 12, 25, 30, 25],
], dtype=float)

colors = ['#CA0020', '#F4A582', '#F7F7F7', '#92C5DE', '#0571B0']
resp_labels = ['Strongly disagree', 'Disagree', 'Neutral', 'Agree', 'Strongly agree']

fig, ax = plt.subplots(figsize=(6, 3.5))
y = np.arange(len(items))
center_idx = 2  # Neutral

for yi, row in enumerate(responses):
    midpoint = row[center_idx] / 2
    # Center bar (split)
    ax.barh(yi, row[center_idx], left=-midpoint,
            color=colors[center_idx], height=0.65, edgecolor='white', linewidth=0.3)
    # Negative side
    cum_neg = -midpoint
    for j in range(center_idx - 1, -1, -1):
        ax.barh(yi, row[j], left=cum_neg - row[j],
                color=colors[j], height=0.65, edgecolor='white', linewidth=0.3)
        cum_neg -= row[j]
    # Positive side
    cum_pos = midpoint
    for j in range(center_idx + 1, len(row)):
        ax.barh(yi, row[j], left=cum_pos,
                color=colors[j], height=0.65, edgecolor='white', linewidth=0.3)
        cum_pos += row[j]

ax.axvline(0, color='black', linewidth=0.5)
ax.set_yticks(y)
ax.set_yticklabels(items)
ax.set_xlabel('Percentage (%)')

# Manual legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=c, label=l) for c, l in zip(colors, resp_labels)]
ax.legend(handles=legend_elements, loc='lower right', fontsize=5.5,
          frameon=False, ncol=2)

fig.tight_layout(pad=2)
os.makedirs('./figures', exist_ok=True)
fig.savefig('./figures/likert.svg', bbox_inches='tight')
fig.savefig('./figures/likert.pdf', bbox_inches='tight')
plt.close(fig)
```

---

## Tutorial 5: Multi-Panel Regression Summary (R)

**Goal**: Complete R workflow for a multi-panel figure using ggplot2 + patchwork.

```r
library(ggplot2)
library(patchwork)
library(broom)
library(fixest)

# --- Theme ---
theme_set(
  theme_classic(base_size = 7, base_family = "Arial") +
    theme(
      panel.grid = element_blank(),
      legend.title = element_blank(),
      plot.tag = element_text(face = "bold", size = 10)
    )
)

# --- Simulated data ---
set.seed(42)
n <- 5000
df <- data.frame(
  y = rnorm(n),
  x1 = rnorm(n),
  x2 = rnorm(n),
  group = sample(c("A", "B", "C"), n, replace = TRUE),
  state = sample(1:50, n, replace = TRUE),
  year = sample(2010:2020, n, replace = TRUE)
)
df$y <- 0.5 * df$x1 - 0.3 * df$x2 + rnorm(n, sd = 0.5)

# --- Models ---
m1 <- feols(y ~ x1 + x2, data = df, cluster = ~state)
m2 <- feols(y ~ x1 + x2 | state, data = df, cluster = ~state)
m3 <- feols(y ~ x1 + x2 | state + year, data = df, cluster = ~state)

# Panel a: Main coefficient plot
p_a <- coefplot(list("OLS" = m1, "+ State FE" = m2, "+ State & Year FE" = m3),
                main = "Main Coefficients")

# Panel b: Heterogeneity by group
models_by_group <- lapply(split(df, df$group), function(d) {
  feols(y ~ x1 + x2 | state, data = d, cluster = ~state)
})
p_b <- coefplot(models_by_group, main = "Heterogeneity by Group")

# Combine
combined <- p_a + p_b +
  plot_annotation(tag_levels = "a")

ggsave("figures/regression_summary.pdf", combined,
       width = 183, height = 90, units = "mm")
ggsave("figures/regression_summary.svg", combined,
       width = 183, height = 90, units = "mm")
```

---

## Related files

- [SKILL.md](../SKILL.md) — When to use this skill
- [api.md](api.md) — Reusable helper implementations
- [common-patterns.md](common-patterns.md) — Layout and encoding patterns used above
- [design-theory.md](design-theory.md) — Why these choices exist
- [chart-types.md](chart-types.md) — Coefficient plot, event study, Likert, choropleth, Sankey, DAG
