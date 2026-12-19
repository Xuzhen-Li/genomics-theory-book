# FILE: fig47_1_crispr_spacer_memory.py
"""Figure 47.1: The three stages of CRISPR-Cas adaptive immunity and heritable spacer memory.

Schematic drawn for this book from chapter concepts and cited literature
(Refs. 2, 21, 26, 49, 50; not raw empirical data).
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import colors as mcolors
from matplotlib.patches import (
    Ellipse,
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


def _draw_phage(ax, cx, cy, scale=1.0, zorder=5):
    """Draw a minimal bacteriophage icon centered near (cx, cy)."""
    angles = np.linspace(0.0, 2.0 * np.pi, 6, endpoint=False) + np.pi / 6.0
    rx = 0.56 * scale
    ry = 0.62 * scale
    verts = tuple((cx + rx * np.cos(a), cy + ry * np.sin(a)) for a in angles)
    capsid = Polygon(
        verts, closed=True, facecolor=RED_BG, edgecolor=RED, linewidth=1.0, zorder=zorder
    )
    ax.add_patch(capsid)
    t = np.linspace(0.0, 2.0 * np.pi, 40)
    ax.plot(
        cx + 0.28 * scale * np.cos(t),
        cy + 0.22 * scale * np.sin(2.0 * t),
        color=RED_TXT,
        linewidth=0.7,
        zorder=zorder + 1,
    )
    tail_top = cy - ry
    tail_bot = tail_top - 0.62 * scale
    ax.plot((cx, cx), (tail_top, tail_bot), color=RED, linewidth=2.0, zorder=zorder)
    ax.plot(
        (cx - 0.22 * scale, cx + 0.22 * scale),
        (tail_bot, tail_bot),
        color=RED,
        linewidth=1.1,
        zorder=zorder,
    )
    for sign in (-1.0, 1.0):
        ax.plot(
            (cx + sign * 0.16 * scale, cx + sign * 0.46 * scale, cx + sign * 0.54 * scale),
            (tail_bot, tail_bot - 0.12 * scale, tail_bot - 0.30 * scale),
            color=RED,
            linewidth=0.8,
            zorder=zorder,
        )


def _draw_diamond(ax, cx, cy, w=0.34, h=0.56, fc=BLUE, ec=BLUE_DARK, zorder=4):
    verts = (
        (cx, cy + 0.5 * h),
        (cx + 0.5 * w, cy),
        (cx, cy - 0.5 * h),
        (cx - 0.5 * w, cy),
    )
    ax.add_patch(
        Polygon(verts, closed=True, facecolor=fc, edgecolor=ec, linewidth=0.7, zorder=zorder)
    )


def _draw_rbox(ax, x, y, w, h, fc, ec, lw=0.9, rad=0.14, ls="-", zorder=3):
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


def _draw_arrow(ax, p0, p1, color="#3A3A3A", lw=1.0, rad=0.0, style="-|>", ms=7.5, zorder=5):
    arr = FancyArrowPatch(
        p0,
        p1,
        arrowstyle=style,
        mutation_scale=ms,
        color=color,
        linewidth=lw,
        connectionstyle=f"arc3,rad={rad}",
        zorder=zorder,
    )
    ax.add_patch(arr)
    return arr


def _draw_dsdna(ax, x0, x1, y, gap=0.11, color="#555555", lw=0.85, zorder=3):
    ax.plot((x0, x1), (y + gap, y + gap), color=color, linewidth=lw, zorder=zorder)
    ax.plot((x0, x1), (y - gap, y - gap), color=color, linewidth=lw, zorder=zorder)


def _draw_mini_array(ax, x0, y, scale=1.0, zorder=4):
    """Draw a compact chromosomal CRISPR array (Leader + R + New + R + S2 + R + S1 + R)."""
    w_tot = 4.65 * scale
    ax.plot((x0 - 0.12 * scale, x0 + w_tot), (y, y), color="#4A4A4A", linewidth=1.0, zorder=zorder)
    _draw_rbox(
        ax, x0, y - 0.24 * scale, 0.82 * scale, 0.48 * scale,
        GREY_LIGHT, "#555555", lw=0.7, rad=0.07 * scale, zorder=zorder + 1,
    )
    cursor = x0 + 1.02 * scale
    specs = (
        (ORANGE_BG, ORANGE),
        (BLUE_BG, BLUE),
        (GREEN_BG, GREEN),
    )
    for fc, ec in specs:
        _draw_diamond(
            ax, cursor, y, w=0.22 * scale, h=0.40 * scale, fc=BLUE, ec=BLUE_DARK, zorder=zorder + 2
        )
        sx = cursor + 0.18 * scale
        _draw_rbox(
            ax, sx, y - 0.23 * scale, 0.72 * scale, 0.46 * scale,
            fc, ec, lw=0.85, rad=0.06 * scale, zorder=zorder + 1,
        )
        cursor = sx + 0.90 * scale
    _draw_diamond(
        ax, cursor, y, w=0.22 * scale, h=0.40 * scale, fc=BLUE, ec=BLUE_DARK, zorder=zorder + 2
    )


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

    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor=WHITE)

    # Panel letters & titles
    fig.text(0.012, 0.922, "a", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK)
    fig.text(
        0.040, 0.924, "Stage 1: Spacer acquisition (adaptation)",
        fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK,
    )
    fig.text(0.506, 0.922, "b", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK)
    fig.text(
        0.534, 0.924, "Stages 2–3: Expression, interference & inheritance",
        fontsize=8.0, fontweight="bold", va="bottom", ha="left", color=TEXT_DARK,
    )

    # Subtle centre separator line
    sep_ax = fig.add_axes((0.494, 0.04, 0.004, 0.86))
    sep_ax.axis("off")
    sep_ax.plot((0.5, 0.5), (0.0, 1.0), color="#DCDCDC", linewidth=0.7)

    # =========================================================================
    # PANEL (a): Adaptation (spacer acquisition)
    # =========================================================================
    ax_a = fig.add_axes((0.020, 0.035, 0.465, 0.870))
    ax_a.set_xlim((0.0, 10.0))
    ax_a.set_ylim((0.0, 10.0))
    ax_a.axis("off")

    # Subtle host cytoplasm backdrop
    _draw_rbox(
        ax_a, 0.15, 0.22, 9.70, 7.66, "#FAFBFD", "#D7DFE9", lw=0.75, rad=0.25, ls="--", zorder=1
    )
    ax_a.text(
        9.60, 7.56, "Host cell", fontsize=6.2, fontweight="bold", color=GREY_TXT, ha="right", va="center", zorder=4
    )

    # Invading phage docking at top-left
    _draw_phage(ax_a, 1.15, 9.14, scale=0.86, zorder=5)
    ax_a.text(
        1.88, 9.40, "Invading phage", fontsize=6.6, fontweight="bold", color=RED_TXT, ha="left", va="center", zorder=6
    )
    ax_a.text(
        1.88, 8.88, "injects foreign DNA", fontsize=6.2, color=TEXT_DARK, ha="left", va="center", zorder=6
    )
    _draw_arrow(ax_a, (1.15, 7.82), (2.32, 6.72), color=RED, lw=1.05, rad=0.20, ms=7.0, zorder=5)

    # Viral double-stranded DNA with Protospacer + PAM
    y_dna = 6.62
    _draw_dsdna(ax_a, 2.48, 9.45, y_dna, gap=0.10, color="#555555", lw=0.95, zorder=3)
    _draw_rbox(ax_a, 4.10, y_dna - 0.36, 2.55, 0.72, ORANGE_BG, ORANGE, lw=1.2, rad=0.10, zorder=4)
    ax_a.text(
        5.375, y_dna, "Protospacer", fontsize=6.6, fontweight="bold", color=ORANGE_TXT,
        ha="center", va="center", zorder=6,
    )
    _draw_rbox(ax_a, 6.70, y_dna - 0.36, 1.15, 0.72, RED_BG, RED, lw=1.2, rad=0.10, zorder=4)
    ax_a.text(
        7.275, y_dna, "PAM", fontsize=6.6, fontweight="bold", color=RED_TXT,
        ha="center", va="center", zorder=6,
    )
    ax_a.text(
        5.375, 7.34, "Foreign viral DNA", fontsize=6.3, color=TEXT_DARK, ha="center", va="bottom", zorder=6
    )
    ax_a.text(
        7.38, 8.98,
        "PAM selection:\n5'-NGG-3' ($\\it{S.\\ pyogenes}$ Cas9) " + _cite(49),
        fontsize=6.1, color=RED_TXT, ha="center", va="center", zorder=6,
    )
    _draw_arrow(ax_a, (7.32, 8.24), (7.275, 7.08), color=RED_TXT, lw=0.85, rad=0.0, ms=6.0, zorder=5)

    # Capture arrow into Cas1-Cas2 complex
    _draw_arrow(ax_a, (5.375, 6.18), (5.375, 5.14), color=ORANGE_TXT, lw=1.15, rad=0.0, ms=7.5, zorder=5)
    ax_a.text(
        5.64, 5.68, "Free 3'-OH ends " + _cite(50) + "\n(PAM excluded)",
        fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6,
    )

    # Cas1-Cas2 integrase complex
    y_cas = 4.38
    ax_a.add_patch(
        Ellipse((4.20, y_cas), 1.65, 1.12, facecolor=PURPLE_BG, edgecolor=PURPLE, linewidth=1.0, zorder=3)
    )
    ax_a.add_patch(
        Ellipse((6.55, y_cas), 1.65, 1.12, facecolor=PURPLE_BG, edgecolor=PURPLE, linewidth=1.0, zorder=3)
    )
    _draw_rbox(ax_a, 4.73, y_cas - 0.36, 1.29, 0.72, "#DDDCEE", PURPLE, lw=0.95, rad=0.16, zorder=4)
    _draw_rbox(ax_a, 4.37, y_cas - 0.16, 2.01, 0.32, ORANGE_BG, ORANGE, lw=1.0, rad=0.06, zorder=5)
    ax_a.text(
        5.375, y_cas, "Protospacer", fontsize=6.0, fontweight="bold", color=ORANGE_TXT,
        ha="center", va="center", zorder=6,
    )
    ax_a.text(
        1.82, y_cas + 0.08, "Cas1–Cas2\nintegrase\ncomplex " + _cite(50),
        fontsize=6.4, fontweight="bold", color=PURPLE, ha="center", va="center", zorder=6,
    )
    _draw_arrow(ax_a, (2.94, y_cas), (3.35, y_cas), color=PURPLE, lw=0.85, ms=6.0, zorder=5)

    # Integration arrow to leader-proximal end of CRISPR array
    _draw_arrow(ax_a, (4.80, 3.78), (3.52, 2.72), color=ORANGE_TXT, lw=1.25, rad=0.20, ms=8.0, zorder=5)
    ax_a.text(
        5.42, 3.26, "Polarised insertion at\nleader-proximal repeat " + _cite(21, 50),
        fontsize=6.1, color=TEXT_DARK, ha="left", va="center", zorder=6,
    )

    # Host chromosomal CRISPR array
    y_arr = 2.04
    ax_a.plot((0.35, 9.65), (y_arr, y_arr), color="#4A4A4A", linewidth=1.25, zorder=2)

    _draw_rbox(ax_a, 0.55, y_arr - 0.38, 1.38, 0.76, GREY_LIGHT, "#555555", lw=0.9, rad=0.09, zorder=3)
    ax_a.text(1.24, y_arr, "Leader", fontsize=6.4, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6)

    _draw_diamond(ax_a, 2.30, y_arr, w=0.34, h=0.62, fc=BLUE, ec=BLUE_DARK, zorder=4)
    _draw_rbox(ax_a, 2.58, y_arr - 0.48, 1.84, 0.96, WHITE, ORANGE, lw=0.8, rad=0.10, ls="--", zorder=2)
    _draw_rbox(ax_a, 2.68, y_arr - 0.36, 1.64, 0.72, ORANGE_BG, ORANGE, lw=1.25, rad=0.08, zorder=3)
    ax_a.text(
        3.50, y_arr, "New", fontsize=6.6, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6
    )

    _draw_diamond(ax_a, 4.78, y_arr, w=0.34, h=0.62, fc=BLUE, ec=BLUE_DARK, zorder=4)
    _draw_rbox(ax_a, 5.14, y_arr - 0.36, 1.32, 0.72, BLUE_BG, BLUE, lw=1.0, rad=0.08, zorder=3)
    ax_a.text(5.80, y_arr, "S2", fontsize=6.5, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=6)

    _draw_diamond(ax_a, 6.82, y_arr, w=0.34, h=0.62, fc=BLUE, ec=BLUE_DARK, zorder=4)
    _draw_rbox(ax_a, 7.18, y_arr - 0.36, 1.32, 0.72, GREEN_BG, GREEN, lw=1.0, rad=0.08, zorder=3)
    ax_a.text(7.84, y_arr, "S1", fontsize=6.5, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6)

    _draw_diamond(ax_a, 8.86, y_arr, w=0.34, h=0.62, fc=BLUE, ec=BLUE_DARK, zorder=4)
    ax_a.text(9.35, y_arr, "...", fontsize=7.5, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6)

    # Chronological order bar & legend below array
    _draw_arrow(ax_a, (2.70, 1.15), (8.45, 1.15), color=GREY_TXT, lw=0.85, ms=6.0, zorder=5)
    ax_a.text(2.58, 1.15, "Newest", fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="right", va="center", zorder=6)
    ax_a.text(8.58, 1.15, "Oldest", fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)

    _draw_diamond(ax_a, 0.65, 0.58, w=0.26, h=0.40, fc=BLUE, ec=BLUE_DARK, zorder=4)
    ax_a.text(0.95, 0.58, "Repeat", fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)
    _draw_rbox(ax_a, 2.40, 0.42, 0.40, 0.32, ORANGE_BG, ORANGE, lw=0.9, rad=0.05, zorder=4)
    ax_a.text(2.94, 0.58, "New spacer", fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)
    _draw_rbox(ax_a, 5.25, 0.42, 0.40, 0.32, BLUE_BG, BLUE, lw=0.9, rad=0.05, zorder=4)
    ax_a.text(5.78, 0.58, "Prior spacers (memory)", fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)

    # =========================================================================
    # PANEL (b): Expression, interference & vertical inheritance
    # =========================================================================
    ax_b = fig.add_axes((0.515, 0.035, 0.465, 0.870))
    ax_b.set_xlim((0.0, 10.0))
    ax_b.set_ylim((0.0, 10.0))
    ax_b.axis("off")

    # -------------------------------------------------------------------------
    # Band 1: Stage 2 — Expression & crRNA processing
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 7.36, 9.70, 2.48, "#F6F9FC", "#C9D7E8", lw=0.8, rad=0.18, zorder=1)
    ax_b.text(
        0.42, 9.54, "2. Expression & crRNA processing " + _cite(26),
        fontsize=6.7, fontweight="bold", color=BLUE_DARK, ha="left", va="center", zorder=6,
    )

    _draw_mini_array(ax_b, 0.45, 8.84, scale=0.86, zorder=3)
    ax_b.text(0.80, 8.84, "L", fontsize=6.0, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6)

    _draw_arrow(ax_b, (2.40, 8.54), (2.40, 8.06), color=BLUE_DARK, lw=0.95, ms=6.5, zorder=5)
    ax_b.text(2.60, 8.30, "Transcription", fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)

    y_pre = 7.82
    ax_b.plot((0.62, 4.38), (y_pre, y_pre), color=BLUE_DARK, linewidth=1.1, zorder=3)
    for sx, col in ((1.06, ORANGE), (2.10, BLUE), (3.14, GREEN)):
        ax_b.plot((sx, sx + 0.64), (y_pre, y_pre), color=col, linewidth=2.8, solid_capstyle="butt", zorder=4)
    ax_b.text(0.62, 7.56, "pre-crRNA", fontsize=6.0, color=TEXT_DARK, ha="left", va="center", zorder=6)

    _draw_arrow(ax_b, (4.58, 7.94), (5.92, 8.34), color=BLUE_DARK, lw=1.0, rad=-0.10, ms=7.0, zorder=5)
    ax_b.text(5.24, 8.46, "Processing", fontsize=6.0, color=TEXT_DARK, ha="center", va="bottom", zorder=6)

    crrna_specs = (
        (8.98, ORANGE),
        (8.46, BLUE),
        (7.94, GREEN),
    )
    for ry, col in crrna_specs:
        ax_b.plot((6.24, 6.72), (ry, ry), color=BLUE_DARK, linewidth=1.3, zorder=4)
        ax_b.plot((6.72, 7.62), (ry, ry), color=col, linewidth=2.5, solid_capstyle="butt", zorder=4)
        for tx in np.linspace(6.82, 7.52, 5):
            ax_b.plot((tx, tx), (ry, ry - 0.12), color=col, linewidth=0.75, zorder=4)
    ax_b.text(
        8.76, 8.48, "Mature\nshort crRNAs", fontsize=6.2, fontweight="bold",
        color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    # Crisp shafted vertical connector between Band 1 and Band 2
    _draw_arrow(ax_b, (7.18, 7.34), (7.18, 6.86), color=ORANGE_TXT, lw=1.2, ms=7.5, zorder=5)

    # -------------------------------------------------------------------------
    # Band 2: Stage 3 — Interference (re-infection)
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 3.60, 9.70, 3.24, "#FDF7F6", "#E5C6C4", lw=0.8, rad=0.18, zorder=1)
    ax_b.text(
        0.42, 6.52, "3. Interference upon viral re-encounter " + _cite(2, 26),
        fontsize=6.6, fontweight="bold", color=RED_TXT, ha="left", va="center", zorder=6,
    )

    # Cas effector capsule + crRNA paired with target viral DNA
    _draw_rbox(ax_b, 0.42, 4.40, 4.86, 1.72, PURPLE_BG, PURPLE, lw=1.0, rad=0.35, zorder=2)
    ax_b.text(
        0.70, 5.84, "Cas effector + crRNA", fontsize=6.2, fontweight="bold", color=PURPLE,
        ha="left", va="center", zorder=6,
    )

    y_guide = 5.42
    ax_b.plot((0.88, 1.44), (y_guide, y_guide), color=BLUE_DARK, linewidth=1.3, zorder=4)
    ax_b.plot((1.44, 3.30), (y_guide, y_guide), color=ORANGE, linewidth=2.4, zorder=4)

    y_targ = 4.90
    _draw_dsdna(ax_b, 0.64, 5.06, y_targ, gap=0.10, color="#4A4A4A", lw=0.9, zorder=3)
    _draw_rbox(ax_b, 1.44, y_targ - 0.17, 1.86, 0.34, ORANGE_BG, ORANGE, lw=0.95, rad=0.05, zorder=4)
    _draw_rbox(ax_b, 3.35, y_targ - 0.17, 0.88, 0.34, RED_BG, RED, lw=0.95, rad=0.05, zorder=4)
    ax_b.text(3.79, y_targ, "PAM", fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=6)

    for bx in np.linspace(1.58, 3.16, 8):
        ax_b.plot((bx, bx), (y_targ + 0.17, y_guide - 0.04), color=ORANGE_TXT, linewidth=0.75, zorder=4)

    # Opposing red cleavage carets on top and bottom strands
    ax_b.scatter((2.78,), (y_targ + 0.25,), marker="v", s=16, color=RED, zorder=6)
    ax_b.scatter((2.78,), (y_targ - 0.25,), marker="^", s=16, color=RED, zorder=6)

    ax_b.text(
        2.85, 3.98, "Self–nonself discrimination via PAM " + _cite(26),
        fontsize=6.0, color=TEXT_DARK, ha="center", va="center", zorder=6,
    )

    # Wide clean cleavage transition gap
    _draw_arrow(ax_b, (5.45, 5.14), (7.05, 5.14), color=RED, lw=1.2, ms=7.5, zorder=5)
    ax_b.text(
        6.25, 5.42, "Cleavage\n" + _cite(2),
        fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="bottom", zorder=6,
    )

    _draw_rbox(ax_b, 7.22, 4.40, 2.38, 1.72, WHITE, RED, lw=0.85, rad=0.14, zorder=2)
    _draw_dsdna(ax_b, 7.38, 8.20, 5.54, gap=0.08, color=RED_TXT, lw=0.9, zorder=4)
    _draw_dsdna(ax_b, 8.54, 9.40, 5.44, gap=0.08, color=RED_TXT, lw=0.9, zorder=4)
    _draw_dsdna(ax_b, 7.56, 8.26, 4.90, gap=0.08, color=ORANGE_TXT, lw=0.9, zorder=4)
    _draw_dsdna(ax_b, 8.60, 9.36, 4.98, gap=0.08, color="#666666", lw=0.9, zorder=4)
    ax_b.text(
        8.41, 3.98, "Matching viral DNA\ndegraded", fontsize=6.0, fontweight="bold",
        color=RED_TXT, ha="center", va="center", zorder=6,
    )

    # -------------------------------------------------------------------------
    # Band 3: Vertical inheritance of expanded CRISPR array
    # -------------------------------------------------------------------------
    _draw_rbox(ax_b, 0.15, 0.22, 9.70, 3.06, GREEN_BG, "#9AD5C2", lw=0.8, rad=0.18, zorder=1)
    ax_b.text(
        0.42, 2.98, "Vertical inheritance of expanded array " + _cite(2, 21),
        fontsize=6.7, fontweight="bold", color=GREEN_TXT, ha="left", va="center", zorder=6,
    )

    # Parent bacterial cell
    _draw_rbox(ax_b, 0.38, 1.00, 2.48, 1.48, WHITE, GREEN_TXT, lw=1.1, rad=0.52, zorder=2)
    ax_b.add_patch(
        Ellipse((1.62, 1.74), 1.94, 0.88, facecolor="none", edgecolor=GREY_BAND, linewidth=0.85, zorder=3)
    )
    _draw_mini_array(ax_b, 0.78, 1.74, scale=0.36, zorder=4)
    ax_b.text(1.62, 0.58, "Parent cell", fontsize=6.2, fontweight="bold", color=TEXT_DARK, ha="center", va="center", zorder=6)

    # Bifurcating division arrows framing "Cell division"
    _draw_arrow(ax_b, (2.94, 2.02), (4.42, 2.38), color=GREEN_TXT, lw=1.1, rad=-0.16, ms=7.0, zorder=5)
    _draw_arrow(ax_b, (2.94, 1.46), (4.42, 1.08), color=GREEN_TXT, lw=1.1, rad=0.16, ms=7.0, zorder=5)
    ax_b.text(3.68, 1.74, "Cell\ndivision", fontsize=6.0, color=GREEN_TXT, fontweight="bold", ha="center", va="center", zorder=6)

    # Two daughter cells with inherited orange-spacer array
    for dy in (2.26, 1.08):
        _draw_rbox(ax_b, 4.50, dy - 0.45, 2.22, 0.90, WHITE, GREEN_TXT, lw=1.0, rad=0.36, zorder=2)
        ax_b.add_patch(
            Ellipse((5.61, dy), 1.72, 0.56, facecolor="none", edgecolor=GREY_BAND, linewidth=0.75, zorder=3)
        )
        _draw_mini_array(ax_b, 4.86, dy, scale=0.32, zorder=4)

    ax_b.text(
        8.26, 1.68, "Progeny inherit\nnew spacer &\nphage resistance",
        fontsize=6.1, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6,
    )

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_path = os.path.join(outdir, "fig47_1_crispr_spacer_memory")
    check_and_save(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    main()