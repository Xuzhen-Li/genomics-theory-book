# FILE: fig47_3_holobiont_vs_community.py
"""Figure 47.3: Competing evolutionary readings of the host-microbiome association.

Schematic drawn for this book from chapter concepts and cited literature
(Refs. 1, 6, 39, 41, 77; not raw empirical data).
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


def _draw_microbe(ax, cx, cy, kind, fc, ec, scale=1.0, angle=0.0, zorder=5):
    """Draw a small stylised microbe glyph (coccus or rod)."""
    if kind == "coccus":
        ax.add_patch(
            Circle((cx, cy), 0.14 * scale, facecolor=fc, edgecolor=ec, linewidth=0.75, zorder=zorder)
        )
    else:
        ax.add_patch(
            Ellipse(
                (cx, cy), 0.34 * scale, 0.15 * scale, angle=angle,
                facecolor=fc, edgecolor=ec, linewidth=0.75, zorder=zorder,
            )
        )


def _draw_holobiont_unit(ax, cx, cy, w, h, border_col, bg_col, microbe_palette, faded=False, zorder=3):
    """Draw a host capsule with an internal host-genome ring and associated microbes."""
    ls_val = "--" if faded else "-"
    lw_val = 0.85 if faded else 1.1
    _draw_rbox(ax, cx - 0.5 * w, cy - 0.5 * h, w, h, bg_col, border_col, lw=lw_val, rad=0.34, ls=ls_val, zorder=zorder)
    hx = cx - 0.24 * w
    ax.add_patch(
        Circle((hx, cy), 0.28 * h, facecolor=WHITE, edgecolor=BLUE_DARK if not faded else GREY_TXT, linewidth=1.0, zorder=zorder + 1)
    )
    ax.add_patch(
        Circle((hx, cy), 0.15 * h, facecolor="none", edgecolor=BLUE if not faded else GREY_BAND, linewidth=0.7, linestyle="--", zorder=zorder + 1)
    )
    offsets = (
        (0.14 * w, 0.22 * h, "rod", 20.0),
        (0.32 * w, 0.08 * h, "coccus", 0.0),
        (0.16 * w, -0.20 * h, "coccus", 0.0),
        (0.34 * w, -0.18 * h, "rod", -25.0),
    )
    n_pal = len(microbe_palette)
    for k, (dx, dy, kind, ang) in enumerate(offsets):
        p_idx = k % n_pal
        fc, ec = microbe_palette[p_idx]
        _draw_microbe(ax, cx + dx, cy + dy, kind, fc, ec, scale=0.86 if not faded else 0.78, angle=ang, zorder=zorder + 2)


def build_figure():
    rng = np.random.default_rng(SEED)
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

    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor=WHITE)

    # Panel letters & titles
    fig.text(0.014, 0.922, "a", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK)
    fig.text(
        0.042, 0.924, "Holobiont & hologenome model",
        fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK,
    )
    fig.text(0.508, 0.922, "b", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK)
    fig.text(
        0.536, 0.924, "Ecological-community ('ecosystem on a leash')",
        fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK,
    )

    # Subtle centre separator line
    sep_ax = fig.add_axes((0.496, 0.04, 0.004, 0.86))
    sep_ax.axis("off")
    sep_ax.plot((0.5, 0.5), (0.0, 1.0), color="#DCDCDC", linewidth=0.7)

    # =========================================================================
    # PANEL (a): Holobiont & hologenome model
    # =========================================================================
    ax_a = fig.add_axes((0.022, 0.035, 0.460, 0.870))
    ax_a.set_xlim((0.0, 10.0))
    ax_a.set_ylim((0.0, 10.0))
    ax_a.axis("off")

    ax_a.text(
        0.18, 9.60, "Gen. t", fontsize=6.4, fontweight="bold", color=BLUE_DARK, ha="left", va="center", zorder=6
    )
    ax_a.text(
        5.65, 9.60, "Collective hologenome (host + microbes) " + _cite(6),
        fontsize=6.4, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6,
    )

    pal_a = ((GREEN_BG, GREEN_TXT), (BLUE_BG, BLUE_DARK))
    pal_b = ((ORANGE_BG, ORANGE_TXT), (GREY_LIGHT, GREY_TXT))

    # Hologenome dashed frames in Gen. t
    _draw_rbox(ax_a, 0.25, 6.92, 4.45, 2.26, "#F4FBF8", GREEN, lw=0.85, rad=0.22, ls="--", zorder=1)
    _draw_holobiont_unit(ax_a, 2.475, 7.82, 3.55, 1.24, GREEN_TXT, WHITE, pal_a, faded=False, zorder=3)
    ax_a.text(2.475, 8.84, "Holobiont A (higher fitness)", fontsize=6.2, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6)

    _draw_rbox(ax_a, 5.30, 6.92, 4.45, 2.26, "#FBF9F6", GREY_BAND, lw=0.85, rad=0.22, ls="--", zorder=1)
    _draw_holobiont_unit(ax_a, 7.525, 7.82, 3.55, 1.24, GREY_TXT, WHITE, pal_b, faded=True, zorder=3)
    ax_a.text(7.525, 8.84, "Holobiont B (lower fitness)", fontsize=6.2, fontweight="bold", color=GREY_TXT, ha="center", va="center", zorder=6)

    # Compact legend positioned cleanly between left and right vertical arrows
    ax_a.add_patch(Circle((3.35, 6.50), 0.13, facecolor=WHITE, edgecolor=BLUE_DARK, linewidth=0.9, zorder=4))
    ax_a.text(3.60, 6.50, "Host genome", fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)
    _draw_microbe(ax_a, 5.88, 6.50, "rod", GREEN_BG, GREEN_TXT, scale=0.85, angle=15.0, zorder=4)
    ax_a.text(6.18, 6.50, "Symbiotic microbes", fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)

    # Direct vertical co-transmission arrows (Gen. t -> Gen. t + 1) routing cleanly outside badge
    _draw_arrow(ax_a, (1.82, 6.88), (1.62, 4.62), color=GREEN_TXT, lw=1.35, rad=0.06, ms=8.0, zorder=5)
    _draw_arrow(ax_a, (2.22, 6.88), (2.52, 4.62), color=GREEN_TXT, lw=1.35, rad=-0.06, ms=8.0, zorder=5)
    _draw_arrow(ax_a, (9.12, 6.88), (9.12, 4.62), color=GREY_TXT, lw=0.95, ls="--", ms=6.5, zorder=5)

    # Wide fidelity badge spanning cleanly between the left and right arrows
    _draw_rbox(ax_a, 2.86, 5.04, 5.88, 1.04, GREEN_BG, GREEN, lw=0.8, rad=0.14, zorder=4)
    ax_a.text(
        5.80, 5.56,
        "Vertical transmission & high fidelity\n(e.g. mouse gut genera, 10 gen. " + _cite(77) + ")",
        fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6,
    )

    # Generation t + 1
    ax_a.text(
        0.12, 4.86, "Gen. t + 1", fontsize=6.2, fontweight="bold", color=BLUE_DARK, ha="left", va="center", zorder=6
    )

    # Proliferating Holobiont A offspring
    _draw_rbox(ax_a, 0.15, 2.28, 6.50, 2.26, "#F4FBF8", GREEN, lw=0.9, rad=0.22, zorder=1)
    _draw_holobiont_unit(ax_a, 1.84, 3.64, 2.62, 1.08, GREEN_TXT, WHITE, pal_a, faded=False, zorder=3)
    _draw_holobiont_unit(ax_a, 4.96, 3.64, 2.62, 1.08, GREEN_TXT, WHITE, pal_a, faded=False, zorder=3)
    ax_a.text(
        3.40, 2.66, "Combined holobiont selected & expands " + _cite(6),
        fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6,
    )

    # Declining Holobiont B
    _draw_rbox(ax_a, 6.88, 2.28, 2.97, 2.26, "#FAF8F6", GREY_BAND, lw=0.8, rad=0.22, ls="--", zorder=1)
    _draw_holobiont_unit(ax_a, 8.365, 3.64, 2.38, 1.02, GREY_TXT, WHITE, pal_b, faded=True, zorder=3)
    ax_a.text(
        8.365, 2.66, "Outcompeted",
        fontsize=6.1, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=6,
    )

    # Bottom synthesis callout card
    _draw_rbox(ax_a, 0.15, 0.18, 9.70, 1.84, GREEN_BG, GREEN, lw=0.9, rad=0.16, zorder=2)
    ax_a.text(
        5.00, 1.62, "Aligned host–microbe fitness \u2192 unit of selection " + _cite(6),
        fontsize=6.3, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6,
    )
    ax_a.text(
        5.00, 0.80,
        "High partner fidelity couples host and microbial reproduction;\nrapid microbial shifts may buy time for host evolution " + _cite(6) + ".",
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    # =========================================================================
    # PANEL (b): Ecological-community ('ecosystem on a leash') model
    # =========================================================================
    ax_b = fig.add_axes((0.518, 0.035, 0.460, 0.870))
    ax_b.set_xlim((0.0, 10.0))
    ax_b.set_ylim((0.0, 10.0))
    ax_b.axis("off")

    # Top environmental / horizontal microbial pool
    _draw_rbox(ax_b, 0.20, 8.24, 9.60, 1.54, GREY_BG, "#8A8A8A", lw=0.85, rad=0.22, zorder=1)
    ax_b.text(
        5.00, 9.44, "Environmental & horizontal microbial pool " + _cite(41),
        fontsize=6.4, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6,
    )
    pool_specs = (
        (1.05, 8.70, "rod", BLUE_BG, BLUE_DARK, 15.0),
        (2.00, 8.82, "coccus", ORANGE_BG, ORANGE_TXT, 0.0),
        (2.95, 8.64, "rod", PURPLE_BG, PURPLE, -20.0),
        (3.95, 8.80, "coccus", GREEN_BG, GREEN_TXT, 0.0),
        (4.95, 8.66, "rod", RED_BG, RED_TXT, 25.0),
        (5.95, 8.80, "coccus", BLUE_BG, BLUE_DARK, 0.0),
        (6.95, 8.64, "rod", ORANGE_BG, ORANGE_TXT, -15.0),
        (7.95, 8.80, "coccus", PURPLE_BG, PURPLE, 0.0),
        (8.90, 8.66, "rod", GREEN_BG, GREEN_TXT, 10.0),
    )
    for mx, my, mk, mfc, mec, mang in pool_specs:
        jx = float(rng.uniform(-0.04, 0.04))
        jy = float(rng.uniform(-0.04, 0.04))
        _draw_microbe(ax_b, mx + jx, my + jy, mk, mfc, mec, scale=0.88, angle=mang, zorder=4)

    # Horizontal acquisition arrows from pool into Gen. t host
    _draw_arrow(ax_b, (2.35, 8.22), (2.75, 7.38), color=ORANGE_TXT, lw=1.15, rad=0.14, ms=7.0, zorder=5)
    _draw_arrow(ax_b, (7.45, 8.22), (6.95, 7.38), color=ORANGE_TXT, lw=1.15, rad=-0.14, ms=7.0, zorder=5)
    ax_b.text(
        5.00, 7.82, "Horizontal acquisition " + _cite(41),
        fontsize=6.1, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6,
    )

    # Generation t host ('ecosystem on a leash')
    ax_b.text(0.14, 6.96, "Gen. t", fontsize=6.3, fontweight="bold", color=BLUE_DARK, ha="left", va="center", zorder=6)
    _draw_rbox(ax_b, 1.32, 5.18, 7.36, 2.16, "#F7F9FC", BLUE, lw=1.1, rad=0.35, zorder=2)

    ax_b.add_patch(Circle((2.32, 6.26), 0.44, facecolor=WHITE, edgecolor=BLUE_DARK, linewidth=1.0, zorder=3))
    ax_b.add_patch(Circle((2.32, 6.26), 0.24, facecolor="none", edgecolor=BLUE, linewidth=0.75, linestyle="--", zorder=3))
    ax_b.text(2.32, 5.48, "Host", fontsize=6.1, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (2.86, 6.38), (4.68, 6.38), color=BLUE_DARK, lw=1.2, ms=7.0, zorder=5)
    ax_b.text(
        3.77, 6.84, "Host control\n('leash') " + _cite(39),
        fontsize=6.0, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=6,
    )

    # Competing microbes inside host niche
    _draw_rbox(ax_b, 4.78, 5.42, 3.64, 1.70, WHITE, ORANGE, lw=0.85, rad=0.20, zorder=3)
    _draw_microbe(ax_b, 5.45, 6.62, "rod", ORANGE_BG, ORANGE_TXT, scale=0.92, angle=15.0, zorder=4)
    _draw_microbe(ax_b, 7.74, 6.62, "coccus", PURPLE_BG, PURPLE, scale=0.92, angle=0.0, zorder=4)
    _draw_microbe(ax_b, 5.55, 5.86, "coccus", BLUE_BG, BLUE_DARK, scale=0.90, angle=0.0, zorder=4)
    _draw_microbe(ax_b, 7.66, 5.86, "rod", RED_BG, RED_TXT, scale=0.92, angle=-18.0, zorder=4)

    _draw_arrow(ax_b, (5.88, 6.62), (7.32, 6.62), color=RED_TXT, lw=0.9, style="<->", ms=6.0, zorder=5)
    _draw_arrow(ax_b, (5.92, 5.86), (7.24, 5.86), color=RED_TXT, lw=0.9, style="<->", ms=6.0, zorder=5)
    ax_b.text(
        6.60, 6.24, "Competition " + _cite(39),
        fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=6,
    )

    # Decoupled transmission: host vertical, microbes horizontal
    _draw_arrow(ax_b, (2.32, 5.14), (2.32, 4.34), color=BLUE_DARK, lw=1.25, ms=7.5, zorder=5)
    ax_b.text(
        2.54, 4.74, "Host genome\n(vertical)", fontsize=6.0, color=BLUE_DARK, fontweight="bold", ha="left", va="center", zorder=6
    )

    _draw_arrow(ax_b, (9.18, 8.22), (8.74, 3.62), color=ORANGE_TXT, lw=1.15, rad=-0.20, ls="--", ms=7.0, zorder=5)
    ax_b.text(
        6.85, 4.74, "Microbes re-acquired\nhorizontally " + _cite(41),
        fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6,
    )

    # Generation t + 1 host with reshuffled community
    ax_b.text(0.14, 3.96, "Gen.\nt + 1", fontsize=6.2, fontweight="bold", color=BLUE_DARK, ha="left", va="center", zorder=6)
    _draw_rbox(ax_b, 1.32, 2.28, 7.36, 2.00, "#F7F9FC", BLUE, lw=1.05, rad=0.32, zorder=2)

    ax_b.add_patch(Circle((2.32, 3.28), 0.42, facecolor=WHITE, edgecolor=BLUE_DARK, linewidth=1.0, zorder=3))
    ax_b.add_patch(Circle((2.32, 3.28), 0.22, facecolor="none", edgecolor=BLUE, linewidth=0.75, linestyle="--", zorder=3))

    # Reshuffled microbiome box in Gen. t + 1
    _draw_rbox(ax_b, 3.16, 2.44, 5.30, 1.66, WHITE, ORANGE, lw=0.85, rad=0.18, ls="--", zorder=3)
    reshuffled = (
        (3.80, 3.68, "rod", GREEN_BG, GREEN_TXT, -12.0),
        (4.78, 3.72, "coccus", ORANGE_BG, ORANGE_TXT, 0.0),
        (5.82, 3.68, "rod", RED_BG, RED_TXT, 18.0),
        (6.86, 3.72, "coccus", PURPLE_BG, PURPLE, 0.0),
        (7.84, 3.68, "rod", BLUE_BG, BLUE_DARK, -15.0),
    )
    for mx, my, mk, mfc, mec, mang in reshuffled:
        _draw_microbe(ax_b, mx, my, mk, mfc, mec, scale=0.84, angle=mang, zorder=4)
    ax_b.text(
        5.81, 2.92,
        "Reshuffled community:\nlow fidelity & fitness conflicts " + _cite(41),
        fontsize=6.0, color=RED_TXT, fontweight="bold", ha="center", va="center", zorder=6,
    )

    # Bottom synthesis callout card
    _draw_rbox(ax_b, 0.15, 0.18, 9.70, 1.84, ORANGE_BG, ORANGE, lw=0.9, rad=0.16, zorder=2)
    ax_b.text(
        5.00, 1.62, "Ecological assembly without holobiont selection " + _cite(1, 39, 41),
        fontsize=6.3, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6,
    )
    ax_b.text(
        5.00, 0.80,
        "Host-specific microbiota does not alone imply coevolution for host\nbenefit; hologenome selection should not be the null hypothesis " + _cite(1) + ".",
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_path = os.path.join(outdir, "fig47_3_holobiont_vs_community")
    check_and_save(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    main()