# API Reference — Social Science Figure Making

Conventions, constants, and reusable code blocks for social-science publication figures.

---

## Constants

### PALETTE — Social Science

```python
PALETTE = {
    # Categorical groups — colorblind-safe (Tableau 10 inspired)
    "group_1":  "#4E79A7",   # steel blue
    "group_2":  "#F28E2B",   # warm orange
    "group_3":  "#E15759",   # soft red
    "group_4":  "#76B7B2",   # teal
    "group_5":  "#59A14F",   # sage green
    "group_6":  "#EDC948",   # gold
    "group_7":  "#B07AA1",   # muted purple
    "group_8":  "#FF9DA7",   # pink
    "group_9":  "#9C755F",   # brown
    "group_10": "#BAB0AC",   # warm grey

    # Binary treatment/control
    "treatment":  "#4E79A7",
    "control":    "#BAB0AC",

    # Significance coding
    "significant":     "#E15759",
    "not_significant": "#BAB0AC",

    # Directional semantics (use sparingly)
    "positive":  "#59A14F",
    "negative":  "#E15759",

    # Neutral support
    "neutral_light": "#D9D9D9",
    "neutral_mid":   "#969696",
    "neutral_dark":  "#4D4D4D",
    "neutral_black": "#252525",
}

DEFAULT_COLORS = [
    PALETTE["group_1"],
    PALETTE["group_2"],
    PALETTE["group_3"],
    PALETTE["group_4"],
    PALETTE["group_5"],
    PALETTE["group_6"],
    PALETTE["group_7"],
    PALETTE["group_8"],
    PALETTE["group_9"],
    PALETTE["group_10"],
]

# Sequential palettes for maps and heatmaps — use matplotlib/R cmap names:
# 'YlGnBu', 'YlOrRd', 'Blues', 'viridis', 'plasma', 'Oranges'

# Diverging palettes for effect direction:
# 'RdBu_r', 'BrBG', 'PiYG', 'PRGn'

# Likert-scale palettes (5-point)
LIKERT_5 = {
    "strongly_disagree": "#CA0020",
    "disagree":          "#F4A582",
    "neutral":           "#F7F7F7",
    "agree":             "#92C5DE",
    "strongly_agree":    "#0571B0",
}

LIKERT_5_COLORS = [
    LIKERT_5["strongly_disagree"],
    LIKERT_5["disagree"],
    LIKERT_5["neutral"],
    LIKERT_5["agree"],
    LIKERT_5["strongly_agree"],
]
```

Use `DEFAULT_COLORS` for categorical comparisons (groups, countries, treatment arms).
Use `LIKERT_5_COLORS` for diverging survey response data.
Use sequential cmaps for spatial/intensity data.

### R palette equivalents

```r
# Tableau 10 in R:
library(ggplot2)
scale_color_tableau <- scale_color_manual(values = c(
  "#4E79A7", "#F28E2B", "#E15759", "#76B7B2", "#59A14F",
  "#EDC948", "#B07AA1", "#FF9DA7", "#9C755F", "#BAB0AC"
))

# Or use ggthemes:
library(ggthemes)
scale_color_tableau()

# ColorBrewer (built into ggplot2):
scale_color_brewer(palette = "Set2")     # qualitative
scale_fill_distiller(palette = "YlGnBu") # sequential
scale_fill_brewer(palette = "RdBu")      # diverging
```

---

## MANDATORY font + SVG rules (always first, no exceptions)

These three lines are **non-negotiable** and must appear at the top of every Python script:

```python
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']
plt.rcParams['svg.fonttype'] = 'none'   # keeps text as <text> nodes, not paths
```

**Output format**: always save as `.svg` (primary). PDF/PNG are optional secondary exports.

---

## apply_publication_style()

```python
def apply_publication_style(font_size=7, axes_linewidth=0.8, use_tex=False):
    """Apply social-science journal-style rcParams. Call once before creating any figures."""
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']
    plt.rcParams['svg.fonttype'] = 'none'
    plt.rcParams['pdf.fonttype'] = 42
    plt.rcParams['font.size'] = font_size
    plt.rcParams['axes.spines.right'] = False
    plt.rcParams['axes.spines.top'] = False
    plt.rcParams['axes.linewidth'] = axes_linewidth
    plt.rcParams['legend.frameon'] = False
    if use_tex:
        plt.rcParams['text.usetex'] = True
```

**Presets:**
- Dense journal-width multi-panels: `apply_publication_style(font_size=7, axes_linewidth=0.8)`
- Compact single figures: `apply_publication_style(font_size=9, axes_linewidth=1.0)`
- Slide-sized panels: `apply_publication_style(font_size=16, axes_linewidth=2.0)`

---

## is_dark(hex_color, threshold=128)

```python
def is_dark(hex_color, threshold=128):
    """Return True if hex color is dark (use white text on it)."""
    c = hex_color.lstrip('#')
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return (0.299*r + 0.587*g + 0.114*b) < threshold
```

---

## add_panel_label(ax, label, ...)

```python
def add_panel_label(ax, label, x=-0.06, y=1.02, fontsize=10,
                    color='black', fontweight='bold'):
    """Place a journal-style panel label near the top-left edge."""
    ax.text(
        x, y, label,
        transform=ax.transAxes,
        fontsize=fontsize,
        fontweight=fontweight,
        color=color,
        ha='left',
        va='bottom',
    )
```

---

## make_coefplot(ax, labels, estimates, ci_low, ci_high, ...)

```python
def make_coefplot(ax, labels, estimates, ci_low, ci_high,
                  color='#4E79A7', ref=0.0, xlabel=None,
                  marker='o', markersize=5, lw=1.5, highlight_sig=True):
    """
    Coefficient plot — the core social-science chart.

    Parameters
    ----------
    labels     : list[str]  — variable names
    estimates  : array      — point estimates
    ci_low     : array      — lower CI bound (95% CI default)
    ci_high    : array      — upper CI bound
    ref        : float      — null reference line (usually 0)
    highlight_sig : bool    — gray out non-significant coefficients
    """
    import numpy as np
    y = np.arange(len(labels))[::-1]
    nonsig_color = '#BAB0AC'

    for yi, est, lo, hi in zip(y, estimates, ci_low, ci_high):
        is_sig = (lo > ref) or (hi < ref)
        c = color if (highlight_sig and is_sig) else nonsig_color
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

---

## make_grouped_bar(ax, categories, series, labels, ...)

```python
def make_grouped_bar(ax, categories, series, labels,
                     ylabel='Value', colors=None,
                     annotate=False, bar_width=0.8,
                     error_kw=None):
    """
    Grouped bar chart for treatment group comparisons.
    """
    import numpy as np
    if colors is None:
        colors = DEFAULT_COLORS
    if error_kw is None:
        error_kw = {'elinewidth': 1.5, 'capthick': 1.5, 'capsize': 4}
    n_groups = len(series)
    n_cats = len(categories)
    w = bar_width / n_groups
    x = np.arange(n_cats)
    containers = []
    for i, (vals, label, color) in enumerate(zip(series, labels, colors)):
        offset = (i - (n_groups - 1) / 2) * w
        bars = ax.bar(x + offset, vals, width=w, label=label,
                      color=color, edgecolor='white', linewidth=0.5,
                      error_kw=error_kw)
        containers.append(bars)
        if annotate:
            for bar, val in zip(bars, vals):
                ax.text(bar.get_x() + bar.get_width() / 2,
                        bar.get_height() + 0.01,
                        f'{val:.2f}', ha='center', va='bottom', fontsize=6)
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylabel(ylabel)
    ax.legend()
    return containers
```

---

## make_trend(ax, x, y_series, labels, ...)

```python
def make_trend(ax, x, y_series, labels,
               colors=None, ylabel=None, xlabel=None,
               show_shadow=False, shadow_alpha=0.15,
               lw=1.5, marker='o', markersize=4):
    """
    Multi-line trend plot for time series and longitudinal data.
    """
    import numpy as np
    if colors is None:
        colors = DEFAULT_COLORS
    for y, label, color in zip(y_series, labels, colors):
        y = np.asarray(y)
        if y.ndim == 2:
            mean, std = y.mean(0), y.std(0)
        else:
            mean, std = y, None
        ax.plot(x, mean, color=color, lw=lw, marker=marker,
                markersize=markersize, label=label)
        if show_shadow and std is not None:
            ax.fill_between(x, mean - std, mean + std,
                            color=color, alpha=shadow_alpha)
    if ylabel:
        ax.set_ylabel(ylabel)
    if xlabel:
        ax.set_xlabel(xlabel)
    ax.legend()
```

---

## make_heatmap(ax, matrix, ...)

```python
def make_heatmap(ax, matrix, x_labels=None, y_labels=None,
                 cmap='YlGnBu', cbar_label=None, annotate=False,
                 fmt='{:.2f}', fontsize=6):
    """
    2D heatmap — useful for correlation matrices, cross-tabulations.
    """
    import numpy as np
    import matplotlib as mpl
    im = ax.imshow(matrix, cmap=cmap, aspect='auto')
    if cbar_label:
        cbar = ax.figure.colorbar(im, ax=ax)
        cbar.set_label(cbar_label)
    if x_labels:
        ax.set_xticks(range(len(x_labels)))
        ax.set_xticklabels(x_labels, rotation=30, ha='right')
    if y_labels:
        ax.set_yticks(range(len(y_labels)))
        ax.set_yticklabels(y_labels)
    if annotate:
        norm = mpl.colors.Normalize(vmin=matrix.min(), vmax=matrix.max())
        cm_obj = plt.get_cmap(cmap)
        for (i, j), val in np.ndenumerate(matrix):
            r, g, b, _ = cm_obj(norm(val))
            lum = 0.299*r + 0.587*g + 0.114*b
            color = 'white' if lum < 0.5 else 'black'
            ax.text(j, i, fmt.format(val), ha='center', va='center',
                    fontsize=fontsize, color=color)
    ax.set_frame_on(False)
```

---

## finalize_figure(fig, out_path, ...)

```python
def finalize_figure(fig, out_path, formats=None, dpi=300,
                    pad=2, bbox_inches=None, close=True):
    """
    Apply tight_layout and save figure.
    """
    import os
    from pathlib import Path
    fig.tight_layout(pad=pad)
    base = Path(out_path)
    os.makedirs(base.parent, exist_ok=True)
    if formats is None:
        formats = [base.suffix.lstrip('.') or 'png']
        base = base.with_suffix('')
    saved = []
    for fmt in formats:
        p = str(base) + f'.{fmt}'
        kw = {}
        if bbox_inches is not None:
            kw['bbox_inches'] = bbox_inches
        fig.savefig(p, dpi=dpi, **kw)
        saved.append(p)
    if close:
        plt.close(fig)
    return saved
```

---

## Validation Rules

- `make_coefplot`: `len(labels)` must equal length of `estimates`, `ci_low`, `ci_high`.
- `make_grouped_bar`: `len(categories)` must equal length of each array in `series`.
- `make_trend`: each array in `y_series` must have same length as `x`.
- `make_heatmap`: `matrix` must be 2D; `x_labels` length = `matrix.shape[1]`; `y_labels` length = `matrix.shape[0]`.
- `finalize_figure`: supported formats — `png`, `pdf`, `svg`, `eps`, `jpg`, `tif`.

---

## Conventions

- Save outputs under `./figures/` (or path given by user); `finalize_figure` creates parent dirs.
- In headless / batch runs, set non-interactive backend before importing pyplot:
  ```python
  import matplotlib
  matplotlib.use('Agg')
  import matplotlib.pyplot as plt
  ```
- Always `plt.close(fig)` after saving to free memory.
- Use colorblind-safe palettes (Tableau 10 or ColorBrewer) by default.
- Statistical annotations should show 95% CI, N, and clustering level. Avoid p-value stars.
- When color roles, resolution, or layout are underspecified, confirm with user before finalizing.
