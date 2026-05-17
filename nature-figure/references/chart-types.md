# Chart Types — Social Science Figure Making

Specialized chart patterns for social-science publication figures.
Each section includes the key code pattern for both Python and R.

---

## Coefficient Plot (Coefplot)

The single most common chart in empirical social science. Displays regression
coefficients with confidence intervals.

### Python

```python
import matplotlib.pyplot as plt
import numpy as np

def make_coefplot(ax, labels, estimates, ci_low, ci_high,
                  color='#4E79A7', ref=0.0, xlabel=None,
                  marker='o', markersize=6, lw=1.8, highlight_sig=True):
    """
    Coefficient plot with confidence intervals.

    Parameters
    ----------
    labels     : list[str]  — variable names
    estimates  : array      — point estimates
    ci_low     : array      — lower CI bound
    ci_high    : array      — upper CI bound
    highlight_sig : bool    — gray out non-significant coefficients
    """
    y = np.arange(len(labels))[::-1]
    sig_color = color
    nonsig_color = '#BAB0AC'

    for yi, est, lo, hi in zip(y, estimates, ci_low, ci_high):
        is_sig = (lo > ref) or (hi < ref)
        c = sig_color if (highlight_sig and is_sig) else nonsig_color
        ax.plot([lo, hi], [yi, yi], color=c, lw=lw, solid_capstyle='round')
        ax.plot(est, yi, marker=marker, ms=markersize, color=c, zorder=5)

    ax.axvline(ref, color='#767676', linestyle='--', linewidth=1.0, alpha=0.7)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    if xlabel:
        ax.set_xlabel(xlabel)
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)
```

### R

```r
library(ggplot2)
library(broom)

# From a fixest model:
library(fixest)
model <- feols(y ~ x1 + x2 + x3 | fe1 + fe2, data = df, cluster = ~cluster_var)

# Quick coefplot
coefplot(model, main = "Regression Coefficients")

# Or with ggplot2 + broom:
tidy_df <- broom::tidy(model, conf.int = TRUE)
ggplot(tidy_df, aes(x = estimate, y = reorder(term, estimate))) +
  geom_vline(xintercept = 0, linetype = "dashed", color = "grey60") +
  geom_pointrange(aes(xmin = conf.low, xmax = conf.high),
                  color = "#4E79A7", size = 0.4) +
  labs(x = "Coefficient estimate", y = NULL) +
  theme_classic(base_size = 7, base_family = "Arial")
```

---

## Marginal Effect Plot

Shows how the predicted outcome changes with a continuous or categorical variable,
holding other variables at representative values.

### Python

```python
def make_marginal_effect(ax, x_values, predicted, ci_low, ci_high,
                         color='#4E79A7', xlabel=None, ylabel=None,
                         fill_alpha=0.2):
    """Marginal effect with confidence band."""
    ax.plot(x_values, predicted, color=color, lw=2)
    ax.fill_between(x_values, ci_low, ci_high, color=color, alpha=fill_alpha)
    if xlabel:
        ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)
```

### R

```r
library(marginaleffects)

# From a model:
mfx <- avg_slopes(model, variables = "x1", by = "group")
plot_slopes(model, variables = "x1", condition = "moderator") +
  labs(x = "Moderator value", y = "Marginal effect of X1") +
  theme_classic(base_size = 7, base_family = "Arial")
```

---

## Event Study / Difference-in-Differences Plot

Central to causal inference in economics and political science. Shows dynamic
treatment effects relative to an event/policy.

### Python

```python
def make_event_study(ax, periods, estimates, ci_low, ci_high,
                     treatment_period=0, color='#4E79A7',
                     pre_color='#BAB0AC', xlabel='Periods relative to treatment',
                     ylabel='Treatment effect'):
    """
    Event study plot with pre/post distinction.
    """
    import numpy as np
    periods = np.array(periods)
    pre_mask = periods < treatment_period
    post_mask = periods >= treatment_period

    # Pre-treatment (should be ~0 for parallel trends)
    ax.errorbar(periods[pre_mask], estimates[pre_mask],
                yerr=[estimates[pre_mask] - ci_low[pre_mask],
                      ci_high[pre_mask] - estimates[pre_mask]],
                fmt='o', color=pre_color, ms=5, lw=1.5, capsize=3)

    # Post-treatment
    ax.errorbar(periods[post_mask], estimates[post_mask],
                yerr=[estimates[post_mask] - ci_low[post_mask],
                      ci_high[post_mask] - estimates[post_mask]],
                fmt='o', color=color, ms=5, lw=1.5, capsize=3)

    ax.axhline(0, color='#767676', linestyle='--', linewidth=0.8, alpha=0.7)
    ax.axvline(treatment_period - 0.5, color='#E15759', linestyle='-',
               linewidth=1.0, alpha=0.6)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)
```

### R

```r
library(fixest)

# With fixest sunab() or i() for event study:
model_es <- feols(y ~ i(time_to_treat, ref = -1) | unit + time, data = df)
iplot(model_es,
      main = "Event Study: Dynamic Treatment Effects",
      xlab = "Periods relative to treatment",
      ylab = "Estimated coefficient")
```

---

## Likert / Diverging Stacked Bar Chart

Standard for survey data. Shows response distributions with a neutral center.

### Python

```python
def make_likert(ax, categories, responses, response_labels, colors,
                center_idx=2):
    """
    Diverging stacked bar for Likert-scale data.

    Parameters
    ----------
    categories      : list[str]  — survey items (y-axis)
    responses       : ndarray    — shape (n_categories, n_response_levels), values in %
    response_labels : list[str]  — e.g. ['Strongly disagree', ..., 'Strongly agree']
    colors          : list[str]  — one per response level
    center_idx      : int        — index of the neutral/center response
    """
    import numpy as np
    n_cats, n_resp = responses.shape
    y = np.arange(n_cats)

    # Split into negative (left of center) and positive (right)
    midpoint = responses[:, center_idx] / 2
    cumulative_neg = -midpoint.copy()
    for i in range(center_idx - 1, -1, -1):
        left = cumulative_neg - responses[:, i]
        ax.barh(y, responses[:, i], left=cumulative_neg - responses[:, i],
                color=colors[i], label=response_labels[i], height=0.7)
        cumulative_neg -= responses[:, i]

    # Center bar (split)
    ax.barh(y, responses[:, center_idx], left=-midpoint,
            color=colors[center_idx], label=response_labels[center_idx], height=0.7)

    # Positive side
    cumulative_pos = midpoint.copy()
    for i in range(center_idx + 1, n_resp):
        ax.barh(y, responses[:, i], left=cumulative_pos,
                color=colors[i], label=response_labels[i], height=0.7)
        cumulative_pos += responses[:, i]

    ax.axvline(0, color='black', linewidth=0.5)
    ax.set_yticks(y)
    ax.set_yticklabels(categories)
    ax.set_xlabel('Percentage')
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)
```

### R

```r
library(ggplot2)
library(ggstats)  # or HH::likert

# With ggstats:
gglikert(survey_df, include = q1:q10) +
  theme_classic(base_size = 7, base_family = "Arial")
```

---

## Choropleth Map

Geographic distribution of a variable. Essential for spatial social-science work.

### Python

```python
import geopandas as gpd
import matplotlib.pyplot as plt

def make_choropleth(ax, gdf, column, cmap='YlGnBu', legend=True,
                    edgecolor='white', linewidth=0.3, title=None,
                    missing_color='#D9D9D9'):
    """
    Choropleth map from a GeoDataFrame.

    Parameters
    ----------
    gdf     : GeoDataFrame with geometry and data columns
    column  : str — column name to visualize
    """
    gdf.plot(column=column, cmap=cmap, ax=ax, legend=legend,
             edgecolor=edgecolor, linewidth=linewidth,
             missing_kwds={'color': missing_color, 'label': 'No data'})
    ax.set_axis_off()
    if title:
        ax.set_title(title, fontsize=8, fontweight='bold')
```

### R

```r
library(sf)
library(ggplot2)

ggplot(geo_df) +
  geom_sf(aes(fill = variable), color = "white", linewidth = 0.2) +
  scale_fill_viridis_c(option = "YlGnBu", direction = 1) +
  theme_void(base_family = "Arial") +
  labs(fill = "Variable name")
```

---

## Sankey / Alluvial Diagram

Shows flows, transitions, or categorical shifts between states.

### R (preferred)

```r
library(ggalluvial)

ggplot(flow_df, aes(axis1 = from, axis2 = to, y = count)) +
  geom_alluvium(aes(fill = category), width = 1/8) +
  geom_stratum(width = 1/4, fill = "grey90", color = "grey40") +
  geom_text(stat = "stratum", aes(label = after_stat(stratum)), size = 2.5) +
  scale_fill_brewer(palette = "Set2") +
  theme_void(base_family = "Arial") +
  labs(title = "Transitions between states")
```

### Python

```python
# Use matplotlib-sankey or plotly (static export)
from matplotlib.sankey import Sankey

fig, ax = plt.subplots(figsize=(8, 5))
sankey = Sankey(ax=ax, unit='%')
sankey.add(flows=[25, -10, -15], labels=['Input', 'A', 'B'],
           orientations=[0, 1, -1])
sankey.finish()
```

---

## DAG (Directed Acyclic Graph) for Causal Inference

Communicates the causal identification strategy.

### R (preferred)

```r
library(ggdag)

dag <- dagify(
  Y ~ D + X + U,
  D ~ Z + X,
  exposure = "D",
  outcome = "Y",
  latent = "U"
)

ggdag(dag, text_size = 3, node_size = 12) +
  theme_dag() +
  labs(title = "Identification Strategy")
```

### Python

```python
import networkx as nx
import matplotlib.pyplot as plt

def make_dag(ax, edges, node_positions, node_colors=None,
             edge_color='#4D4D4D', node_size=800):
    """Simple DAG using networkx."""
    G = nx.DiGraph()
    G.add_edges_from(edges)
    if node_colors is None:
        node_colors = ['#4E79A7'] * len(G.nodes)
    nx.draw(G, pos=node_positions, ax=ax,
            node_color=node_colors, node_size=node_size,
            edge_color=edge_color, with_labels=True,
            font_size=8, font_family='Arial',
            arrows=True, arrowsize=15)
    ax.set_axis_off()
```

---

## Predicted Probability Plot

For logit/probit models showing how predicted probability varies.

### R

```r
library(marginaleffects)

plot_predictions(model, condition = "x_var", type = "response") +
  labs(y = "Predicted probability", x = "Explanatory variable") +
  theme_classic(base_size = 7, base_family = "Arial")
```

### Python

```python
def make_predicted_prob(ax, x, prob, ci_low, ci_high,
                        color='#4E79A7', xlabel=None, ylabel='Predicted probability'):
    """Predicted probability with confidence band."""
    ax.plot(x, prob, color=color, lw=2)
    ax.fill_between(x, ci_low, ci_high, color=color, alpha=0.15)
    ax.set_ylim(0, 1)
    if xlabel:
        ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)
```

---

## Slope Chart / Bump Chart

Shows rank changes or before/after comparisons.

### Python

```python
def make_slope_chart(ax, labels, before, after, colors=None,
                     before_label='Before', after_label='After'):
    """Slope chart for paired comparisons."""
    import numpy as np
    n = len(labels)
    if colors is None:
        colors = ['#4E79A7'] * n
    for i, (lab, b, a, c) in enumerate(zip(labels, before, after, colors)):
        ax.plot([0, 1], [b, a], color=c, lw=1.5, marker='o', ms=5)
        ax.text(-0.05, b, lab, ha='right', va='center', fontsize=7, color=c)
        ax.text(1.05, a, f'{a:.1f}', ha='left', va='center', fontsize=7, color=c)
    ax.set_xticks([0, 1])
    ax.set_xticklabels([before_label, after_label])
    ax.set_xlim(-0.3, 1.3)
    ax.spines['right'].set_visible(False)
    ax.spines['top'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
```

---

## GridSpec Multi-Panel Layout

Same as general matplotlib pattern, widely used in multi-panel social-science figures.

```python
from matplotlib import gridspec

# 2-row, 3-column layout for regression summary figure
fig = plt.figure(figsize=(7.2, 5.5))
gs = gridspec.GridSpec(2, 3, height_ratios=[1.2, 1.0], hspace=0.3, wspace=0.35)

ax_a = fig.add_subplot(gs[0, :2])   # main coefficient plot (spans 2 cols)
ax_b = fig.add_subplot(gs[0, 2])    # heterogeneity
ax_c = fig.add_subplot(gs[1, 0])    # marginal effect
ax_d = fig.add_subplot(gs[1, 1])    # robustness
ax_e = fig.add_subplot(gs[1, 2])    # mechanism
```

---

## Related files

- [SKILL.md](../SKILL.md) — When to use this skill
- [api.md](api.md) — PALETTE and core helper signatures
- [common-patterns.md](common-patterns.md) — Layout patterns for social-science figures
- [design-theory.md](design-theory.md) — Rationale and color theory
- [tutorials.md](tutorials.md) — Full end-to-end walkthroughs
