# FILE: fig61_1_tree_sequence_arg.py
"""
Chapter 61, Figure 61.1: A succinct tree sequence encoding an ancestral
recombination graph (ARG) along a chromosome.

Schematic / illustrative diagram drawn from Chapter 61 concepts and cited
literature (refs 1, 4, 34, 36, 107), not raw empirical data.

Panel (a): Local genealogical trees for four sampled genomes across three
successive genomic intervals separated by recombination points (r1, r2),
showing how shared branches persist between neighbouring trees and are stored
once in a succinct tree sequence.
Panel (b): The infinite-sites duality linking branch-based tree statistics
(weighted branch lengths) with site-based DNA polymorphism statistics
(weighted derived allele counts).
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


def _draw_ortho_edge(ax, x_child, y_child, x_parent, y_parent, color, lw=1.4, zorder=4):
    """Draw orthogonal coalescent branch from child (x_c, y_c) up then across to parent."""
    ax.plot((x_child, x_child), (y_child, y_parent), color=color, lw=lw,
            solid_capstyle="round", zorder=zorder)
    ax.plot((x_child, x_parent), (y_parent, y_parent), color=color, lw=lw,
            solid_capstyle="round", zorder=zorder)


def _draw_node_dot(ax, x, y, color, size=14, zorder=6):
    ax.scatter((x,), (y,), s=size, color=color, edgecolor="white", linewidth=0.5, zorder=zorder)


def build_figure(outdir):
    _ = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="white")

    # Panel letters and aligned titles
    fig.text(0.012, 0.930, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.036, 0.933, "Local genealogies in a succinct tree sequence",
             fontsize=8.0, fontweight="bold", color=BLACK, va="bottom")

    fig.text(0.558, 0.930, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.582, 0.933, "Site\u2013branch duality (infinite-sites model)",
             fontsize=8.0, fontweight="bold", color=BLACK, va="bottom")

    # =========================================================================
    # PANEL (a): Succinct tree sequence across 3 genomic intervals
    # =========================================================================
    ax_a = fig.add_axes((0.020, 0.035, 0.525, 0.875))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    # Compact legend strip at top of Panel (a)
    leg_y = 96.8
    ax_a.plot((8.0, 13.5), (leg_y, leg_y), color=BLUE, lw=2.0, solid_capstyle="round")
    ax_a.text(14.8, leg_y, "Shared (T1\u2013T2)", fontsize=6.1, color=BLUE_TXT, va="center")

    ax_a.plot((39.5, 45.0), (leg_y, leg_y), color=GREEN, lw=2.0, solid_capstyle="round")
    ax_a.text(46.3, leg_y, "Shared (T2\u2013T3)", fontsize=6.1, color=GREEN_TXT, va="center")

    ax_a.plot((71.5, 77.0), (leg_y, leg_y), color=ORANGE, lw=2.0, solid_capstyle="round")
    ax_a.text(78.3, leg_y, "Rewired", fontsize=6.1, color=ORANGE_TXT, va="center")

    # Time axis arrow on left
    ax_a.annotate(
        "", xy=(5.5, 87.5), xytext=(5.5, 45.0),
        arrowprops=dict(arrowstyle="-|>,head_length=0.42,head_width=0.20",
                        color=GREY_DARK, lw=0.8),
        zorder=3,
    )
    ax_a.text(2.2, 66.2, "Time (past)", fontsize=6.4, color=GREY_DARK,
              rotation=90.0, ha="center", va="center")

    # Recombination breakpoint vertical dashed lines
    x_r1 = 37.5
    x_r2 = 67.5
    for xr in (x_r1, x_r2):
        ax_a.plot((xr, xr), (33.5, 89.0), color=RED, lw=0.9, ls="--", zorder=2)

    # Interval tree headers
    ax_a.text(22.5, 91.2, "Tree T1", fontsize=6.8, fontweight="bold", color=BLACK, ha="center", va="center")
    ax_a.text(52.5, 91.2, "Tree T2", fontsize=6.8, fontweight="bold", color=BLACK, ha="center", va="center")
    ax_a.text(82.5, 91.2, "Tree T3", fontsize=6.8, fontweight="bold", color=BLACK, ha="center", va="center")

    # Common y coordinates for leaves and internal nodes
    y_leaf = 46.8
    y_n4 = 55.8
    y_n5 = 64.0
    y_n7 = 68.5
    y_n6 = 78.0
    y_n8 = 84.0

    # --- Tree T1: ((0,1)_4, (2,3)_5)_6 ---
    t1_x0, t1_x1, t1_x2, t1_x3 = 12.0, 18.8, 25.8, 32.6
    t1_n4 = 0.5 * (t1_x0 + t1_x1)
    t1_n5 = 0.5 * (t1_x2 + t1_x3)
    t1_n6 = 0.5 * (t1_n4 + t1_n5)

    _draw_ortho_edge(ax_a, t1_x0, y_leaf, t1_n4, y_n4, BLUE, lw=1.9, zorder=5)
    _draw_ortho_edge(ax_a, t1_x1, y_leaf, t1_n4, y_n4, BLUE, lw=1.9, zorder=5)
    _draw_ortho_edge(ax_a, t1_n4, y_n4, t1_n6, y_n6, GREY_DARK, lw=1.2, zorder=4)
    _draw_ortho_edge(ax_a, t1_x2, y_leaf, t1_n5, y_n5, ORANGE, lw=1.6, zorder=5)
    _draw_ortho_edge(ax_a, t1_x3, y_leaf, t1_n5, y_n5, GREY_DARK, lw=1.2, zorder=4)
    _draw_ortho_edge(ax_a, t1_n5, y_n5, t1_n6, y_n6, ORANGE, lw=1.5, zorder=4)

    _draw_node_dot(ax_a, t1_n4, y_n4, BLUE)
    _draw_node_dot(ax_a, t1_n5, y_n5, ORANGE)
    _draw_node_dot(ax_a, t1_n6, y_n6, GREY_DARK)
    ax_a.text(t1_n4 - 1.3, y_n4 + 2.0, "4", fontsize=6.0, color=BLUE_TXT, ha="right", va="bottom")
    ax_a.text(t1_n5 + 1.3, y_n5 + 1.8, "5", fontsize=6.0, color=ORANGE_TXT, ha="left", va="bottom")
    ax_a.text(t1_n6, y_n6 + 1.9, "6", fontsize=6.0, color=GREY_DARK, ha="center", va="bottom")

    for lbl, x_pos in zip(("0", "1", "2", "3"), (t1_x0, t1_x1, t1_x2, t1_x3)):
        ax_a.text(x_pos, y_leaf - 3.5, lbl, fontsize=6.4, fontweight="bold", color=BLACK, ha="center", va="center")

    # --- Tree T2: (((0,1)_4, 2)_7, 3)_6 ---
    t2_x0, t2_x1, t2_x2, t2_x3 = 42.0, 48.8, 55.8, 62.6
    t2_n4 = 0.5 * (t2_x0 + t2_x1)
    t2_n7 = 0.5 * (t2_n4 + t2_x2)
    t2_n6 = 0.5 * (t2_n7 + t2_x3)

    _draw_ortho_edge(ax_a, t2_x0, y_leaf, t2_n4, y_n4, BLUE, lw=1.9, zorder=5)
    _draw_ortho_edge(ax_a, t2_x1, y_leaf, t2_n4, y_n4, BLUE, lw=1.9, zorder=5)
    _draw_ortho_edge(ax_a, t2_n4, y_n4, t2_n7, y_n7, ORANGE, lw=1.5, zorder=4)
    _draw_ortho_edge(ax_a, t2_x2, y_leaf, t2_n7, y_n7, GREEN, lw=1.9, zorder=5)
    _draw_ortho_edge(ax_a, t2_n7, y_n7, t2_n6, y_n6, GREEN, lw=1.9, zorder=5)
    _draw_ortho_edge(ax_a, t2_x3, y_leaf, t2_n6, y_n6, GREEN, lw=1.9, zorder=5)

    _draw_node_dot(ax_a, t2_n4, y_n4, BLUE)
    _draw_node_dot(ax_a, t2_n7, y_n7, GREEN)
    _draw_node_dot(ax_a, t2_n6, y_n6, GREEN)
    ax_a.text(t2_n4 - 1.2, y_n4 + 2.0, "4", fontsize=6.0, color=BLUE_TXT, ha="right", va="bottom")
    ax_a.text(t2_n7 - 1.0, y_n7 + 1.8, "7", fontsize=6.0, color=GREEN_TXT, ha="right", va="bottom")
    ax_a.text(t2_n6, y_n6 + 1.9, "6", fontsize=6.0, color=GREEN_TXT, ha="center", va="bottom")

    for lbl, x_pos in zip(("0", "1", "2", "3"), (t2_x0, t2_x1, t2_x2, t2_x3)):
        ax_a.text(x_pos, y_leaf - 3.5, lbl, fontsize=6.4, fontweight="bold", color=BLACK, ha="center", va="center")

    # --- Tree T3: (0, ((1,2)_7, 3)_6)_8 ---
    t3_x0, t3_x1, t3_x2, t3_x3 = 72.0, 78.8, 85.8, 92.6
    t3_n7 = 0.5 * (t3_x1 + t3_x2)
    t3_n6 = 0.5 * (t3_n7 + t3_x3)
    t3_n8 = 0.5 * (t3_x0 + t3_n6)

    _draw_ortho_edge(ax_a, t3_x1, y_leaf, t3_n7, y_n7, ORANGE, lw=1.5, zorder=4)
    _draw_ortho_edge(ax_a, t3_x2, y_leaf, t3_n7, y_n7, GREEN, lw=1.9, zorder=5)
    _draw_ortho_edge(ax_a, t3_n7, y_n7, t3_n6, y_n6, GREEN, lw=1.9, zorder=5)
    _draw_ortho_edge(ax_a, t3_x3, y_leaf, t3_n6, y_n6, GREEN, lw=1.9, zorder=5)
    _draw_ortho_edge(ax_a, t3_x0, y_leaf, t3_n8, y_n8, ORANGE, lw=1.6, zorder=5)
    _draw_ortho_edge(ax_a, t3_n6, y_n6, t3_n8, y_n8, ORANGE, lw=1.5, zorder=4)

    _draw_node_dot(ax_a, t3_n7, y_n7, GREEN)
    _draw_node_dot(ax_a, t3_n6, y_n6, GREEN)
    _draw_node_dot(ax_a, t3_n8, y_n8, ORANGE)
    ax_a.text(t3_n7 - 1.0, y_n7 + 1.8, "7", fontsize=6.0, color=GREEN_TXT, ha="right", va="bottom")
    ax_a.text(t3_n6 + 1.3, y_n6 + 1.4, "6", fontsize=6.0, color=GREEN_TXT, ha="left", va="bottom")
    ax_a.text(t3_n8 - 1.6, y_n8 + 1.2, "8", fontsize=6.0, color=ORANGE_TXT, ha="right", va="bottom")

    for lbl, x_pos in zip(("0", "1", "2", "3"), (t3_x0, t3_x1, t3_x2, t3_x3)):
        ax_a.text(x_pos, y_leaf - 3.5, lbl, fontsize=6.4, fontweight="bold", color=BLACK, ha="center", va="center")

    # --- Chromosome coordinate bar ---
    bar_y0, bar_h = 31.0, 5.8
    x_start, x_end = 9.0, 96.0
    seg_specs = (
        (x_start, x_r1 - x_start, BLUE_BG, BLUE, "Interval 1", BLUE_TXT),
        (x_r1, x_r2 - x_r1, GREEN_BG, GREEN, "Interval 2", GREEN_TXT),
        (x_r2, x_end - x_r2, ORANGE_BG, ORANGE, "Interval 3", ORANGE_TXT),
    )
    for sx, sw, fc, ec, slbl, tcol in seg_specs:
        rect = mpatches.Rectangle((sx, bar_y0), sw, bar_h, facecolor=fc,
                                  edgecolor=ec, linewidth=0.9, zorder=3)
        ax_a.add_patch(rect)
        ax_a.text(sx + 0.5 * sw, bar_y0 + 0.5 * bar_h, slbl,
                  fontsize=6.3, fontweight="bold", color=tcol, ha="center", va="center", zorder=4)

    # Recombination breakpoint diamonds on chromosome bar
    for xr, rlbl in zip((x_r1, x_r2), (r"$r_1$", r"$r_2$")):
        ax_a.scatter((xr,), (bar_y0 + 0.5 * bar_h,), marker="D", s=24,
                     color=RED, edgecolor="white", linewidth=0.5, zorder=7)
        ax_a.text(xr, bar_y0 - 3.3, rlbl, fontsize=6.6, fontweight="bold",
                  color=RED_TXT, ha="center", va="center")

    ax_a.text(x_start, bar_y0 - 3.3, "0", fontsize=6.3, color=GREY_DARK, ha="center", va="center")
    ax_a.text(x_end, bar_y0 - 3.3, "L", fontsize=6.3, color=GREY_DARK, ha="center", va="center")
    ax_a.text(52.5, bar_y0 - 7.8, "Chromosome coordinate (recombination breakpoints in red)",
              fontsize=6.1, color=GREY_DARK, ha="center", va="center")

    # --- Succinct edge-table persistence bars ---
    enc_box = mpatches.FancyBboxPatch(
        (7.5, 1.5), 90.0, 17.0,
        boxstyle="round,pad=0.6,rounding_size=1.8",
        facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.6, zorder=1,
    )
    ax_a.add_patch(enc_box)
    ax_a.text(10.0, 16.0, "Succinct edge encoding (persisting branches stored once)",
              fontsize=6.2, fontweight="bold", color=BLACK, ha="left", va="center", zorder=2)

    # Bar 1: edges 0->4, 1->4 spanning 0 to r2
    b1 = mpatches.FancyBboxPatch(
        (x_start, 9.4), x_r2 - x_start, 4.1,
        boxstyle="round,pad=0.2,rounding_size=1.0",
        facecolor=BLUE, edgecolor="none", zorder=3,
    )
    ax_a.add_patch(b1)
    ax_a.text(0.5 * (x_start + x_r2), 11.45, "Edges 0\u21924, 1\u21924  (shared in T1, T2)",
              fontsize=6.0, fontweight="bold", color="white", ha="center", va="center", zorder=4)

    # Bar 2: edges 2->7, 7->6, 3->6 spanning r1 to L
    b2 = mpatches.FancyBboxPatch(
        (x_r1, 3.3), x_end - x_r1, 4.1,
        boxstyle="round,pad=0.2,rounding_size=1.0",
        facecolor=GREEN_TXT, edgecolor="none", zorder=3,
    )
    ax_a.add_patch(b2)
    ax_a.text(0.5 * (x_r1 + x_end), 5.35, "Edges 2\u21927, 7\u21926, 3\u21926  (shared in T2, T3)",
              fontsize=6.0, fontweight="bold", color="white", ha="center", va="center", zorder=4)

    # =========================================================================
    # PANEL (b): Infinite-sites duality (branch vs site statistics)
    # =========================================================================
    ax_b = fig.add_axes((0.568, 0.035, 0.416, 0.875))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    # --- Top Card: Branch-based tree view ---
    top_card = mpatches.FancyBboxPatch(
        (2.0, 62.0), 96.0, 35.0,
        boxstyle="round,pad=0.5,rounding_size=2.2",
        facecolor=GREY_BG, edgecolor=BLUE, linewidth=0.9, zorder=1,
    )
    ax_b.add_patch(top_card)
    ax_b.text(5.5, 93.6, "Branch-based statistic  (tree shape)",
              fontsize=6.8, fontweight="bold", color=BLUE_TXT, ha="left", va="center", zorder=3)

    # Mini tree inside top card: ((0,1)_4, (2,3)_5)_6
    bx0, bx1, bx2, bx3 = 10.0, 19.5, 29.0, 38.5
    bn4 = 0.5 * (bx0 + bx1)
    bn5 = 0.5 * (bx2 + bx3)
    bn6 = 0.5 * (bn4 + bn5)
    by_leaf = 68.0
    by_n4 = 75.5
    by_n5 = 80.5
    by_n6 = 88.8

    _draw_ortho_edge(ax_b, bx0, by_leaf, bn4, by_n4, GREY_DARK, lw=1.4, zorder=4)
    _draw_ortho_edge(ax_b, bx1, by_leaf, bn4, by_n4, GREEN, lw=1.7, zorder=5)
    _draw_ortho_edge(ax_b, bn4, by_n4, bn6, by_n6, BLUE, lw=1.7, zorder=5)
    _draw_ortho_edge(ax_b, bx2, by_leaf, bn5, by_n5, GREY_DARK, lw=1.4, zorder=4)
    _draw_ortho_edge(ax_b, bx3, by_leaf, bn5, by_n5, GREY_DARK, lw=1.4, zorder=4)
    _draw_ortho_edge(ax_b, bn5, by_n5, bn6, by_n6, ORANGE, lw=1.7, zorder=5)

    for lbl, xp in zip(("0", "1", "2", "3"), (bx0, bx1, bx2, bx3)):
        ax_b.text(xp, by_leaf - 3.2, lbl, fontsize=6.3, fontweight="bold", color=BLACK, ha="center", va="center")

    # Mutations placed on branches
    ax_b.scatter((bn4,), (82.2,), s=32, color=BLUE, edgecolor="white", linewidth=0.6, zorder=7)
    ax_b.text(bn4 - 2.2, 82.2, "m1", fontsize=6.1, fontweight="bold", color=BLUE_TXT, ha="right", va="center")

    ax_b.scatter((bx1,), (71.7,), s=32, color=GREEN, edgecolor="white", linewidth=0.6, zorder=7)
    ax_b.text(bx1 + 2.2, 71.7, "m2", fontsize=6.1, fontweight="bold", color=GREEN_TXT, ha="left", va="center")

    ax_b.scatter((bn5,), (84.6,), s=32, color=ORANGE, edgecolor="white", linewidth=0.6, zorder=7)
    ax_b.text(bn5 + 2.2, 84.6, "m3", fontsize=6.1, fontweight="bold", color=ORANGE_TXT, ha="left", va="center")

    # Right side formula & explanation in Top Card
    ax_b.text(46.5, 86.2, "Weighted branch lengths:", fontsize=6.4, fontweight="bold",
              color=BLACK, ha="left", va="center")
    ax_b.text(46.5, 78.8, r"$f_{\mathrm{branch}}(T) = \sum_{b} \ell_b\, w(n_b)$",
              fontsize=7.0, color=BLUE_TXT, ha="left", va="center")
    ax_b.text(46.5, 68.2, "Branch length $\\ell_b$ weighted\nby descendant count $n_b$",
              fontsize=6.1, color=GREY_DARK, ha="left", va="center", linespacing=1.22)

    # --- Middle Bridge: Infinite-sites duality ---
    bridge = mpatches.FancyBboxPatch(
        (9.0, 44.0), 82.0, 10.6,
        boxstyle="round,pad=0.4,rounding_size=2.0",
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=1.0, zorder=3,
    )
    ax_b.add_patch(bridge)
    ax_b.text(50.0, 51.2, "Infinite-sites duality", fontsize=6.7, fontweight="bold",
              color=BLACK, ha="center", va="center", zorder=4)
    ax_b.text(50.0, 46.7, r"$\mathbb{E}[\,\mathrm{Site\ stat} \mid T\,] = \mu \cdot \mathrm{Branch\ stat}(T)$",
              fontsize=6.5, color=BLUE_TXT, ha="center", va="center", zorder=4)

    # Crisp bidirectional arrows with ample vertical span
    for ax_x in (24.2, 75.8):
        ax_b.annotate(
            "", xy=(ax_x, 61.2), xytext=(ax_x, 55.2),
            arrowprops=dict(arrowstyle="<->,head_length=0.24,head_width=0.16",
                            color=BLUE, lw=1.1, shrinkA=0.0, shrinkB=0.0),
            zorder=5,
        )
        ax_b.annotate(
            "", xy=(ax_x, 43.4), xytext=(ax_x, 37.4),
            arrowprops=dict(arrowstyle="<->,head_length=0.24,head_width=0.16",
                            color=GREEN_TXT, lw=1.1, shrinkA=0.0, shrinkB=0.0),
            zorder=5,
        )

    # --- Bottom Card: Site-based DNA polymorphism view ---
    bot_card = mpatches.FancyBboxPatch(
        (2.0, 1.5), 96.0, 35.0,
        boxstyle="round,pad=0.5,rounding_size=2.2",
        facecolor=GREY_BG, edgecolor=GREEN, linewidth=0.9, zorder=1,
    )
    ax_b.add_patch(bot_card)
    ax_b.text(5.5, 33.4, "Site-based statistic  (DNA polymorphisms)",
              fontsize=6.8, fontweight="bold", color=GREEN_TXT, ha="left", va="center", zorder=3)

    # Aligned haplotype grid: 4 samples x 6 sites with non-adjacent columns 1, 3, 5
    grid_x0 = 10.5
    grid_y0 = 9.8
    cell_w = 4.8
    cell_h = 4.0
    row_labels = ("0", "1", "2", "3")

    col_m1, col_m2, col_m3 = 1, 3, 5
    site_headers = (
        (col_m1, "m1", BLUE_TXT),
        (col_m2, "m2", GREEN_TXT),
        (col_m3, "m3", ORANGE_TXT),
    )
    for c_idx, sh_lbl, sh_col in site_headers:
        cx = grid_x0 + (c_idx + 0.5) * cell_w
        ax_b.text(cx, grid_y0 + 4.0 * cell_h + 2.2, sh_lbl,
                  fontsize=6.0, fontweight="bold", color=sh_col, ha="center", va="center", zorder=4)

    for r_idx, r_lbl in enumerate(row_labels):
        ry = grid_y0 + (3 - r_idx) * cell_h
        ax_b.text(grid_x0 - 2.3, ry + 0.5 * cell_h, r_lbl,
                  fontsize=6.2, fontweight="bold", color=BLACK, ha="right", va="center", zorder=4)
        for c_idx in range(6):
            cx = grid_x0 + c_idx * cell_w
            is_m1 = (c_idx == col_m1) and (r_idx in (0, 1))
            is_m2 = (c_idx == col_m2) and (r_idx == 1)
            is_m3 = (c_idx == col_m3) and (r_idx in (2, 3))
            if is_m1:
                fc, txt_c, val = BLUE, "white", "1"
            elif is_m2:
                fc, txt_c, val = GREEN_TXT, "white", "1"
            elif is_m3:
                fc, txt_c, val = ORANGE_TXT, "white", "1"
            else:
                fc, txt_c, val = "white", GREY_DARK, "0"

            cell = mpatches.Rectangle((cx, ry), cell_w - 0.5, cell_h - 0.5,
                                      facecolor=fc, edgecolor=GREY_BAND, linewidth=0.45, zorder=3)
            ax_b.add_patch(cell)
            ax_b.text(cx + 0.5 * (cell_w - 0.5), ry + 0.5 * (cell_h - 0.5), val,
                      fontsize=6.0, fontweight="bold" if val == "1" else "normal",
                      color=txt_c, ha="center", va="center", zorder=4)

    # Right side formula & explanation in Bottom Card (clean vertical spacing)
    ax_b.text(46.5, 27.6, "Weighted polymorphic sites:", fontsize=6.4, fontweight="bold",
              color=BLACK, ha="left", va="center")
    ax_b.text(46.5, 20.8, r"$f_{\mathrm{site}}(G) = \sum_{s} w(c_s)$",
              fontsize=7.0, color=GREEN_TXT, ha="left", va="center")
    ax_b.text(46.5, 11.4, "Derived count $c_s$ matches\ndescendant count $n_b$",
              fontsize=6.1, color=GREY_DARK, ha="left", va="center", linespacing=1.22)

    # Bottom takeaway note inside Bottom Card
    ax_b.text(50.0, 4.7, "Site vs branch discrepancies highlight biological signals",
              fontsize=6.0, style="italic", color=GREY_DARK, ha="center", va="center", zorder=4)

    out_path = os.path.join(outdir, "fig61_1_tree_sequence_arg")
    check_and_save(fig, out_path)


if __name__ == "__main__":
    idx_arg = 1
    out_dir = sys.argv[idx_arg] if len(sys.argv) > 1 else "."
    os.makedirs(out_dir, exist_ok=True)
    build_figure(out_dir)