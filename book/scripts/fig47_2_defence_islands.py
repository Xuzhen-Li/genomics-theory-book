# FILE: fig47_2_defence_islands.py
"""Figure 47.2: Clustering of diverse anti-phage defence systems in prokaryotic defence islands.

Schematic drawn for this book from chapter concepts and cited literature
(Refs. 8, 16, 32, 38, 63, 64; not raw empirical data).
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
    FancyArrowPatch,
    FancyBboxPatch,
    Polygon,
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


def _draw_gene(ax, x, y, w, h, fc, ec, direction=1, lw=0.95, ls="-", zorder=4):
    """Draw a directional gene-arrow pentagon centered vertically on y."""
    tip = min(0.24, 0.35 * w)
    half = 0.5 * h
    if direction >= 0:
        verts = (
            (x, y - half),
            (x + w - tip, y - half),
            (x + w, y),
            (x + w - tip, y + half),
            (x, y + half),
        )
    else:
        verts = (
            (x + w, y - half),
            (x + tip, y - half),
            (x, y),
            (x + tip, y + half),
            (x + w, y + half),
        )
    poly = Polygon(
        verts, closed=True, facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder
    )
    ax.add_patch(poly)
    return poly


def _draw_arrow(ax, p0, p1, color="#3A3A3A", lw=1.0, rad=0.0, ms=7.0, zorder=5):
    arr = FancyArrowPatch(
        p0,
        p1,
        arrowstyle="-|>",
        mutation_scale=ms,
        color=color,
        linewidth=lw,
        connectionstyle=f"arc3,rad={rad}",
        zorder=zorder,
    )
    ax.add_patch(arr)
    return arr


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
    fig.text(0.012, 0.922, "a", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK)
    fig.text(
        0.040, 0.924, "Prokaryotic genomic defence island",
        fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK,
    )
    fig.text(0.506, 0.922, "b", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK)
    fig.text(
        0.534, 0.924, "Guilt-by-association discovery pipeline",
        fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK,
    )

    # Subtle centre separator line
    sep_ax = fig.add_axes((0.494, 0.04, 0.004, 0.86))
    sep_ax.axis("off")
    sep_ax.plot((0.5, 0.5), (0.0, 1.0), color="#DCDCDC", linewidth=0.7)

    # =========================================================================
    # PANEL (a): Bacterial genomic defence island
    # =========================================================================
    ax_a = fig.add_axes((0.020, 0.035, 0.465, 0.870))
    ax_a.set_xlim((0.0, 10.0))
    ax_a.set_ylim((0.0, 10.0))
    ax_a.axis("off")

    # Defence island shaded container
    _draw_rbox(
        ax_a, 1.05, 5.76, 7.90, 3.20, "#F6F9FC", BLUE, lw=0.9, rad=0.18, ls="--", zorder=1
    )
    ax_a.text(
        5.00, 9.36, "Bacterial genomic defence island " + _cite(16),
        fontsize=7.0, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=6,
    )

    # Chromosomal backbone
    y_chr = 7.46
    ax_a.plot((0.15, 9.85), (y_chr, y_chr), color="#4A4A4A", linewidth=1.3, zorder=2)

    # Flanking core-genome housekeeping genes
    _draw_gene(ax_a, 0.22, y_chr, 0.68, 0.54, GREY_LIGHT, GREY_TXT, direction=1, lw=0.8, zorder=4)
    _draw_gene(ax_a, 9.10, y_chr, 0.68, 0.54, GREY_LIGHT, GREY_TXT, direction=-1, lw=0.8, zorder=4)
    ax_a.text(0.56, 6.72, "Core", fontsize=6.0, color=GREY_TXT, ha="center", va="center", zorder=6)
    ax_a.text(9.44, 6.72, "Core", fontsize=6.0, color=GREY_TXT, ha="center", va="center", zorder=6)

    # Co-localised systems inside the defence island
    _draw_gene(ax_a, 1.20, y_chr, 0.68, 0.62, GREY_BG, "#555555", direction=1, lw=0.9, zorder=4)
    ax_a.text(1.54, 8.24, "MGE", fontsize=6.2, fontweight="bold", color="#3A3A3A", ha="center", va="center", zorder=6)

    _draw_gene(ax_a, 2.02, y_chr, 0.58, 0.66, BLUE_BG, BLUE, direction=1, lw=1.0, zorder=4)
    _draw_gene(ax_a, 2.64, y_chr, 0.58, 0.66, BLUE_BG, BLUE, direction=1, lw=1.0, zorder=4)
    ax_a.text(2.62, 8.24, "RM", fontsize=6.4, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=6)

    _draw_gene(ax_a, 3.36, y_chr, 0.46, 0.62, PURPLE_BG, PURPLE, direction=1, lw=1.0, zorder=4)
    _draw_gene(ax_a, 3.85, y_chr, 0.46, 0.62, PURPLE_BG, PURPLE, direction=1, lw=1.0, zorder=4)
    ax_a.text(3.84, 8.24, "TA", fontsize=6.4, fontweight="bold", color=PURPLE, ha="center", va="center", zorder=6)

    _draw_gene(ax_a, 4.46, y_chr, 0.64, 0.66, GREEN_BG, GREEN_TXT, direction=1, lw=1.05, ls="--", zorder=4)
    ax_a.text(4.75, y_chr, "?", fontsize=7.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6)
    ax_a.text(4.52, 6.46, "Candidate", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6)

    _draw_gene(ax_a, 5.26, y_chr, 0.70, 0.66, RED_BG, RED, direction=1, lw=1.0, zorder=4)
    ax_a.text(5.61, 8.24, "Abi", fontsize=6.4, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=6)

    _draw_gene(ax_a, 6.14, y_chr, 0.72, 0.66, ORANGE_BG, ORANGE, direction=1, lw=1.0, zorder=4)
    _draw_gene(ax_a, 6.90, y_chr, 0.76, 0.66, ORANGE_BG, ORANGE, direction=1, lw=1.0, zorder=4)
    ax_a.text(6.90, 8.24, "c-oligo", fontsize=6.4, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6)
    ax_a.text(
        7.24, 6.42, "STING / cGAS " + _cite(63, 64),
        fontsize=6.0, color=ORANGE_TXT, ha="center", va="center", zorder=6,
    )

    _draw_gene(ax_a, 7.86, y_chr, 0.86, 0.62, GREY_BG, "#555555", direction=-1, lw=0.9, zorder=4)
    ax_a.text(8.29, 8.24, "MGE", fontsize=6.2, fontweight="bold", color="#3A3A3A", ha="center", va="center", zorder=6)

    # Compact two-column system legend with clean internal margins
    _draw_rbox(ax_a, 0.18, 3.65, 9.64, 1.80, "#FAFAFA", "#D8D8D8", lw=0.7, rad=0.14, zorder=2)
    legend_left = (
        (5.05, BLUE_BG, BLUE, "RM: Restriction–modification"),
        (4.50, PURPLE_BG, PURPLE, "TA: Toxin–antitoxin"),
        (3.95, RED_BG, RED, "Abi: Abortive infection"),
    )
    for ly, fc, ec, lbl in legend_left:
        _draw_gene(ax_a, 0.36, ly, 0.40, 0.28, fc, ec, direction=1, lw=0.8, zorder=4)
        ax_a.text(0.88, ly, lbl, fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)

    legend_right = (
        (5.05, ORANGE_BG, ORANGE, "c-oligo: Cyclic-oligonucleotide"),
        (4.50, GREY_BG, "#555555", "MGE: Mobile genetic element"),
        (3.95, GREEN_BG, GREEN_TXT, "?: Adjacent unknown gene"),
    )
    for ly, fc, ec, lbl in legend_right:
        ls_val = "--" if fc == GREEN_BG else "-"
        _draw_gene(ax_a, 4.92, ly, 0.40, 0.28, fc, ec, direction=1, lw=0.8, ls=ls_val, zorder=4)
        ax_a.text(5.44, ly, lbl, fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)

    # Two competing explanations for clustering (Ref. 16)
    ax_a.text(
        0.25, 3.22, "Proposed explanations for island clustering " + _cite(16),
        fontsize=6.7, fontweight="bold", color=TEXT_DARK, ha="left", va="center", zorder=6,
    )
    _draw_rbox(ax_a, 0.20, 1.15, 4.62, 1.72, GREEN_BG, GREEN, lw=0.85, rad=0.14, zorder=2)
    ax_a.text(
        2.51, 2.52, "Functional cooperation",
        fontsize=6.5, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6,
    )
    ax_a.text(
        2.51, 1.76, "Co-localised defences act\nsynergistically against phages",
        fontsize=6.1, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )
    _draw_rbox(ax_a, 5.18, 1.15, 4.62, 1.72, ORANGE_BG, ORANGE, lw=0.85, rad=0.14, zorder=2)
    ax_a.text(
        7.49, 2.52, "Genomic-sink accumulation",
        fontsize=6.5, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6,
    )
    ax_a.text(
        7.49, 1.76, "Nonadaptive clustering via HGT\nand addictive TA systems",
        fontsize=6.1, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    ax_a.text(
        5.00, 0.56,
        "Note: CRISPR–Cas generally does not cluster in defence islands " + _cite(16) + ".",
        fontsize=6.0, color=GREY_TXT, ha="center", va="center", zorder=6,
    )

    # =========================================================================
    # PANEL (b): Guilt-by-association discovery pipeline
    # =========================================================================
    ax_b = fig.add_axes((0.515, 0.035, 0.465, 0.870))
    ax_b.set_xlim((0.0, 10.0))
    ax_b.set_ylim((0.0, 10.0))
    ax_b.axis("off")

    # -------------------------------------------------------------------------
    # Step 1: Comparative genome scan
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 7.68, 9.70, 2.16, "#F5F8FC", BLUE, lw=0.85, rad=0.16, zorder=1)
    ax_b.text(
        0.42, 9.52, "1. Comparative genome scan " + _cite(8, 16, 38),
        fontsize=6.6, fontweight="bold", color=BLUE_DARK, ha="left", va="center", zorder=6,
    )
    ax_b.text(
        0.42, 8.48, "Predict unknown genes (?) recurrently\nadjacent to known defence anchors",
        fontsize=6.1, color=TEXT_DARK, ha="left", va="center", zorder=6,
    )
    # Mini 3-genome synteny inset positioned below title band
    _draw_rbox(ax_b, 6.20, 7.82, 3.42, 1.38, WHITE, "#BFCFE0", lw=0.7, rad=0.10, zorder=2)
    track_specs = (
        (8.92, BLUE_BG, BLUE, 1),
        (8.51, PURPLE_BG, PURPLE, 1),
        (8.10, RED_BG, RED, -1),
    )
    for ty, afc, aec, adir in track_specs:
        ax_b.plot((6.38, 9.44), (ty, ty), color="#777777", linewidth=0.75, zorder=3)
        _draw_gene(ax_b, 6.50, ty, 0.80, 0.25, afc, aec, direction=adir, lw=0.75, zorder=4)
        _draw_gene(ax_b, 7.44, ty, 0.72, 0.25, GREEN_BG, GREEN_TXT, direction=1, lw=0.85, ls="--", zorder=4)
        _draw_gene(ax_b, 8.30, ty, 0.90, 0.25, GREY_LIGHT, GREY_TXT, direction=1, lw=0.65, zorder=4)
    _draw_rbox(ax_b, 7.36, 7.91, 0.88, 1.20, "none", GREEN_TXT, lw=0.7, rad=0.05, ls=":", zorder=5)

    _draw_arrow(ax_b, (3.10, 7.65), (3.10, 7.22), color=BLUE_DARK, lw=1.1, ms=7.0, zorder=5)

    # -------------------------------------------------------------------------
    # Step 2: Candidate selection & cloning
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 5.18, 9.70, 2.00, PURPLE_BG, PURPLE, lw=0.85, rad=0.16, zorder=1)
    ax_b.text(
        0.42, 6.88, "2. Candidate selection & cloning " + _cite(8, 32, 38),
        fontsize=6.6, fontweight="bold", color=PURPLE, ha="left", va="center", zorder=6,
    )
    ax_b.text(
        0.42, 5.92, "Select novel operons (e.g. NTPases " + _cite(38) + ",\neukaryotic-like domains " + _cite(32) + ")",
        fontsize=6.1, color=TEXT_DARK, ha="left", va="center", zorder=6,
    )
    _draw_rbox(ax_b, 6.20, 5.32, 3.42, 1.24, WHITE, "#C8C5DF", lw=0.7, rad=0.10, zorder=2)
    px, py = 7.22, 5.94
    ax_b.add_patch(Circle((px, py), 0.42, facecolor="none", edgecolor=PURPLE, linewidth=1.35, zorder=3))
    ang = np.linspace(-0.45, 1.25, 30)
    ax_b.plot(px + 0.42 * np.cos(ang), py + 0.42 * np.sin(ang), color=GREEN_TXT, linewidth=2.8, zorder=4)
    ax_b.text(8.62, 5.94, "Cloned\noperon", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (3.10, 5.15), (3.10, 4.72), color=PURPLE, lw=1.1, ms=7.0, zorder=5)

    # -------------------------------------------------------------------------
    # Step 3: Heterologous reconstitution in E. coli
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 2.68, 9.70, 2.00, GREEN_BG, GREEN, lw=0.85, rad=0.16, zorder=1)
    ax_b.text(
        0.42, 4.38, "3. Heterologous reconstitution " + _cite(8, 38),
        fontsize=6.6, fontweight="bold", color=GREEN_TXT, ha="left", va="center", zorder=6,
    )
    ax_b.text(
        0.42, 3.42, "Express candidate defence loci in\nphage-sensitive $\\it{Escherichia\\ coli}$",
        fontsize=6.1, color=TEXT_DARK, ha="left", va="center", zorder=6,
    )
    _draw_rbox(ax_b, 6.20, 2.82, 3.42, 1.24, WHITE, "#AEDAC9", lw=0.7, rad=0.10, zorder=2)
    _draw_rbox(ax_b, 6.52, 3.04, 2.78, 0.80, GREEN_BG, GREEN_TXT, lw=1.0, rad=0.36, zorder=3)
    ax_b.add_patch(Circle((7.12, 3.44), 0.22, facecolor=WHITE, edgecolor=PURPLE, linewidth=1.0, zorder=4))
    ax_b.text(8.22, 3.44, "$\\it{E.\\ coli}$", fontsize=6.3, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (3.10, 2.65), (3.10, 2.22), color=GREEN_TXT, lw=1.1, ms=7.0, zorder=5)

    # -------------------------------------------------------------------------
    # Step 4: Phage-infection assay & validation
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 0.18, 9.70, 2.00, ORANGE_BG, ORANGE, lw=0.85, rad=0.16, zorder=1)
    ax_b.text(
        0.42, 1.88, "4. Phage-infection assays " + _cite(8, 32, 38),
        fontsize=6.6, fontweight="bold", color=ORANGE_TXT, ha="left", va="center", zorder=6,
    )
    ax_b.text(
        0.42, 0.94,
        "Verify anti-phage activity:\n21 systems " + _cite(32) + "; NTPases " + _cite(38) + ";\nSTING / cGAS " + _cite(63, 64),
        fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6,
    )

    # Mini serial-dilution plaque spot assay inset below title band
    _draw_rbox(ax_b, 6.20, 0.30, 3.42, 1.30, WHITE, "#E2C3A3", lw=0.7, rad=0.10, zorder=2)
    ax_b.text(8.32, 1.43, "Phage dilution", fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6)
    ax_b.text(6.68, 1.05, "Ctrl", fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=6)
    ax_b.text(6.68, 0.58, "+Sys", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6)

    _draw_rbox(ax_b, 7.18, 0.88, 2.30, 0.34, "#EDE8D8", "#C8BFA6", lw=0.55, rad=0.05, zorder=3)
    _draw_rbox(ax_b, 7.18, 0.41, 2.30, 0.34, "#EDE8D8", "#C8BFA6", lw=0.55, rad=0.05, zorder=3)

    xs_dil = (7.48, 8.01, 8.54, 9.07)
    ctrl_radii = (0.125, 0.110, 0.088, 0.068)
    for x_pos, rad_val in zip(xs_dil, ctrl_radii):
        jitter = float(rng.uniform(-0.005, 0.005))
        ax_b.add_patch(
            Circle((x_pos + jitter, 1.05), rad_val, facecolor=RED_BG, edgecolor=RED, linewidth=0.65, zorder=4)
        )
    ax_b.add_patch(
        Circle((7.48, 0.58), 0.056, facecolor=ORANGE_BG, edgecolor=ORANGE_TXT, linewidth=0.65, zorder=4)
    )
    for x_pos in (8.01, 8.54, 9.07):
        ax_b.add_patch(
            Circle((x_pos, 0.58), 0.028, facecolor=GREEN_BG, edgecolor=GREEN_TXT, linewidth=0.55, zorder=4)
        )

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_path = os.path.join(outdir, "fig47_2_defence_islands")
    check_and_save(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    main()