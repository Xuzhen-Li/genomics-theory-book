# FILE: fig61_2_supervised_ml_workflow.py
"""
Chapter 61, Figure 61.2: Workflow of supervised machine learning in population
genetics.

Schematic / illustrative diagram drawn from Chapter 61 concepts and cited
literature (refs 5, 39, 41, 42, 45, 81, 107, 115, 116, 117), not raw empirical
data.

Panel (a): Coalescent (msprime 1.0) or forward (SLiM 3, via stdpopsim)
simulations generating labelled genotype alignments or inferred ARG features
under known demographic, selective, recombination or introgression parameters.
Panel (b): Neural-network training, domain adaptation via a gradient reversal
layer (GRL) to address simulation misspecification, and application to
empirical population genomes.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.colors as mcolors
from matplotlib.text import Text

SEED = 20261126
MM = 1.0 / 25.4

# Exact STYLE_SPEC palette
BLUE = "#1F72AE"
BLUE_TXT = "#145382"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
GREY_TXT = "#6B6B6B"
GREY_DARK = "#4A4A4A"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLACK = "#1A1A1A"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"

plt.rcParams.update({
    "font.family": ["Liberation Sans", "DejaVu Sans"],
    "font.size": 7.0,
    "axes.titlesize": 8.0,
    "axes.labelsize": 8.0,
    "xtick.labelsize": 7.0,
    "ytick.labelsize": 7.0,
    "legend.fontsize": 6.5,
    "axes.linewidth": 0.5,
    "axes.grid": False,
    "svg.fonttype": "none",
    "savefig.dpi": 300,
})


def _rel_luminance(color):
    r, g, b = mcolors.to_rgb(color)
    channels = []
    for c in (r, g, b):
        if c <= 0.03928:
            channels.append(c / 12.92)
        else:
            channels.append(((c + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = channels
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _blend_over_white(rgba):
    r, g, b, a = rgba
    return (r * a + (1.0 - a), g * a + (1.0 - a), b * a + (1.0 - a))


def _contrast_ratio(fg, bg):
    l1 = _rel_luminance(fg)
    l2 = _rel_luminance(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _effective_bg_for_text(txt, renderer):
    bbox_patch = txt.get_bbox_patch()
    if bbox_patch is not None and bbox_patch.get_visible():
        fc = bbox_patch.get_facecolor()
        r, g, b, a = fc
        if a > 0.01:
            return _blend_over_white((r, g, b, a))

    ax = txt.axes
    if ax is not None:
        tb = txt.get_window_extent(renderer=renderer)
        cx = 0.5 * (tb.x0 + tb.x1)
        cy = 0.5 * (tb.y0 + tb.y1)
        best_z = -1e9
        best_bg = (1.0, 1.0, 1.0)
        for patch in ax.patches:
            if not patch.get_visible():
                continue
            fc = patch.get_facecolor()
            r, g, b, a = fc
            if a <= 0.01:
                continue
            if patch.get_zorder() >= txt.get_zorder():
                continue
            pb = patch.get_window_extent(renderer=renderer)
            if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
                if patch.get_zorder() >= best_z:
                    best_z = patch.get_zorder()
                    best_bg = _blend_over_white((r, g, b, a))
        return best_bg
    return (1.0, 1.0, 1.0)


def check_and_save(fig, path_noext):
    """Automated layout, font, WCAG contrast, bounds, frame, and overlap gate."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()

    errors = []
    visible_texts = []

    for txt in fig.findobj(match=Text):
        if not txt.get_visible():
            continue
        content = txt.get_text().strip()
        if not content:
            continue

        # 1. Minimum font size check (>= 6.0 pt)
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} pt < 6.0 pt: {content!r}")

        # 2. WCAG contrast ratio check (>= 4.5:1)
        fg = txt.get_color()
        bg = _effective_bg_for_text(txt, renderer)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            errors.append(f"Low WCAG contrast {cr:.2f} (<4.5) for {content!r} fg={fg} bg={bg}")

        # 3. Inside figure bounds with >= 2 px margin
        tb = txt.get_window_extent(renderer=renderer)
        margin = 2.0
        if tb.x0 < margin or tb.y0 < margin or tb.x1 > fig_w - margin or tb.y1 > fig_h - margin:
            errors.append(
                f"Text out of bounds ({tb.x0:.1f},{tb.y0:.1f},{tb.x1:.1f},{tb.y1:.1f}) "
                f"vs ({fig_w},{fig_h}): {content!r}"
            )

        # 4. Data-axes annotation must not cross axes frame
        ax = txt.axes
        if ax is not None and ax.axison and txt in ax.texts:
            ab = ax.get_window_extent(renderer=renderer)
            if tb.x0 < ab.x0 - 0.5 or tb.x1 > ab.x1 + 0.5 or tb.y0 < ab.y0 - 0.5 or tb.y1 > ab.y1 + 0.5:
                errors.append(f"Annotation crosses data axes frame: {content!r}")

        visible_texts.append((content, tb))

    # 5. Pairwise text bounding-box overlap check
    n_txt = len(visible_texts)
    for i in range(n_txt):
        c1, b1 = visible_texts[i]
        for j in range(i + 1, n_txt):
            c2, b2 = visible_texts[j]
            ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
            oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ox > 1.0 and oy > 1.0:
                errors.append(
                    f"Text overlap ({ox:.1f}x{oy:.1f} px): {c1!r} vs {c2!r}"
                )

    if errors:
        raise RuntimeError("Figure gate failed:\n  - " + "\n  - ".join(errors))

    outdir = os.path.dirname(path_noext)
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def _add_box(ax, x, y, w, h, fc, ec, lw=0.9, ls="-", r=1.8, zorder=2):
    patch = mpatches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.35,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _add_arrow(ax, x0, y0, x1, y1, color=GREY_DARK, lw=1.0, ls="-", rad=0.0, zorder=5):
    ax.annotate(
        "", xy=(x1, y1), xytext=(x0, y0),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.38,head_width=0.20",
            color=color, lw=lw, linestyle=ls,
            connectionstyle=f"arc3,rad={rad}",
        ),
        zorder=zorder,
    )


def _draw_mini_tree(ax, x_leaves, y_base, y_top, color, zorder=4):
    """Draw a compact 4-leaf schematic genealogy inside a feature card."""
    x0, x1, x2, x3 = x_leaves
    ym1 = y_base + 0.35 * (y_top - y_base)
    ym2 = y_base + 0.62 * (y_top - y_base)
    n01 = 0.5 * (x0 + x1)
    n23 = 0.5 * (x2 + x3)
    root = 0.5 * (n01 + n23)
    segs = (
        ((x0, x0), (y_base, ym1)),
        ((x1, x1), (y_base, ym1)),
        ((x0, x1), (ym1, ym1)),
        ((n01, n01), (ym1, y_top)),
        ((x2, x2), (y_base, ym2)),
        ((x3, x3), (y_base, ym2)),
        ((x2, x3), (ym2, ym2)),
        ((n23, n23), (ym2, y_top)),
        ((n01, n23), (y_top, y_top)),
    )
    for xs, ys in segs:
        ax.plot(xs, ys, color=color, lw=1.1, solid_capstyle="round", zorder=zorder)
    ax.scatter((root,), (y_top,), s=10, color=color, zorder=zorder + 1)


def build_figure(outdir):
    rng = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="white")

    # Panel letters and aligned titles
    fig.text(0.012, 0.930, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.036, 0.933, "Simulation & labelled feature generation",
             fontsize=8.0, fontweight="bold", color=BLACK, va="bottom")

    fig.text(0.502, 0.930, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.526, 0.933, "Training, domain adaptation & empirical inference",
             fontsize=8.0, fontweight="bold", color=BLACK, va="bottom")

    # =========================================================================
    # PANEL (a): Simulation -> labelled features
    # =========================================================================
    ax_a = fig.add_axes((0.020, 0.035, 0.465, 0.875))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    # Stage 1: Known evolutionary parameters
    _add_box(ax_a, 2.0, 79.0, 96.0, 18.0, BLUE_BG, BLUE, lw=1.0, zorder=2)
    ax_a.text(50.0, 93.2, r"Known evolutionary parameters  (labels $y$)",
              fontsize=6.7, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=4)

    param_pills = (
        (4.5, 21.5, "Demography"),
        (28.0, 20.5, "Selection"),
        (50.5, 24.5, "Recombination"),
        (77.0, 19.0, "Introgression"),
    )
    for px, pw, plbl in param_pills:
        _add_box(ax_a, px, 81.2, pw, 7.6, "white", BLUE, lw=0.65, r=1.2, zorder=3)
        ax_a.text(px + 0.5 * pw, 85.0, plbl, fontsize=6.0, color=BLACK,
                  ha="center", va="center", zorder=4)

    _add_arrow(ax_a, 50.0, 78.4, 50.0, 73.2, color=BLUE)

    # Stage 2: Coalescent & forward simulators
    _add_box(ax_a, 2.0, 58.0, 96.0, 14.5, GREY_BG, GREY_TXT, lw=0.9, zorder=2)
    ax_a.text(50.0, 68.5, "Coalescent & forward simulators",
              fontsize=6.7, fontweight="bold", color=BLACK, ha="center", va="center", zorder=4)
    ax_a.text(50.0, 62.0, "msprime 1.0  (coalescent)   |   SLiM 3  (forward)   |   stdpopsim",
              fontsize=6.1, color=GREY_DARK, ha="center", va="center", zorder=4)

    # Split arrows to dual input representations
    _add_arrow(ax_a, 30.0, 57.4, 25.0, 51.8, color=BLUE)
    _add_arrow(ax_a, 70.0, 57.4, 75.0, 51.8, color=GREEN_TXT)

    # Stage 3A (Left): Genotype alignment matrix
    _add_box(ax_a, 2.0, 21.5, 45.5, 29.5, "white", BLUE, lw=0.95, zorder=2)
    ax_a.text(24.75, 47.7, "Genotype alignment", fontsize=6.5, fontweight="bold",
              color=BLUE_TXT, ha="center", va="center", zorder=4)
    ax_a.text(24.75, 42.8, "CNNs / RNNs (e.g., ReLERNN)", fontsize=6.0,
              color=GREY_DARK, ha="center", va="center", zorder=4)

    # Render miniature genotype matrix (6 haplotypes x 12 segregating sites)
    gx0, gy0 = 7.2, 24.0
    gw, gh = 2.9, 2.55
    allele_mat = rng.choice((0, 1), size=(6, 12), p=(0.68, 0.32))
    row_order = np.argsort(allele_mat.sum(axis=1))
    allele_sorted = allele_mat[row_order]
    for r_idx in range(6):
        row_vals = allele_sorted[r_idx]
        for c_idx in range(12):
            val = row_vals[c_idx]
            fc = BLUE if val == 1 else GREY_LIGHT
            cell = mpatches.Rectangle(
                (gx0 + c_idx * gw, gy0 + r_idx * gh), gw - 0.35, gh - 0.35,
                facecolor=fc, edgecolor="white", linewidth=0.3, zorder=3,
            )
            ax_a.add_patch(cell)

    # Stage 3B (Right): Inferred ARG features
    _add_box(ax_a, 52.5, 21.5, 45.5, 29.5, "white", GREEN, lw=0.95, zorder=2)
    ax_a.text(75.25, 47.7, "Inferred ARG features", fontsize=6.5, fontweight="bold",
              color=GREEN_TXT, ha="center", va="center", zorder=4)
    ax_a.text(75.25, 42.8, "Tree-based RNNs (e.g., SIA)", fontsize=6.0,
              color=GREY_DARK, ha="center", va="center", zorder=4)

    # Two miniature local trees separated by a dashed recombination line
    _draw_mini_tree(ax_a, (57.0, 61.5, 66.0, 70.5), 25.5, 38.0, GREEN_TXT, zorder=4)
    ax_a.plot((75.2, 75.2), (24.5, 39.0), color=RED, lw=0.8, ls="--", zorder=3)
    _draw_mini_tree(ax_a, (79.5, 84.0, 88.5, 93.0), 25.5, 38.0, BLUE, zorder=4)
    ax_a.plot((56.0, 94.0), (24.2, 24.2), color=GREY_BAND, lw=0.9, zorder=3)

    # Merge arrows to Stage 4
    _add_arrow(ax_a, 25.0, 21.0, 35.0, 15.6, color=GREEN_TXT)
    _add_arrow(ax_a, 75.0, 21.0, 65.0, 15.6, color=GREEN_TXT)

    # Stage 4: Labelled simulated dataset
    _add_box(ax_a, 6.0, 2.0, 88.0, 12.8, GREEN_BG, GREEN, lw=1.0, zorder=2)
    ax_a.text(50.0, 10.7, "Labelled simulated training set",
              fontsize=6.7, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)
    ax_a.text(50.0, 5.4, r"Paired inputs & known labels $(X_{\mathrm{sim}},\, y_{\mathrm{true}})$",
              fontsize=6.2, color=BLACK, ha="center", va="center", zorder=4)

    # =========================================================================
    # PANEL (b): Training, domain adaptation & empirical inference
    # =========================================================================
    ax_b = fig.add_axes((0.508, 0.035, 0.476, 0.875))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    # Top row: Simulated features vs Empirical genomes + misspecification callout
    _add_box(ax_b, 1.5, 79.0, 32.5, 18.0, BLUE_BG, BLUE, lw=1.0, zorder=2)
    ax_b.text(17.75, 91.8, "Simulated data", fontsize=6.6, fontweight="bold",
              color=BLUE_TXT, ha="center", va="center", zorder=4)
    ax_b.text(17.75, 84.0, "Labelled\n" + r"$(X_{\mathrm{sim}},\, y_{\mathrm{true}})$",
              fontsize=6.1, color=BLACK, ha="center", va="center", linespacing=1.22, zorder=4)

    _add_box(ax_b, 66.0, 79.0, 32.5, 18.0, ORANGE_BG, ORANGE, lw=1.0, zorder=2)
    ax_b.text(82.25, 91.8, "Empirical genomes", fontsize=6.6, fontweight="bold",
              color=ORANGE_TXT, ha="center", va="center", zorder=4)
    ax_b.text(82.25, 84.0, r"Unlabelled $X_{\mathrm{emp}}$" + "\n(1000 Genomes)",
              fontsize=6.1, color=BLACK, ha="center", va="center", linespacing=1.22, zorder=4)

    # Misspecification warning pill in center gap with subtle dashed connectors
    ax_b.plot((34.6, 37.2), (88.0, 88.0), color=RED, lw=0.9, ls=":", zorder=2)
    ax_b.plot((62.8, 65.4), (88.0, 88.0), color=RED, lw=0.9, ls=":", zorder=2)
    _add_box(ax_b, 37.6, 82.0, 24.8, 12.0, RED_BG, RED, lw=0.85, ls="--", r=1.4, zorder=3)
    ax_b.text(50.0, 88.0, "Simulation\nmisspecification", fontsize=6.0, fontweight="bold",
              color=RED_TXT, ha="center", va="center", linespacing=1.15, zorder=4)

    # Converging arrows to Shared Feature Extractor
    _add_arrow(ax_b, 17.75, 78.4, 34.0, 71.2, color=BLUE)
    _add_arrow(ax_b, 82.25, 78.4, 66.0, 71.2, color=ORANGE_TXT)

    # Shared neural feature extractor
    _add_box(ax_b, 10.5, 56.8, 79.0, 13.8, GREY_BG, PURPLE, lw=1.25, zorder=2)
    ax_b.text(50.0, 66.4, "Shared neural feature extractor",
              fontsize=6.8, fontweight="bold", color=PURPLE, ha="center", va="center", zorder=4)
    ax_b.text(50.0, 60.6, "CNN / RNN / LSTM layers learn aligned latent features",
              fontsize=6.1, color=BLACK, ha="center", va="center", zorder=4)

    # Left branch: Supervised task head -> Empirical inference
    _add_arrow(ax_b, 26.0, 56.2, 24.0, 49.8, color=GREEN_TXT)
    _add_box(ax_b, 1.5, 34.8, 45.0, 14.3, GREEN_BG, GREEN, lw=1.0, zorder=2)
    ax_b.text(24.0, 45.2, "Evolutionary predictor", fontsize=6.6, fontweight="bold",
              color=GREEN_TXT, ha="center", va="center", zorder=4)
    ax_b.text(24.0, 39.0, r"Supervised loss on $y_{\mathrm{true}}$", fontsize=6.1,
              color=BLACK, ha="center", va="center", zorder=4)

    _add_arrow(ax_b, 24.0, 34.2, 24.0, 28.4, color=GREEN_TXT)
    _add_box(ax_b, 1.5, 13.2, 45.0, 14.5, "white", GREEN, lw=1.05, zorder=2)
    ax_b.text(24.0, 24.0, "Empirical inference", fontsize=6.6, fontweight="bold",
              color=GREEN_TXT, ha="center", va="center", zorder=4)
    ax_b.text(24.0, 17.6, "Sweeps, recombination $r$,\nadaptive introgression", fontsize=6.0,
              color=BLACK, ha="center", va="center", linespacing=1.18, zorder=4)

    # Right branch: Gradient reversal layer -> Domain classifier
    _add_arrow(ax_b, 74.0, 56.2, 76.0, 49.8, color=RED_TXT)
    _add_box(ax_b, 53.5, 34.8, 45.0, 14.3, RED_BG, RED, lw=1.0, ls="--", zorder=2)
    ax_b.text(76.0, 45.2, "Gradient reversal layer", fontsize=6.5, fontweight="bold",
              color=RED_TXT, ha="center", va="center", zorder=4)
    ax_b.text(76.0, 39.0, r"Flips gradient ($-\lambda$) in backprop", fontsize=6.0,
              color=BLACK, ha="center", va="center", zorder=4)

    _add_arrow(ax_b, 76.0, 34.2, 76.0, 28.4, color=ORANGE_TXT)
    _add_box(ax_b, 53.5, 13.2, 45.0, 14.5, ORANGE_BG, ORANGE, lw=1.0, zorder=2)
    ax_b.text(76.0, 24.0, "Domain classifier", fontsize=6.6, fontweight="bold",
              color=ORANGE_TXT, ha="center", va="center", zorder=4)
    ax_b.text(76.0, 17.6, "Simulated vs empirical?\n(aligns feature distributions)", fontsize=6.0,
              color=BLACK, ha="center", va="center", linespacing=1.18, zorder=4)

    # Subtle curved red feedback arrow from GRL back up to Shared Feature Extractor
    _add_arrow(ax_b, 92.2, 49.6, 90.0, 63.5, color=RED_TXT, lw=0.95, ls="--", rad=0.20, zorder=5)

    # Bottom summary banner with comfortable horizontal inner padding
    _add_box(ax_b, 1.5, 1.8, 97.0, 8.2, GREY_BG, GREY_BAND, lw=0.7, r=1.4, zorder=2)
    ax_b.text(50.0, 5.9, "Domain adaptation (dadaSIA, ReLERNN) reduces misspecification bias",
              fontsize=6.1, color=BLACK, ha="center", va="center", zorder=4)

    out_path = os.path.join(outdir, "fig61_2_supervised_ml_workflow")
    check_and_save(fig, out_path)


if __name__ == "__main__":
    idx_arg = 1
    out_dir = sys.argv[idx_arg] if len(sys.argv) > 1 else "."
    os.makedirs(out_dir, exist_ok=True)
    build_figure(out_dir)