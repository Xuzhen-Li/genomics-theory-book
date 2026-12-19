# FILE: fig47_4_trained_immunity.py
"""Figure 47.4: Trained immunity: peripheral and central reprogramming and intracellular mechanisms.

Schematic drawn for this book from chapter concepts and cited literature
(Refs. 3, 97, 98, 150, 151, 152, 153, 154, 155, 156, 157, 160; not raw empirical data).
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import colors as mcolors
from matplotlib.patches import (
    Circle,
    Ellipse,
    FancyArrowPatch,
    FancyBboxPatch,
)

SEED = 20261126
MM = 1.0 / 25.4

# House colour palette
BLUE = "#1F72AE"
BLUE_DARK = "#155382"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
PURPLE_BG = "#ECEBF6"
GREY_TXT = "#6B6B6B"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"
TEXT_DARK = "#1A1A1A"
WHITE = "#FFFFFF"


def _cite(*nums):
    """Build bracketed numeric citation string without numeric bracket literals."""
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_luminance(rgb):
    r, g, b = rgb
    vals = []
    for ch in (r, g, b):
        if ch <= 0.03928:
            vals.append(ch / 12.92)
        else:
            vals.append(((ch + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = vals
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _contrast_ratio(rgb1, rgb2):
    l1 = _rel_luminance(rgb1)
    l2 = _rel_luminance(rgb2)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _blend_over_white(rgba):
    r, g, b, a = rgba
    return (r * a + (1.0 - a), g * a + (1.0 - a), b * a + (1.0 - a))


def _effective_bg_rgb(txt):
    """Determine effective background RGB under a text artist (bbox, patch, or white)."""
    bb_patch = txt.get_bbox_patch()
    if bb_patch is not None:
        fc = mcolors.to_rgba(bb_patch.get_facecolor())
        r, g, b, a = fc
        if a > 0.05:
            return _blend_over_white((r, g, b, a))
    ax = txt.axes
    if ax is not None:
        fig = ax.figure
        renderer = fig.canvas.get_renderer()
        tb = txt.get_window_extent(renderer=renderer)
        cx = 0.5 * (tb.x0 + tb.x1)
        cy = 0.5 * (tb.y0 + tb.y1)
        best_z = -1e9
        best_rgb = None
        for p in ax.patches:
            if not p.get_visible() or isinstance(p, FancyArrowPatch):
                continue
            fc = mcolors.to_rgba(p.get_facecolor())
            r, g, b, a = fc
            if a <= 0.05:
                continue
            pb = p.get_window_extent(renderer=renderer)
            if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
                z = p.get_zorder()
                if z >= best_z:
                    best_z = z
                    best_rgb = _blend_over_white((r, g, b, a))
        if best_rgb is not None:
            return best_rgb
        ax_fc = mcolors.to_rgba(ax.get_facecolor())
        r, g, b, a = ax_fc
        if a > 0.05:
            return _blend_over_white((r, g, b, a))
    return (1.0, 1.0, 1.0)


def check_and_save(fig, path_noext):
    """Run automated typography, WCAG contrast, bounds, overlap, and export checks."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.bbox
    margin_px = 2.0
    errors = []

    texts = []
    for t in fig.texts:
        if t.get_visible() and t.get_text().strip():
            texts.append(t)
    for ax in fig.axes:
        for t in ax.texts:
            if t.get_visible() and t.get_text().strip():
                texts.append(t)
        if ax.axison:
            for t in (ax.title, ax.xaxis.label, ax.yaxis.label):
                if t.get_visible() and t.get_text().strip():
                    texts.append(t)
            for t in list(ax.get_xticklabels()) + list(ax.get_yticklabels()):
                if t.get_visible() and t.get_text().strip():
                    texts.append(t)
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for t in leg.get_texts():
                if t.get_visible() and t.get_text().strip():
                    texts.append(t)

    placed_boxes = []
    for t in texts:
        content = t.get_text().strip().replace("\n", " / ")
        fs = t.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0 pt: {content!r}")

        fg_rgb = mcolors.to_rgb(t.get_color())
        bg_rgb = _effective_bg_rgb(t)
        cr = _contrast_ratio(fg_rgb, bg_rgb)
        if cr < 4.5:
            errors.append(f"WCAG contrast {cr:.2f} < 4.5:1 on bg for {content!r}")

        tb = t.get_window_extent(renderer=renderer)
        if (
            tb.x0 < fig_bbox.x0 + margin_px
            or tb.x1 > fig_bbox.x1 - margin_px
            or tb.y0 < fig_bbox.y0 + margin_px
            or tb.y1 > fig_bbox.y1 - margin_px
        ):
            errors.append(
                f"Text outside figure margin ({margin_px} px): {content!r} "
                f"box=({tb.x0:.1f},{tb.y0:.1f},{tb.x1:.1f},{tb.y1:.1f}) "
                f"fig=({fig_bbox.x0:.1f},{fig_bbox.y0:.1f},{fig_bbox.x1:.1f},{fig_bbox.y1:.1f})"
            )

        ax = t.axes
        if ax is not None and ax.axison and t in ax.texts:
            ab = ax.get_window_extent(renderer=renderer)
            if tb.x0 < ab.x0 or tb.x1 > ab.x1 or tb.y0 < ab.y0 or tb.y1 > ab.y1:
                errors.append(f"Annotation crosses data axes frame: {content!r}")

        placed_boxes.append((content, tb))

    n_boxes = len(placed_boxes)
    for i in range(n_boxes):
        c1, b1 = placed_boxes[i]
        for j in range(i + 1, n_boxes):
            c2, b2 = placed_boxes[j]
            ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
            oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ox > 1.5 and oy > 1.5:
                errors.append(
                    f"Text overlap ({ox:.1f}x{oy:.1f} px): {c1!r} <-> {c2!r}"
                )

    if errors:
        raise RuntimeError(
            "Layout/style gate failed:\n  - " + "\n  - ".join(errors)
        )

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def _draw_rbox(ax, x, y, w, h, fc, ec, lw=0.85, rad=0.14, ls="-", zorder=3):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.0,rounding_size={rad}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _draw_arrow(ax, p0, p1, color="#3A3A3A", lw=1.0, rad=0.0, style="-|>", ms=7.0, ls="-", zorder=5):
    arr = FancyArrowPatch(
        p0,
        p1,
        arrowstyle=style,
        mutation_scale=ms,
        color=color,
        linewidth=lw,
        linestyle=ls,
        connectionstyle=f"arc3,rad={rad}",
        zorder=zorder,
    )
    ax.add_patch(arr)
    return arr


def _draw_tbar(ax, x0, y0, x1, y1, color=RED_TXT, lw=1.15, bar_half=0.16, zorder=5):
    """Draw a flat inhibition arrow (T-bar) horizontally from (x0, y0) to (x1, y1)."""
    ax.plot((x0, x1), (y0, y1), color=color, linewidth=lw, zorder=zorder)
    ax.plot((x1, x1), (y1 - bar_half, y1 + bar_half), color=color, linewidth=lw + 0.25, zorder=zorder)


def build_figure():
    plt.rcParams.update(
        {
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
            "mathtext.fontset": "custom",
            "mathtext.rm": "Liberation Sans",
            "mathtext.it": "Liberation Sans:italic",
            "mathtext.bf": "Liberation Sans:bold",
        }
    )

    fig = plt.figure(figsize=(160.0 * MM, 88.0 * MM), facecolor=WHITE)

    # Panel letters & titles
    fig.text(0.014, 0.924, "a", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK)
    fig.text(
        0.042, 0.926, "Peripheral & central trained immunity",
        fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK,
    )
    fig.text(0.508, 0.924, "b", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK)
    fig.text(
        0.536, 0.926, "Metabolic & epigenetic reprogramming pathways",
        fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK,
    )

    # Subtle centre separator line
    sep_ax = fig.add_axes((0.496, 0.04, 0.004, 0.86))
    sep_ax.axis("off")
    sep_ax.plot((0.5, 0.5), (0.0, 1.0), color="#DCDCDC", linewidth=0.7)

    # =========================================================================
    # PANEL (a): Peripheral & central trained immunity vs classical memory
    # =========================================================================
    ax_a = fig.add_axes((0.020, 0.030, 0.464, 0.878))
    ax_a.set_xlim((0.0, 10.0))
    ax_a.set_ylim((0.0, 10.0))
    ax_a.axis("off")

    # Top primary innate stimulus banner
    _draw_rbox(ax_a, 0.15, 8.86, 9.70, 0.98, ORANGE_BG, ORANGE, lw=0.95, rad=0.16, zorder=2)
    ax_a.text(
        5.00, 9.52, "Primary innate trigger: BCG vaccination or β-glucan " + _cite(3, 97, 150),
        fontsize=6.3, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6,
    )
    ax_a.text(
        5.00, 9.08, "Long-term epigenetic and metabolic reprogramming of innate cells",
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    # Bifurcating arrows to Peripheral (left) and Central (right) arms
    _draw_arrow(ax_a, (3.15, 8.84), (2.30, 8.32), color=BLUE_DARK, lw=1.1, rad=0.10, ms=7.0, zorder=5)
    _draw_arrow(ax_a, (6.80, 8.84), (7.28, 8.32), color=PURPLE, lw=1.1, rad=-0.10, ms=7.0, zorder=5)

    # Left arm: Peripheral innate cells
    _draw_rbox(ax_a, 0.15, 4.62, 4.30, 3.66, "#F5F8FC", BLUE, lw=0.85, rad=0.16, zorder=2)
    ax_a.text(
        2.30, 7.96, "Peripheral route " + _cite(3, 156),
        fontsize=6.3, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=6,
    )
    cell_specs = (
        (1.06, 7.28, BLUE_BG, BLUE_DARK),
        (2.30, 7.28, GREEN_BG, GREEN_TXT),
        (3.54, 7.28, PURPLE_BG, PURPLE),
    )
    for cx, cy, cfc, cec in cell_specs:
        ax_a.add_patch(Circle((cx, cy), 0.27, facecolor=cfc, edgecolor=cec, linewidth=0.9, zorder=3))
        ax_a.add_patch(Ellipse((cx - 0.04, cy), 0.21, 0.14, angle=20.0, facecolor=WHITE, edgecolor=cec, linewidth=0.7, zorder=4))
    ax_a.text(
        2.30, 6.62, "Monocytes, macrophages\n& NK cells (short-lived " + _cite(154) + ")",
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )
    _draw_rbox(ax_a, 0.29, 4.78, 4.02, 1.38, WHITE, "#C2D3E6", lw=0.7, rad=0.10, zorder=3)
    ax_a.text(
        2.30, 5.47,
        "Human BCG vs yellow fever:\nprotected; reduced viraemia\n& IL-1β↑ " + _cite(156),
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    # Right arm: Bone-marrow progenitors (central trained immunity)
    _draw_rbox(ax_a, 4.65, 4.62, 5.20, 3.66, PURPLE_BG, PURPLE, lw=0.85, rad=0.16, zorder=2)
    ax_a.text(
        7.25, 7.96, "Central (bone marrow) " + _cite(150),
        fontsize=6.3, fontweight="bold", color=PURPLE, ha="center", va="center", zorder=6,
    )
    _draw_rbox(ax_a, 4.79, 6.22, 4.92, 1.38, WHITE, "#C6C3DF", lw=0.7, rad=0.10, zorder=3)
    ax_a.text(
        7.25, 6.91,
        "Mice: β-glucan expands myeloid\nprogenitors (IL-1β, GM-CSF) " + _cite(154) + ";\nBCG HSCs vs $\\it{M.\\ tuberculosis}$ " + _cite(155),
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )
    _draw_rbox(ax_a, 4.79, 4.78, 4.92, 1.28, WHITE, "#C6C3DF", lw=0.7, rad=0.10, zorder=3)
    ax_a.text(
        7.25, 5.42,
        "Humans: BCG reprograms via\nHNF1a / HNF1b \u2192 activated\nCD14$^{+}$ monocytes at 3 mo " + _cite(151),
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    # Arrows converging into enhanced secondary responsiveness
    _draw_arrow(ax_a, (2.30, 4.60), (3.44, 4.14), color=GREEN_TXT, lw=1.1, rad=0.08, ms=7.0, zorder=5)
    _draw_arrow(ax_a, (7.25, 4.60), (6.50, 4.14), color=GREEN_TXT, lw=1.1, rad=-0.08, ms=7.0, zorder=5)

    # Outcome & trade-off band
    _draw_rbox(ax_a, 0.15, 2.38, 9.70, 1.72, GREEN_BG, GREEN, lw=0.9, rad=0.16, zorder=2)
    ax_a.text(
        5.00, 3.74, "Enhanced responsiveness to secondary triggers " + _cite(3, 97, 150),
        fontsize=6.3, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6,
    )
    ax_a.text(
        5.00, 2.94,
        "Trade-off: excessive training may contribute to\nchronic inflammation or allograft rejection " + _cite(150, 153),
        fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=6,
    )

    # Bottom contrast strip: Trained immunity vs Classical T- and B-cell memory
    _draw_rbox(ax_a, 0.15, 0.20, 4.50, 1.92, "#F5F8FC", BLUE, lw=0.85, rad=0.14, zorder=2)
    ax_a.text(
        2.40, 1.78, "Trained immunity " + _cite(3),
        fontsize=6.2, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=6,
    )
    ax_a.text(
        2.40, 0.94,
        "Epigenetic & metabolic state;\nshorter-lived & less\nantigen-specific",
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    _draw_rbox(ax_a, 4.88, 0.20, 4.97, 1.92, GREY_BG, "#7A7A7A", lw=0.85, rad=0.14, zorder=2)
    ax_a.text(
        7.365, 1.78, "Classical T- & B-cell memory " + _cite(3),
        fontsize=6.2, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6,
    )
    ax_a.text(
        7.365, 0.94,
        "Adaptive lymphocyte memory;\nlonger-lived & highly\nantigen-specific",
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    # =========================================================================
    # PANEL (b): Metabolic & epigenetic reprogramming mechanisms
    # =========================================================================
    ax_b = fig.add_axes((0.516, 0.030, 0.464, 0.878))
    ax_b.set_xlim((0.0, 10.0))
    ax_b.set_ylim((0.0, 10.0))
    ax_b.axis("off")

    # -------------------------------------------------------------------------
    # Pathway 1: Glycolysis, glutaminolysis & fumarate inhibition of KDM5 (Ref. 160)
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 7.72, 9.70, 2.12, "#F5F8FC", BLUE, lw=0.85, rad=0.16, zorder=1)
    ax_b.text(
        0.40, 9.50, "1. β-Glucan monocyte training: fumarate–KDM5 axis " + _cite(160),
        fontsize=6.3, fontweight="bold", color=BLUE_DARK, ha="left", va="center", zorder=6,
    )

    y1 = 8.46
    _draw_rbox(ax_b, 0.36, y1 - 0.50, 2.38, 1.00, WHITE, BLUE, lw=0.85, rad=0.12, zorder=3)
    ax_b.text(1.55, y1, "Glycolysis &\nglutaminolysis", fontsize=6.0, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (2.78, y1), (3.28, y1), color=BLUE_DARK, lw=1.05, ms=6.5, zorder=5)

    _draw_rbox(ax_b, 3.32, y1 - 0.42, 1.72, 0.84, BLUE_BG, BLUE, lw=0.9, rad=0.12, zorder=3)
    ax_b.text(4.18, y1, "Fumarate", fontsize=6.2, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=6)

    _draw_tbar(ax_b, 5.12, y1, 6.42, y1, color=RED_TXT, lw=1.2, bar_half=0.18, zorder=5)
    ax_b.text(5.77, y1 + 0.24, "inhibits", fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="bottom", zorder=6)

    _draw_rbox(ax_b, 6.56, y1 - 0.50, 3.08, 1.00, RED_BG, RED, lw=0.85, rad=0.12, zorder=3)
    ax_b.text(
        8.10, y1, "KDM5 histone\ndemethylases",
        fontsize=6.1, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=6,
    )

    # -------------------------------------------------------------------------
    # Pathway 2: Mevalonate signalling via IGF1-R and mTOR (Ref. 157)
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 5.48, 9.70, 1.98, ORANGE_BG, ORANGE, lw=0.85, rad=0.16, zorder=1)
    ax_b.text(
        0.40, 7.14, "2. Cholesterol / mevalonate pathway (myeloid training) " + _cite(157),
        fontsize=6.3, fontweight="bold", color=ORANGE_TXT, ha="left", va="center", zorder=6,
    )

    y2 = 6.22
    _draw_rbox(ax_b, 0.36, y2 - 0.42, 2.28, 0.84, WHITE, ORANGE, lw=0.85, rad=0.12, zorder=3)
    ax_b.text(1.50, y2, "Mevalonate", fontsize=6.2, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (2.70, y2), (3.32, y2), color=ORANGE_TXT, lw=1.05, ms=6.5, zorder=5)

    _draw_rbox(ax_b, 3.36, y2 - 0.42, 1.66, 0.84, WHITE, ORANGE, lw=0.85, rad=0.12, zorder=3)
    ax_b.text(4.19, y2, "IGF1-R", fontsize=6.2, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (5.08, y2), (5.70, y2), color=ORANGE_TXT, lw=1.05, ms=6.5, zorder=5)

    _draw_rbox(ax_b, 5.74, y2 - 0.42, 1.48, 0.84, WHITE, ORANGE, lw=0.85, rad=0.12, zorder=3)
    ax_b.text(6.48, y2, "mTOR", fontsize=6.2, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (7.28, y2), (7.84, y2), color=ORANGE_TXT, lw=1.05, ms=6.5, zorder=5)

    _draw_rbox(ax_b, 7.88, y2 - 0.46, 1.76, 0.92, WHITE, ORANGE_TXT, lw=0.85, rad=0.12, zorder=3)
    ax_b.text(8.76, y2, "Myeloid\ntraining", fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6)

    # -------------------------------------------------------------------------
    # Pathway 3: Long noncoding RNA UMLILO & H3K4me3 priming (Ref. 152)
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 3.24, 9.70, 1.98, PURPLE_BG, PURPLE, lw=0.85, rad=0.16, zorder=1)
    ax_b.text(
        0.40, 4.90, "3. Long noncoding RNA guidance of chromatin priming " + _cite(152),
        fontsize=6.3, fontweight="bold", color=PURPLE, ha="left", va="center", zorder=6,
    )

    y3 = 3.98
    _draw_rbox(ax_b, 0.36, y3 - 0.46, 2.54, 0.92, WHITE, PURPLE, lw=0.85, rad=0.12, zorder=3)
    ax_b.text(1.63, y3, "lncRNAs\n(e.g. UMLILO)", fontsize=6.1, fontweight="bold", color=PURPLE, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (2.96, y3), (3.62, y3), color=PURPLE, lw=1.05, ms=6.5, zorder=5)

    _draw_rbox(ax_b, 3.66, y3 - 0.46, 2.38, 0.92, WHITE, GREEN, lw=0.85, rad=0.12, zorder=3)
    ax_b.text(4.85, y3, "H3K4me3\npriming", fontsize=6.1, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (6.10, y3), (6.72, y3), color=GREEN_TXT, lw=1.05, ms=6.5, zorder=5)

    _draw_rbox(ax_b, 6.76, y3 - 0.46, 2.88, 0.92, WHITE, PURPLE, lw=0.85, rad=0.12, zorder=3)
    ax_b.text(8.20, y3, "Chemokine\npromoters", fontsize=6.1, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6)

    # Converging downward arrow to poised chromatin output
    _draw_arrow(ax_b, (5.00, 3.21), (5.00, 2.82), color=GREEN_TXT, lw=1.2, ms=7.5, zorder=5)

    # -------------------------------------------------------------------------
    # Converging output: Poised chromatin & open transcription
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 1.06, 9.70, 1.74, GREEN_BG, GREEN, lw=0.9, rad=0.16, zorder=2)
    yc = 2.04
    ax_b.plot((0.46, 4.02), (yc, yc), color="#4A4A4A", linewidth=1.1, zorder=3)
    for nx in (0.94, 1.82, 2.70):
        ax_b.add_patch(Circle((nx, yc), 0.21, facecolor=WHITE, edgecolor=BLUE_DARK, linewidth=0.9, zorder=4))
        ax_b.plot((nx, nx), (yc + 0.21, yc + 0.46), color=GREEN_TXT, linewidth=0.9, zorder=4)
        ax_b.add_patch(Circle((nx, yc + 0.52), 0.10, facecolor=GREEN, edgecolor=GREEN_TXT, linewidth=0.7, zorder=5))
    ax_b.plot((3.24, 3.24), (yc, yc + 0.46), color=GREEN_TXT, linewidth=1.1, zorder=4)
    _draw_arrow(ax_b, (3.20, yc + 0.46), (3.88, yc + 0.46), color=GREEN_TXT, lw=1.1, ms=6.5, zorder=5)
    ax_b.text(
        2.24, 1.44, "H3K4me3-primed\nopen chromatin",
        fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6,
    )

    ax_b.text(
        7.02, 1.94,
        "Poised immune-gene transcription\n\u2192 faster, stronger secondary\ninnate response " + _cite(3, 97, 150),
        fontsize=6.0, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    # Bottom methodological criteria note wrapped cleanly onto 2 lines (Ref. 98)
    ax_b.text(
        5.00, 0.50,
        "Consensus standards distinguish trained immunity from\ntolerance, priming and differentiation " + _cite(98) + ".",
        fontsize=6.0, color=GREY_TXT, ha="center", va="center", zorder=6,
    )

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_path = os.path.join(outdir, "fig47_4_trained_immunity")
    check_and_save(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    main()