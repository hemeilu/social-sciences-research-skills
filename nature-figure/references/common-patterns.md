# Common Patterns — Social Science Figure Making

Reusable layout and encoding patterns for social-science publication figures.

---

## Pattern 1: Regression Summary Figure (Multi-Panel)

The canonical social-science result figure: main coefficients + heterogeneity +
mechanism + robustness in one composite.

```python
import matplotlib.pyplot as plt
from matplotlib import gridspec

fig = plt.figure(figsize=(7.2, 5.5))
gs = gridspec.GridSpec(2, 3, height_ratios=[1.2, 1.0], hspace=0.35, wspace=0.4)

ax_a = fig.add_subplot(gs[0, :2])   # main coefficient plot (hero panel)
ax_b = fig.add_subplot(gs[0, 2])    # heterogeneity by subgroup
ax_c = fig.add_subplot(gs[1, 0])    # marginal effect / mechanism
ax_d = fig.add_subplot(gs[1, 1])    # robustness checks
ax_e = fig.add_subplot(gs[1, 2])    # placebo / falsification
```

Rules:
- The main coefficient plot (panel a) should be the largest panel.
- Heterogeneity panel should use the same x-axis scale as the main panel.
- Robustness panels can use different specifications but same outcome variable.

### R equivalent

```r
library(patchwork)

p_a <- ggplot(...) + ...   # main coefplot
p_b <- ggplot(...) + ...   # heterogeneity
p_c <- ggplot(...) + ...   # marginal effect
p_d <- ggplot(...) + ...   # robustness

(p_a | p_b) / (p_c | p_d) +
  plot_annotation(tag_levels = 'a') &
  theme(plot.tag = element_text(face = 'bold', size = 10))
```

---

## Pattern 2: Event Study with Annotation

Standard for difference-in-differences and policy evaluation.

```python
import numpy as np

# Pre-treatment in grey, post-treatment in color
pre_mask = periods < 0
post_mask = periods >= 0

ax.errorbar(periods[pre_mask], coefs[pre_mask],
            yerr=[coefs[pre_mask] - ci_lo[pre_mask],
                  ci_hi[pre_mask] - coefs[pre_mask]],
            fmt='o', color='#BAB0AC', ms=4, lw=1.2, capsize=2,
            label='Pre-treatment')

ax.errorbar(periods[post_mask], coefs[post_mask],
            yerr=[coefs[post_mask] - ci_lo[post_mask],
                  ci_hi[post_mask] - coefs[post_mask]],
            fmt='o', color='#4E79A7', ms=4, lw=1.2, capsize=2,
            label='Post-treatment')

# Reference lines
ax.axhline(0, color='grey', linestyle='--', lw=0.8, alpha=0.6)
ax.axvline(-0.5, color='#E15759', linestyle='-', lw=1.0, alpha=0.5,
           label='Treatment onset')

# Annotation
ax.annotate('Policy enacted', xy=(-0.5, ax.get_ylim()[1] * 0.9),
            fontsize=6, color='#E15759', ha='center')
```

---

## Pattern 3: Choropleth + Bar Side Panel

Map with a supporting bar chart showing top/bottom regions.

```python
fig = plt.figure(figsize=(7.2, 4.0))
gs = gridspec.GridSpec(1, 2, width_ratios=[2.5, 1.0], wspace=0.05)

ax_map = fig.add_subplot(gs[0])
ax_bar = fig.add_subplot(gs[1])

# Map (left panel)
gdf.plot(column='variable', cmap='YlGnBu', ax=ax_map,
         legend=True, edgecolor='white', linewidth=0.2)
ax_map.set_axis_off()

# Supporting bar (right panel) — top 10 regions
top10 = df.nlargest(10, 'variable')
ax_bar.barh(range(10), top10['variable'], color='#4E79A7', height=0.7)
ax_bar.set_yticks(range(10))
ax_bar.set_yticklabels(top10['region'], fontsize=6)
ax_bar.invert_yaxis()
```

---

## Pattern 4: Treatment vs Control Comparison

Binary comparison with clear visual distinction.

```python
colors_tc = ['#4E79A7', '#BAB0AC']  # treatment, control
labels_tc = ['Treatment', 'Control']

bars = ax.bar([0, 1], [mean_treat, mean_control],
              yerr=[se_treat, se_control],
              color=colors_tc, edgecolor='white', linewidth=0.5,
              capsize=4, error_kw={'lw': 1.2})

# Significance bracket
if p_value < 0.05:
    y_bracket = max(mean_treat, mean_control) + max(se_treat, se_control) + 0.02
    ax.plot([0, 0, 1, 1], [y_bracket - 0.01, y_bracket, y_bracket, y_bracket - 0.01],
            color='black', lw=0.8)
    ax.text(0.5, y_bracket + 0.005, f'p = {p_value:.3f}',
            ha='center', fontsize=6)
```

---

## Pattern 5: Subgroup Heterogeneity (Forest-Style)

Shows the same coefficient estimated across subgroups.

```python
def make_heterogeneity(ax, subgroups, estimates, ci_low, ci_high,
                       overall_est=None, color='#4E79A7'):
    """Forest-style subgroup heterogeneity plot."""
    import numpy as np
    y = np.arange(len(subgroups))[::-1]

    for yi, est, lo, hi in zip(y, estimates, ci_low, ci_high):
        ax.plot([lo, hi], [yi, yi], color=color, lw=1.5)
        ax.plot(est, yi, 'o', color=color, ms=5, zorder=5)

    # Overall estimate as diamond
    if overall_est is not None:
        ax.plot(overall_est, -1, 'D', color='#E15759', ms=7, zorder=5)
        ax.axhline(-0.5, color='grey', lw=0.5, ls='-')

    ax.axvline(0, color='grey', linestyle='--', lw=0.8)
    ax.set_yticks(list(y) + ([-1] if overall_est else []))
    ax.set_yticklabels(list(subgroups) + (['Overall'] if overall_est else []))
```

---

## Pattern 6: Likert Response Summary

Diverging stacked bars for survey data.

```python
# See chart-types.md for full make_likert() implementation
# Key visual rules:
# - Neutral category straddles the center (split half-left, half-right)
# - Negative responses extend left, positive extend right
# - Use RdBu diverging palette from ColorBrewer
# - Vertical line at x=0 as anchor
```

---

## Pattern 7: Multi-Model Comparison

Comparing coefficients across different model specifications.

```python
def make_model_comparison(ax, var_name, models, model_labels, colors=None):
    """
    Show the same variable's coefficient across multiple models.
    """
    import numpy as np
    if colors is None:
        colors = ['#4E79A7', '#F28E2B', '#E15759', '#76B7B2']

    y = np.arange(len(models))[::-1]
    for yi, (est, lo, hi), label, color in zip(y, models, model_labels, colors):
        ax.plot([lo, hi], [yi, yi], color=color, lw=1.5)
        ax.plot(est, yi, 'o', color=color, ms=5, zorder=5, label=label)

    ax.axvline(0, color='grey', linestyle='--', lw=0.8)
    ax.set_yticks(y)
    ax.set_yticklabels(model_labels)
    ax.set_title(var_name, fontsize=8, fontweight='bold')
```

---

## Pattern 8: Dynamic y-axis tightening

Same as natural-science figures — never use 0–100 when data is in 80–95.

```python
margin = (values.max() - values.min()) * 0.15
ax.set_ylim([values.min() - margin, values.max() + margin])
```

---

## Pattern 9: Annotation for Specification Notes

Social-science figures often need footnotes about the specification.

```python
fig.text(0.02, -0.02,
         'Notes: 95% CI shown. SEs clustered at state level. '
         'All models include year and state FE. N = 15,420.',
         fontsize=5.5, color='grey', va='top', ha='left',
         transform=fig.transFigure)
```

---

## Pattern 10: Predicted Values with Confidence Band

For nonlinear models (logit, probit, polynomial).

```python
ax.plot(x_grid, predicted, color='#4E79A7', lw=1.5, label='Predicted')
ax.fill_between(x_grid, ci_low, ci_high, color='#4E79A7', alpha=0.15)
ax.scatter(x_data, y_data, color='#BAB0AC', s=8, alpha=0.3,
           label='Observed', zorder=3)
ax.legend(fontsize=6, frameon=False)
```

---

## Pattern 11: Parallel Trends Visualization

Pre-treatment trends for treatment and control groups.

```python
# Treatment group
ax.plot(time_pre, y_treat_pre, '-o', color='#4E79A7', ms=4, lw=1.5,
        label='Treatment')
ax.plot(time_post, y_treat_post, '-o', color='#4E79A7', ms=4, lw=1.5)

# Control group
ax.plot(time_pre, y_control_pre, '-s', color='#BAB0AC', ms=4, lw=1.5,
        label='Control')
ax.plot(time_post, y_control_post, '-s', color='#BAB0AC', ms=4, lw=1.5)

# Treatment onset
ax.axvline(treatment_time, color='#E15759', linestyle='--', lw=1.0, alpha=0.6)
ax.fill_between(time_post, ax.get_ylim()[0], ax.get_ylim()[1],
                color='#E15759', alpha=0.03)
```

---

## Pattern 12: Semantic Color Mapping Across Panels

Always map colors consistently across all panels in a figure:

```python
group_colors = {
    'Female':        '#4E79A7',
    'Male':          '#F28E2B',
    'Urban':         '#76B7B2',
    'Rural':         '#E15759',
    'High income':   '#59A14F',
    'Low income':    '#EDC948',
}
# Use in every panel:
colors = [group_colors[g] for g in groups]
```

Rule: the same subgroup keeps the same color in every panel. Do not remap.

---

## Pattern 13: Compact Single-Panel for Working Papers

Many economics working papers use simple, clean single-panel figures.

```python
fig, ax = plt.subplots(figsize=(5, 3.5))

# Style for working-paper clarity
plt.rcParams.update({
    'font.size': 9,
    'axes.linewidth': 0.8,
})

# ... plot code ...

fig.tight_layout(pad=1.5)
fig.savefig('figure1.pdf', bbox_inches='tight')
```

---

## Related files

- [SKILL.md](../SKILL.md) — When to use this skill
- [api.md](api.md) — Helper function signatures and PALETTE
- [design-theory.md](design-theory.md) — Rationale behind every pattern above
- [nature-social-science-observations.md](nature-social-science-observations.md) — Real social-science journal figure conventions
- [tutorials.md](tutorials.md) — End-to-end walkthroughs
- [chart-types.md](chart-types.md) — Coefficient plot, event study, Likert, choropleth, Sankey, DAG
