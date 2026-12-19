# FILE: fig45_2_niche_construction_inheritance.py
"""Figure 45.2: Reciprocal causation in niche construction and ecological inheritance.

Conceptual schematic drawn for the Genomics Theory Book from Chapter 45
concepts and cited literature (refs. 37, 38, 40, 42, 48); not raw empirical data.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.colors as mcolors

MM = 1.0 / 25.4
SEED = 20261126

BLUE = "#1F72AE"
BLUE_DARK = "#15517C"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
PURPLE_DARK = "#3F3C73"
GREY_TXT = "#6B6B6B"
GREY_DARK = "#4A4A4A"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"
PURPLE_BG = "#EFEFF7"
INK = "#1A1A1A"

matplotlib.rcParams.update({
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


def _blend_over_white(rgba):
    r, g, b, a = rgba
    return (a * r + (1.0 - a), a * g + (1.0 - a), a * b + (1.0 - a))


def _rel_luminance(rgb):
    r, g, b = rgb
    lin = []
    for c in (r, g, b):
        lin.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = lin
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _wcag_ratio(fg_rgb, bg_rgb):
    l1 = _rel_luminance(fg_rgb)
    l2 = _rel_luminance(bg_rgb)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _containing_patch(text_obj, renderer):
    ax = text_obj.axes
    if ax is None:
        return None
    tb = text_obj.get_window_extent(renderer)
    cx = 0.5 * (tb.x0 + tb.x1)
    cy = 0.5 * (tb.y0 + tb.y1)
    best_z = -1e9
    best_patch = None
    for patch in ax.patches:
        if not patch.get_visible():
            continue
        if isinstance(patch, mpatches.FancyArrowPatch):
            continue
        fc = patch.get_facecolor()
        if fc is None:
            continue
        r, g, b, a = mcolors.to_rgba(fc)
        if a <= 0.01:
            continue
        pb = patch.get_window_extent(renderer)
        if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
            z = patch.get_zorder()
            if z >= best_z:
                best_z = z
                best_patch = patch
    return best_patch


def _effective_bg_rgb(text_obj, renderer):
    bp = text_obj.get_bbox_patch()
    if bp is not None and bp.get_visible():
        fc = bp.get_facecolor()
        if fc is not None:
            r, g, b, a = mcolors.to_rgba(fc)
            if a > 0.01:
                return _blend_over_white((r, g, b, a))

    patch = _containing_patch(text_obj, renderer)
    if patch is not None:
        r, g, b, a = mcolors.to_rgba(patch.get_facecolor())
        return _blend_over_white((r, g, b, a))

    return (1.0, 1.0, 1.0)


def check_and_save(fig, path_noext):
    """Validate typography, contrast, bounds, card fit, frame clearance, and overlaps; save PNG & SVG."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.get_window_extent(renderer)
    errors = []

    visible_texts = []
    for t in fig.findobj(matplotlib.text.Text):
        if not t.get_visible():
            continue
        txt = t.get_text().strip()
        if not txt:
            continue
        tb = t.get_window_extent(renderer)
        if tb.width <= 0.0 or tb.height <= 0.0:
            continue
        visible_texts.append((t, txt, tb))

        fs = t.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size < 6.0 pt ({fs:.2f} pt): {txt!r}")

        fg_rgb = mcolors.to_rgb(t.get_color())
        bg_rgb = _effective_bg_rgb(t, renderer)
        ratio = _wcag_ratio(fg_rgb, bg_rgb)
        if ratio < 4.5:
            errors.append(f"WCAG contrast {ratio:.2f} < 4.5 for {txt!r}")

        if (
            tb.x0 < fig_bbox.x0 + 2.0
            or tb.y0 < fig_bbox.y0 + 2.0
            or tb.x1 > fig_bbox.x1 - 2.0
            or tb.y1 > fig_bbox.y1 - 2.0
        ):
            errors.append(f"Text outside figure margin (2 px): {txt!r}")

        patch = _containing_patch(t, renderer)
        if patch is not None and isinstance(patch, mpatches.FancyBboxPatch):
            pb = patch.get_window_extent(renderer)
            if (
                tb.x0 < pb.x0 + 2.0
                or tb.x1 > pb.x1 - 2.0
                or tb.y0 < pb.y0 + 1.5
                or tb.y1 > pb.y1 - 1.5
            ):
                errors.append(f"Text overflows card bounds: {txt!r}")

    ax_boxes = [(ax, ax.get_window_extent(renderer)) for ax in fig.axes]

    for ax, ax_bbox in ax_boxes:
        if not ax.axison:
            continue
        for t in ax.texts:
            if not t.get_visible() or not t.get_text().strip():
                continue
            tb = t.get_window_extent(renderer)
            if (
                tb.x0 < ax_bbox.x0 - 0.5
                or tb.y0 < ax_bbox.y0 - 0.5
                or tb.x1 > ax_bbox.x1 + 0.5
                or tb.y1 > ax_bbox.y1 + 0.5
            ):
                errors.append(f"Annotation crosses data axes frame: {t.get_text().strip()!r}")

    n_txt = len(visible_texts)
    for i in range(n_txt):
        ti, txti, bi = visible_texts[i]
        for j in range(i + 1, n_txt):
            tj, txtj, bj = visible_texts[j]
            ix0 = max(bi.x0, bj.x0)
            iy0 = max(bi.y0, bj.y0)
            ix1 = min(bi.x1, bj.x1)
            iy1 = min(bi.y1, bj.y1)
            if ix1 - ix0 > 1.0 and iy1 - iy0 > 1.0:
                errors.append(f"Overlapping texts: {txti!r} vs {txtj!r}")

    if errors:
        raise RuntimeError("check_and_save gate failed:\n  - " + "\n  - ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def _draw_card(ax, x, y, w, h, fc, ec, lw=0.9, ls="-", radius=0.22, zorder=2):
    patch = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _draw_arrow(ax, start, end, color, lw=1.15, ls="-", style="-|>", rad=0.0, ms=8.5, zorder=4):
    arr = mpatches.FancyArrowPatch(
        start,
        end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle=style,
        color=color,
        linewidth=lw,
        linestyle=ls,
        mutation_scale=ms,
        zorder=zorder,
    )
    ax.add_patch(arr)
    return arr


def build_figure():
    _ = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor="white")

    # Two balanced schematic panels with explicit coordinates
    ax_a = fig.add_axes((0.016, 0.032, 0.468, 0.860))
    ax_b = fig.add_axes((0.516, 0.032, 0.468, 0.860))

    fig.text(0.012, 0.918, "a", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    fig.text(0.038, 0.922, "Reciprocal causation & ecological inheritance", fontsize=8.0, fontweight="bold", va="bottom", color=INK)

    fig.text(0.512, 0.918, "b", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    fig.text(0.538, 0.922, "Operational framework & causal pathways", fontsize=8.0, fontweight="bold", va="bottom", color=INK)

    # ------------------------------------------------------------------
    # Panel a: Reciprocal causation & ecological inheritance across generations
    # ------------------------------------------------------------------
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 10.0)
    ax_a.axis("off")

    # Track header label (top)
    ax_a.text(5.0, 9.68, "Genetic inheritance across generations", fontsize=6.4, fontweight="bold", color=BLUE_DARK, ha="center", va="center")

    # Top row: Organisms / Generations (wider cards for clean internal padding)
    box_w = 2.82
    box_h = 1.98
    y_top = 7.22
    x1, x2, x3 = 0.12, 3.59, 7.06

    _draw_card(ax_a, x1, y_top, box_w, box_h, BLUE_BG, BLUE, lw=0.95)
    ax_a.text(x1 + 0.5 * box_w, y_top + 1.46, "Generation t", fontsize=6.5, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=5)
    ax_a.text(x1 + 0.5 * box_w, y_top + 0.64, "Organisms &\nheritable traits", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    _draw_card(ax_a, x2, y_top, box_w, box_h, BLUE_BG, BLUE, lw=0.95)
    ax_a.text(x2 + 0.5 * box_w, y_top + 1.46, "Generation t + 1", fontsize=6.5, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=5)
    ax_a.text(x2 + 0.5 * box_w, y_top + 0.64, "Altered allele\nfrequencies", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    _draw_card(ax_a, x3, y_top, box_w, box_h, BLUE_BG, BLUE, lw=0.95)
    ax_a.text(x3 + 0.5 * box_w, y_top + 1.46, "Generation t + 2", fontsize=6.5, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=5)
    ax_a.text(x3 + 0.5 * box_w, y_top + 0.64, "Posthumous\nselection", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    # Horizontal genetic inheritance arrows
    _draw_arrow(ax_a, (x1 + box_w + 0.06, y_top + 0.99), (x2 - 0.06, y_top + 0.99), BLUE, lw=1.2)
    _draw_arrow(ax_a, (x2 + box_w + 0.06, y_top + 0.99), (x3 - 0.06, y_top + 0.99), BLUE, lw=1.2)

    # Bottom row: Local Environment & Ecological Legacies
    y_bot = 2.70
    _draw_card(ax_a, x1, y_bot, box_w, box_h, ORANGE_BG, ORANGE, lw=0.95)
    ax_a.text(x1 + 0.5 * box_w, y_bot + 1.46, "Environment E(t)", fontsize=6.35, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    ax_a.text(x1 + 0.5 * box_w, y_bot + 0.64, "Local biotic &\nabiotic state", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    _draw_card(ax_a, x2, y_bot, box_w, box_h, ORANGE_BG, ORANGE, lw=0.95)
    ax_a.text(x2 + 0.5 * box_w, y_bot + 1.46, "Modified E(t+1)", fontsize=6.35, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    ax_a.text(x2 + 0.5 * box_w, y_bot + 0.64, "Modified habitat\n& resources", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    _draw_card(ax_a, x3, y_bot, box_w, box_h, GREEN_BG, GREEN, lw=1.05, ls="--")
    ax_a.text(x3 + 0.5 * box_w, y_bot + 1.46, "Legacy E(t+2)", fontsize=6.35, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)
    ax_a.text(x3 + 0.5 * box_w, y_bot + 0.64, "Abiotic legacy\noutlives engineer", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    # Horizontal ecological inheritance arrows
    _draw_arrow(ax_a, (x1 + box_w + 0.06, y_bot + 0.99), (x2 - 0.06, y_bot + 0.99), ORANGE, lw=1.2)
    _draw_arrow(ax_a, (x2 + box_w + 0.06, y_bot + 0.99), (x3 - 0.06, y_bot + 0.99), GREEN, lw=1.2, ls="--")

    # Ecological inheritance label below environment row
    ax_a.text(5.0, 2.15, "Ecological inheritance & abiotic persistence", fontsize=6.25, fontweight="bold", color=ORANGE_TXT, ha="center", va="center")

    # Reciprocal arrows between top & bottom rows (shifted cleanly right of left-side key)
    _draw_arrow(ax_a, (2.78, y_top - 0.08), (4.35, y_bot + box_h + 0.08), ORANGE, lw=1.3)
    _draw_arrow(ax_a, (6.25, y_top - 0.08), (7.82, y_bot + box_h + 0.08), ORANGE, lw=1.3)

    _draw_arrow(ax_a, (5.05, y_bot + box_h + 0.08), (5.05, y_top - 0.08), BLUE, lw=1.3)
    _draw_arrow(ax_a, (8.52, y_bot + box_h + 0.08), (8.52, y_top - 0.08), BLUE, lw=1.3)

    # Clean compact key in the wide-open left space of the reciprocal band (zero arrow crossing)
    _draw_arrow(ax_a, (0.20, 6.56), (0.72, 6.18), ORANGE, lw=1.3, ms=7.2)
    ax_a.text(0.84, 6.38, "Niche\nconstruction", fontsize=6.05, fontweight="bold", color=ORANGE_TXT, ha="left", va="center")

    _draw_arrow(ax_a, (0.46, 5.02), (0.46, 5.66), BLUE, lw=1.3, ms=7.2)
    ax_a.text(0.84, 5.32, "Altered\nselection", fontsize=6.05, fontweight="bold", color=BLUE_DARK, ha="left", va="center")

    # Bottom summary strip (exact chapter model predictions, spacious card)
    _draw_card(ax_a, 0.12, 0.18, 9.76, 1.48, GREY_BG, GREY_BAND, lw=0.85, radius=0.18)
    ax_a.text(
        5.0, 0.92,
        "Model outcomes: shifts allele fixation & polymorphism;\nreduces selection-response variance; parallel coevolution",
        fontsize=6.05, color=INK, ha="center", va="center", zorder=5,
    )

    # ------------------------------------------------------------------
    # Panel b: Selective vs developmental niche construction in an operational framework
    # ------------------------------------------------------------------
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 10.0)
    ax_b.axis("off")

    # Tier 1: Experimental manipulation
    _draw_card(ax_b, 0.15, 8.02, 9.70, 1.74, ORANGE_BG, ORANGE, lw=0.95)
    ax_b.text(5.0, 9.25, "1. Manipulate organism-mediated change", fontsize=6.6, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    ax_b.text(5.0, 8.52, "Alter or remove local abiotic/biotic legacies\n& track environmental persistence", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    # Branching arrows Tier 1 -> Tier 2
    _draw_arrow(ax_b, (2.52, 7.95), (2.52, 7.22), BLUE, lw=1.2)
    _draw_arrow(ax_b, (7.48, 7.95), (7.48, 7.22), GREEN, lw=1.2)

    # Tier 2: Side-by-side selective vs developmental niche construction
    _draw_card(ax_b, 0.15, 4.65, 4.55, 2.50, BLUE_BG, BLUE, lw=0.95)
    ax_b.text(2.425, 6.60, "Selective niche\nconstruction", fontsize=6.5, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=5)
    ax_b.text(2.425, 5.40, "Modified environment\nalters fitness gradients\n& selection pressures", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    _draw_card(ax_b, 5.30, 4.65, 4.55, 2.50, GREEN_BG, GREEN, lw=0.95)
    ax_b.text(7.575, 6.60, "Developmental niche\nconstruction", fontsize=6.5, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)
    ax_b.text(7.575, 5.40, "Modified environment\nshapes ontogeny &\nexpressed variation", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    # Coupling connector between selective & developmental cards
    _draw_arrow(ax_b, (4.74, 5.90), (5.26, 5.90), PURPLE, lw=1.05, style="<|-|>", ms=6.5)

    # Converging arrows Tier 2 -> Tier 3
    _draw_arrow(ax_b, (2.52, 4.58), (2.52, 3.94), PURPLE, lw=1.2)
    _draw_arrow(ax_b, (7.48, 4.58), (7.48, 3.94), PURPLE, lw=1.2)

    # Tier 3: Measurement & causal test
    _draw_card(ax_b, 0.15, 2.26, 9.70, 1.62, PURPLE_BG, PURPLE, lw=0.95)
    ax_b.text(5.0, 3.42, "2. Measure selection & phenotype expression", fontsize=6.5, fontweight="bold", color=PURPLE_DARK, ha="center", va="center", zorder=5)
    ax_b.text(5.0, 2.74, "Test causal independence among variation,\nfitness & inheritance across treatments", fontsize=6.05, color=INK, ha="center", va="center", zorder=5)

    # Clear shafted arrow Tier 3 -> Tier 4
    _draw_arrow(ax_b, (5.0, 2.19), (5.0, 1.66), GREY_DARK, lw=1.2)

    # Tier 4: Multi-generation evolutionary response (generous padding)
    _draw_card(ax_b, 0.15, 0.16, 9.70, 1.45, GREY_BG, GREY_DARK, lw=0.9)
    ax_b.text(5.0, 1.18, "3. Quantify evolutionary response", fontsize=6.5, fontweight="bold", color=INK, ha="center", va="center", zorder=5)
    ax_b.text(5.0, 0.56, "Pair replicated multi-generation manipulations\nwith targeted comparative field studies", fontsize=6.05, color=GREY_DARK, ha="center", va="center", zorder=5)

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_path = os.path.join(outdir, "fig45_2_niche_construction_inheritance")
    check_and_save(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    main()