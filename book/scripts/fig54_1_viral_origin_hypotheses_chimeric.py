# FILE: fig54_1_viral_origin_hypotheses_chimeric.py
"""Figure 54.1: Three classical hypotheses and chimeric recruitment for viral origins.

Schematic diagram drawn from Chapter 54 concepts and cited literature
(refs. 10, 21, 23, 24, 25, 27, 32). Not raw empirical data.
"""

import argparse
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

MM = 1.0 / 25.4

# House palette (Nature-like, WCAG >= 4.5:1 verified text tones)
BLUE = "#1F72AE"
BLUE_TXT = "#165585"
BLUE_BG = "#DEE4F0"

ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
ORANGE_BG = "#FDF3E7"

GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
GREEN_BG = "#EDF8F4"

RED = "#CC312C"
RED_TXT = "#A1201C"
RED_BG = "#F6DEDE"

PURPLE = "#595594"
PURPLE_TXT = "#454178"
PURPLE_BG = "#EEEBF7"

DARK_TXT = "#1F1F1F"
GREY_TXT = "#595959"
GREY_BAND = "#BFBFBF"
GREY_BG = "#F2F2F2"
WHITE = "#FFFFFF"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _configure_style():
    plt.rcParams["font.family"] = ["Liberation Sans", "DejaVu Sans"]
    plt.rcParams["font.size"] = 7.0
    plt.rcParams["axes.titlesize"] = 8.0
    plt.rcParams["axes.labelsize"] = 8.0
    plt.rcParams["xtick.labelsize"] = 7.0
    plt.rcParams["ytick.labelsize"] = 7.0
    plt.rcParams["legend.fontsize"] = 6.5
    plt.rcParams["axes.linewidth"] = 0.5
    plt.rcParams["axes.grid"] = False
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["savefig.dpi"] = 300
    available = set(f.name for f in font_manager.fontManager.ttflist)
    if "Liberation Sans" in available:
        plt.rcParams["mathtext.fontset"] = "custom"
        plt.rcParams["mathtext.rm"] = "Liberation Sans"
        plt.rcParams["mathtext.it"] = "Liberation Sans:italic"
        plt.rcParams["mathtext.bf"] = "Liberation Sans:bold"
    else:
        plt.rcParams["mathtext.fontset"] = "dejavusans"


def _rel_luminance(rgb):
    r_c, g_c, b_c = rgb
    lin = []
    for ch in (r_c, g_c, b_c):
        if ch <= 0.03928:
            lin.append(ch / 12.92)
        else:
            lin.append(((ch + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = lin
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _blend_over(fg_rgba, bg_rgb):
    fr, fg, fb, fa = fg_rgba
    br, bg, bb = bg_rgb
    return (
        fr * fa + br * (1.0 - fa),
        fg * fa + bg * (1.0 - fa),
        fb * fa + bb * (1.0 - fa),
    )


def _contrast_ratio(fg_rgb, bg_rgb):
    l1 = _rel_luminance(fg_rgb)
    l2 = _rel_luminance(bg_rgb)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _estimate_bg_rgb(txt, bbox, renderer):
    bg = (1.0, 1.0, 1.0)
    ax = txt.axes
    if ax is not None:
        cx = 0.5 * (bbox.x0 + bbox.x1)
        cy = 0.5 * (bbox.y0 + bbox.y1)
        patches_sorted = sorted(ax.patches, key=lambda p: p.get_zorder())
        for patch in patches_sorted:
            if not patch.get_visible():
                continue
            if isinstance(patch, mpatches.FancyArrowPatch):
                continue
            if not patch.get_fill():
                continue
            fc = patch.get_facecolor()
            _, _, _, fa = fc
            if fa <= 0.01:
                continue
            pb = patch.get_window_extent(renderer=renderer)
            if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
                bg = _blend_over(fc, bg)
    bp = txt.get_bbox_patch()
    if bp is not None and bp.get_visible():
        fc = bp.get_facecolor()
        _, _, _, fa = fc
        if fa > 0.01:
            bg = _blend_over(fc, bg)
    return bg


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fx0, fy0, fx1, fy1 = fig.bbox.extents

    seen = set()
    entries = []

    def _add_text(txt, is_internal=False):
        tid = id(txt)
        if tid in seen:
            return
        seen.add(tid)
        if not txt.get_visible():
            return
        content = txt.get_text().strip()
        if not content:
            return
        bbox = txt.get_window_extent(renderer=renderer)
        if bbox.width <= 0.0 or bbox.height <= 0.0:
            return
        entries.append((txt, bbox, is_internal))

    for txt in fig.texts:
        _add_text(txt, is_internal=False)

    for ax in fig.axes:
        for txt in ax.texts:
            _add_text(txt, is_internal=bool(ax.axison))
        for txt in (ax.title, ax._left_title, ax._right_title, ax.xaxis.label, ax.yaxis.label):
            _add_text(txt, is_internal=False)
        if ax.axison:
            for tick in ax.xaxis.get_major_ticks():
                if tick.label1.get_visible():
                    _add_text(tick.label1, is_internal=False)
            for tick in ax.yaxis.get_major_ticks():
                if tick.label1.get_visible():
                    _add_text(tick.label1, is_internal=False)
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for txt in leg.get_texts():
                _add_text(txt, is_internal=False)
            _add_text(leg.get_title(), is_internal=False)

    errors = []
    for txt, bbox, is_internal in entries:
        label = txt.get_text().replace("\n", " / ")
        fs = txt.get_fontsize()
        if fs < 6.0:
            errors.append(f"Font size {fs:.2f} pt < 6.0 pt: {label!r}")

        bg_rgb = _estimate_bg_rgb(txt, bbox, renderer)
        fg_rgba = mcolors.to_rgba(txt.get_color(), alpha=txt.get_alpha())
        fg_rgb = _blend_over(fg_rgba, bg_rgb)
        cr = _contrast_ratio(fg_rgb, bg_rgb)
        if cr < 4.5:
            errors.append(f"WCAG contrast {cr:.2f} < 4.5: {label!r}")

        bx0, by0, bx1, by1 = bbox.extents
        if bx0 < fx0 + 2.0 or by0 < fy0 + 2.0 or bx1 > fx1 - 2.0 or by1 > fy1 - 2.0:
            errors.append(f"Text near/outside figure bounds: {label!r}")

        if is_internal and txt.axes is not None:
            ax0, ay0, ax1, ay1 = txt.axes.get_window_extent(renderer=renderer).extents
            if bx0 < ax0 + 1.0 or by0 < ay0 + 1.0 or bx1 > ax1 - 1.0 or by1 > ay1 - 1.0:
                errors.append(f"Internal annotation crosses axes frame: {label!r}")

    n_items = len(entries)
    for i in range(n_items):
        t1, b1, _ = entries[i]
        for j in range(i + 1, n_items):
            t2, b2, _ = entries[j]
            ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
            oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ox > 0.0 and oy > 0.0:
                s1 = t1.get_text().replace("\n", " / ")
                s2 = t2.get_text().replace("\n", " / ")
                errors.append(f"Text overlap ({ox:.1f}x{oy:.1f} px): {s1!r} vs {s2!r}")

    if errors:
        raise RuntimeError("check_and_save failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def _rounded_box(ax, x, y, w, h, fc, ec, lw=0.75, pad=1.2, ls="-", zorder=2):
    box = mpatches.FancyBboxPatch(
        (x + pad, y + pad),
        w - 2.0 * pad,
        h - 2.0 * pad,
        boxstyle=f"round,pad={pad},rounding_size=2.0",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(box)
    return box


def _draw_hexagon(ax, cx, cy, rx, ry, fc, ec, lw=0.9, zorder=4):
    angles = np.linspace(math.pi / 6.0, 2.0 * math.pi + math.pi / 6.0, 7)
    verts = tuple((cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in angles)
    poly = mpatches.Polygon(verts, closed=True, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)
    ax.add_patch(poly)
    return poly


def _draw_coil(ax, cx, cy, w, h, color, lw=1.0, zorder=5):
    t = np.linspace(0.0, 2.5 * math.pi, 60)
    xs = cx - 0.5 * w + (t / (2.5 * math.pi)) * w
    ys = cy + 0.45 * h * np.sin(t)
    ax.plot(xs, ys, color=color, linewidth=lw, solid_capstyle="round", zorder=zorder)


def _draw_arrow(ax, start, end, color, lw=1.1, rad=0.0, zorder=4):
    arrow = mpatches.FancyArrowPatch(
        start,
        end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=3.6,head_width=2.2",
        color=color,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(arrow)
    return arrow


def build_figure(out_dir):
    _configure_style()
    fig = plt.figure(figsize=(160 * MM, 86 * MM), dpi=300)

    # Panel labels & titles (generous margin under Liberation Sans and DejaVu Sans)
    fig.text(0.015, 0.935, "a", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=DARK_TXT)
    fig.text(
        0.040,
        0.935,
        "Three classical origin hypotheses",
        fontsize=8.0,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=DARK_TXT,
    )

    fig.text(0.515, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=DARK_TXT)
    fig.text(
        0.540,
        0.935,
        "Chimeric recruitment and modular fusion",
        fontsize=8.0,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=DARK_TXT,
    )

    # Two symmetric schematic panels with generous margins
    ax_a = fig.add_axes((0.02, 0.03, 0.47, 0.88))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    ax_b = fig.add_axes((0.515, 0.03, 0.465, 0.88))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    # =========================================================================
    # PANEL (a): Three classical hypotheses
    # =========================================================================
    ax_a.text(28.0, 96.5, "Proposed ancestral source", fontsize=6.4, fontweight="bold", ha="center", va="center", color=GREY_TXT)
    ax_a.text(82.2, 96.5, "Viral lineage outcome", fontsize=6.4, fontweight="bold", ha="center", va="center", color=GREY_TXT)
    ax_a.plot((2.0, 98.0), (93.0, 93.0), color=GREY_BAND, linewidth=0.6)

    # Row 1: Virus-first
    _rounded_box(ax_a, 1.5, 67.0, 97.0, 23.0, fc=BLUE_BG, ec=BLUE, lw=0.8, zorder=1)
    ax_a.text(4.0, 86.2, "1. Virus-first", fontsize=7.0, fontweight="bold", ha="left", va="center", color=BLUE_TXT, zorder=3)
    circ_outer = mpatches.Ellipse((8.6, 75.5), 7.2, 9.2, facecolor=WHITE, edgecolor=BLUE, linewidth=1.1, zorder=3)
    circ_inner = mpatches.Ellipse((8.6, 75.5), 4.2, 5.4, facecolor="none", edgecolor=BLUE, linewidth=0.7, linestyle="--", zorder=4)
    ax_a.add_patch(circ_outer)
    ax_a.add_patch(circ_inner)
    ax_a.text(
        14.6,
        75.5,
        "Primordial precellular\nelements; viroids as\nRNA-world relics " + _cite(25),
        fontsize=6.1,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.22,
        zorder=3,
    )
    _draw_arrow(ax_a, (56.2, 75.5), (66.8, 75.5), BLUE_TXT, lw=1.1, zorder=4)
    ax_a.text(61.5, 81.0, "Direct\ndescent", fontsize=6.0, ha="center", va="center", color=BLUE_TXT, linespacing=1.08, zorder=4)
    _rounded_box(ax_a, 68.2, 69.5, 28.3, 17.5, fc=WHITE, ec=BLUE, lw=0.65, pad=0.9, zorder=2)
    ax_a.text(
        82.35,
        78.2,
        "Autonomous\nviral lineages\n" + _cite(10, 23),
        fontsize=6.1,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    # Row 2: Regressive (reduction)
    _rounded_box(ax_a, 1.5, 40.5, 97.0, 23.0, fc=PURPLE_BG, ec=PURPLE, lw=0.8, zorder=1)
    ax_a.text(4.0, 59.7, "2. Regressive (reduction)", fontsize=7.0, fontweight="bold", ha="left", va="center", color=PURPLE_TXT, zorder=3)
    cell_patch = mpatches.Ellipse((8.6, 49.0), 7.6, 9.6, facecolor=WHITE, edgecolor=PURPLE, linewidth=1.1, zorder=3)
    ax_a.add_patch(cell_patch)
    for dy in (-2.0, 0.0, 2.0):
        ax_a.plot((6.4, 10.8), (49.0 + dy, 49.0 + dy), color=PURPLE, linewidth=0.9, zorder=4)
    ax_a.text(
        14.6,
        49.0,
        "Ancient cellular ancestors;\ndomain trees infer\nsegmented-RNA cells " + _cite(24),
        fontsize=6.1,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.22,
        zorder=3,
    )
    _draw_arrow(ax_a, (56.2, 49.0), (66.8, 49.0), PURPLE_TXT, lw=1.1, zorder=4)
    ax_a.text(61.5, 54.5, "Genome\nreduction", fontsize=6.0, ha="center", va="center", color=PURPLE_TXT, linespacing=1.08, zorder=4)
    _rounded_box(ax_a, 68.2, 43.0, 28.3, 17.5, fc=WHITE, ec=PURPLE, lw=0.65, pad=0.9, zorder=2)
    ax_a.text(
        82.35,
        51.7,
        "Reductive\nparasitic viruses\n" + _cite(10, 23, 24),
        fontsize=6.1,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    # Row 3: Escape
    _rounded_box(ax_a, 1.5, 14.0, 97.0, 23.0, fc=ORANGE_BG, ec=ORANGE, lw=0.8, zorder=1)
    ax_a.text(4.0, 33.2, "3. Escape", fontsize=7.0, fontweight="bold", ha="left", va="center", color=ORANGE_TXT, zorder=3)
    host_ell = mpatches.Ellipse((7.6, 22.5), 6.4, 8.2, facecolor=WHITE, edgecolor=ORANGE_TXT, linewidth=1.0, zorder=3)
    esc_ell = mpatches.Ellipse((11.6, 24.8), 2.6, 3.2, facecolor=ORANGE_BG, edgecolor=ORANGE_TXT, linewidth=0.9, zorder=4)
    ax_a.add_patch(host_ell)
    ax_a.add_patch(esc_ell)
    ax_a.text(
        14.6,
        22.5,
        "Host cellular genes\nescaping to partial\nreplicative autonomy",
        fontsize=6.1,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.22,
        zorder=3,
    )
    _draw_arrow(ax_a, (56.2, 22.5), (66.8, 22.5), ORANGE_TXT, lw=1.1, zorder=4)
    ax_a.text(61.5, 28.0, "Host\nescape", fontsize=6.0, ha="center", va="center", color=ORANGE_TXT, linespacing=1.08, zorder=4)
    _rounded_box(ax_a, 68.2, 16.5, 28.3, 17.5, fc=WHITE, ec=ORANGE, lw=0.65, pad=0.9, zorder=2)
    ax_a.text(
        82.35,
        25.2,
        "Mobile host-\nderived viruses\n" + _cite(10, 23),
        fontsize=6.1,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    # Bottom note in Panel (a)
    _rounded_box(ax_a, 1.5, 1.0, 97.0, 10.2, fc=GREY_BG, ec=GREY_BAND, lw=0.6, pad=0.8, zorder=1)
    ax_a.text(
        50.0,
        6.1,
        "RNA viruses from RNA cells (escape or reduction);\nsome DNA viruses from RNA viruses " + _cite(10),
        fontsize=6.0,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    # =========================================================================
    # PANEL (b): Chimeric recruitment & modular fusion
    # =========================================================================
    _rounded_box(ax_b, 1.0, 48.0, 98.0, 50.0, fc="#FAFBFD", ec=GREY_BAND, lw=0.65, pad=1.0, zorder=1)
    ax_b.text(
        4.0,
        93.8,
        "Chimeric virion recruitment " + _cite(21, 23),
        fontsize=6.8,
        fontweight="bold",
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=3,
    )

    # Top-left source: Primordial replicons
    _rounded_box(ax_b, 3.5, 72.5, 46.5, 17.0, fc=BLUE_BG, ec=BLUE, lw=0.75, pad=0.9, zorder=2)
    _draw_coil(ax_b, 9.2, 81.0, 6.4, 5.2, BLUE_TXT, lw=1.1, zorder=4)
    ax_b.text(14.8, 83.8, "Primordial replicons", fontsize=6.2, fontweight="bold", ha="left", va="center", color=BLUE_TXT, zorder=3)
    ax_b.text(
        14.8,
        78.0,
        "Replicative genes " + _cite(23),
        fontsize=6.0,
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=3,
    )

    # Bottom-left source: Host cellular proteins (>=20 capsid varieties)
    _rounded_box(ax_b, 3.5, 51.0, 46.5, 18.8, fc=GREEN_BG, ec=GREEN, lw=0.75, pad=0.9, zorder=2)
    _draw_hexagon(ax_b, 7.4, 63.4, 2.0, 2.6, WHITE, GREEN_TXT, lw=0.85, zorder=4)
    diamond = mpatches.Polygon(
        ((11.2, 63.4), (12.9, 65.8), (14.6, 63.4), (12.9, 61.0)),
        closed=True,
        facecolor=WHITE,
        edgecolor=GREEN_TXT,
        linewidth=0.85,
        zorder=4,
    )
    ax_b.add_patch(diamond)
    dot_fold = mpatches.Ellipse((10.2, 56.8), 3.6, 4.2, facecolor=WHITE, edgecolor=GREEN_TXT, linewidth=0.85, zorder=4)
    ax_b.add_patch(dot_fold)
    ax_b.text(16.2, 65.4, "Host cellular proteins", fontsize=6.2, fontweight="bold", ha="left", va="center", color=GREEN_TXT, zorder=3)
    ax_b.text(
        16.2,
        57.8,
        "\u226520 unrelated capsid\nvarieties " + _cite(21),
        fontsize=6.0,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    # Converging arrows to chimeric virion
    _draw_arrow(ax_b, (50.6, 80.5), (61.5, 73.5), BLUE_TXT, lw=1.1, rad=-0.12, zorder=4)
    _draw_arrow(ax_b, (50.6, 60.5), (61.5, 67.5), GREEN_TXT, lw=1.1, rad=0.12, zorder=4)

    # Right merged box: Chimeric virion
    _rounded_box(ax_b, 62.5, 52.5, 33.5, 35.5, fc=WHITE, ec=PURPLE, lw=0.9, pad=0.9, zorder=2)
    _draw_hexagon(ax_b, 79.25, 78.8, 6.0, 6.6, GREEN_BG, GREEN_TXT, lw=1.1, zorder=4)
    _draw_coil(ax_b, 79.25, 78.8, 6.4, 3.8, BLUE_TXT, lw=1.1, zorder=5)
    ax_b.text(79.25, 67.5, "Chimeric virion", fontsize=6.4, fontweight="bold", ha="center", va="center", color=PURPLE_TXT, zorder=3)
    ax_b.text(
        79.25,
        59.2,
        "Structural + replicative\nrecruitment " + _cite(21, 23),
        fontsize=6.0,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    # Middle section: Modular fusion in eukaryotic viral classes
    _rounded_box(ax_b, 1.0, 14.0, 98.0, 31.0, fc=GREY_BG, ec=GREY_BAND, lw=0.65, pad=1.0, zorder=1)
    ax_b.text(
        4.0,
        40.8,
        "Modular fusion in eukaryotic viral classes " + _cite(32),
        fontsize=6.8,
        fontweight="bold",
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=3,
    )

    # 3-step horizontal pathway
    _rounded_box(ax_b, 3.5, 17.5, 26.5, 19.0, fc=BLUE_BG, ec=BLUE, lw=0.7, pad=0.8, zorder=2)
    ax_b.text(16.75, 30.2, "Bacterial\ntectiviruses", fontsize=6.1, fontweight="bold", ha="center", va="center", color=BLUE_TXT, linespacing=1.12, zorder=3)
    ax_b.text(16.75, 21.8, "(module source)", fontsize=6.0, ha="center", va="center", color=DARK_TXT, zorder=3)

    _draw_arrow(ax_b, (30.4, 27.0), (36.2, 27.0), DARK_TXT, lw=1.0, zorder=4)

    _rounded_box(ax_b, 36.8, 17.5, 26.4, 19.0, fc=ORANGE_BG, ec=ORANGE, lw=0.7, pad=0.8, zorder=2)
    ax_b.text(50.0, 31.8, "Polintons", fontsize=6.2, fontweight="bold", ha="center", va="center", color=ORANGE_TXT, zorder=3)
    ax_b.text(50.0, 23.6, "Large transposon\nintermediates", fontsize=6.0, ha="center", va="center", color=DARK_TXT, linespacing=1.14, zorder=3)

    _draw_arrow(ax_b, (63.6, 27.0), (69.4, 27.0), DARK_TXT, lw=1.0, zorder=4)

    _rounded_box(ax_b, 70.0, 17.5, 26.5, 19.0, fc=GREEN_BG, ec=GREEN, lw=0.7, pad=0.8, zorder=2)
    ax_b.text(83.25, 30.2, "Eukaryotic dsDNA\n& giant viruses", fontsize=6.0, fontweight="bold", ha="center", va="center", color=GREEN_TXT, linespacing=1.12, zorder=3)
    ax_b.text(83.25, 21.8, "(fused modules)", fontsize=6.0, ha="center", va="center", color=DARK_TXT, zorder=3)

    # Bottom consensus note in Panel (b)
    _rounded_box(ax_b, 1.0, 1.0, 98.0, 10.2, fc=RED_BG, ec=RED, lw=0.65, pad=0.8, zorder=1)
    ax_b.text(
        50.0,
        6.1,
        "Polyphyletic virosphere: no origin consensus " + _cite(23) + ";\n~75% of archaeal viral genes encode unique proteins " + _cite(27),
        fontsize=6.0,
        ha="center",
        va="center",
        color=RED_TXT,
        linespacing=1.18,
        zorder=3,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig54_1_viral_origin_hypotheses_chimeric")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 54.1 for Chapter 54.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()