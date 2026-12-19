# FILE: fig54_3_viral_megataxonomy_networks.py
"""Figure 54.3: Proposed megataxonomy, gene-sharing networks and viral realm discovery.

Schematic and quantitative summary diagram drawn from Chapter 54 concepts and
cited literature (refs. 22, 28, 31, 61, 63, 64, 109, 117). Not raw empirical data.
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


def _rounded_box(ax, x, y, w, h, fc, ec, lw=0.75, pad=1.0, ls="-", zorder=2):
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


def _draw_arrow(ax, start, end, color, lw=1.0, rad=0.0, zorder=4):
    arrow = mpatches.FancyArrowPatch(
        start,
        end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=3.4,head_width=2.1",
        color=color,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(arrow)
    return arrow


def _draw_polygon_icon(ax, cx, cy, rx, ry, sides, angle_off, fc, ec, lw=0.85, zorder=4):
    angles = np.linspace(angle_off, 2.0 * math.pi + angle_off, sides + 1)
    verts = tuple((cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in angles)
    poly = mpatches.Polygon(verts, closed=True, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)
    ax.add_patch(poly)
    return poly


def build_figure(out_dir):
    _configure_style()
    fig = plt.figure(figsize=(160 * MM, 88 * MM), dpi=300)

    # Panel headers (generous margins under Liberation Sans and DejaVu Sans)
    fig.text(0.015, 0.935, "a", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=DARK_TXT)
    fig.text(
        0.040,
        0.935,
        "dsDNA gene-sharing network and capsid groups",
        fontsize=7.9,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=DARK_TXT,
    )

    fig.text(0.515, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=DARK_TXT)
    fig.text(
        0.540,
        0.935,
        "Megataxonomy and RNA virus discovery",
        fontsize=7.9,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=DARK_TXT,
    )

    # Two balanced schematic panels
    ax_a = fig.add_axes((0.02, 0.03, 0.47, 0.88))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    ax_b = fig.add_axes((0.515, 0.03, 0.465, 0.88))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    # =========================================================================
    # PANEL (a): Bipartite dsDNA network (ref. 31) + 5 MCP groups (ref. 28)
    # =========================================================================
    _rounded_box(ax_a, 1.0, 29.0, 98.0, 70.0, fc="#FAFBFD", ec=GREY_BAND, lw=0.7, pad=1.0, zorder=1)
    ax_a.text(
        4.0,
        94.6,
        "Bipartite dsDNA gene-sharing network " + _cite(31),
        fontsize=6.8,
        fontweight="bold",
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=3,
    )

    # Column labels inside network box (generous padding inside borders)
    ax_a.text(4.0, 89.0, "19 modules (5 major, 3 minor SMs)", fontsize=6.0, fontweight="bold", ha="left", va="center", color=GREY_TXT, zorder=3)
    ax_a.text(79.0, 89.0, "14 hallmark hubs", fontsize=6.0, fontweight="bold", ha="center", va="center", color=GREY_TXT, zorder=3)

    # Left layer: Supermodule nodes
    sm_specs = (
        (74.0, 11.4, BLUE_BG, BLUE, BLUE_TXT, "Major SM 1: Double jelly roll", "MCP-defined supermodule"),
        (60.0, 11.4, GREEN_BG, GREEN, GREEN_TXT, "Major SM 2: HK97-like MCP", "MCP-defined supermodule"),
        (46.0, 11.4, PURPLE_BG, PURPLE, PURPLE_TXT, "3 other major supermodules", "Distinct dsDNA lineages"),
        (32.0, 11.4, ORANGE_BG, ORANGE, ORANGE_TXT, "3 minor supermodules", "Smaller module clusters"),
    )
    sm_right_anchors = []
    for y_bot, h_box, fc, ec, tc, title_txt, sub_txt in sm_specs:
        _rounded_box(ax_a, 3.5, y_bot, 43.0, h_box, fc=fc, ec=ec, lw=0.75, pad=0.8, zorder=3)
        ax_a.text(25.0, y_bot + 7.7, title_txt, fontsize=6.0, fontweight="bold", ha="center", va="center", color=tc, zorder=4)
        ax_a.text(25.0, y_bot + 3.4, sub_txt, fontsize=6.0, ha="center", va="center", color=DARK_TXT, zorder=4)
        sm_right_anchors.append((46.8, y_bot + 0.5 * h_box, ec))

    # Right layer: Hallmark-gene hub container + 14 schematic hub diamonds
    _rounded_box(ax_a, 61.5, 32.0, 35.0, 53.4, fc=WHITE, ec=GREY_BAND, lw=0.75, pad=0.9, zorder=2)

    hub_coords = []
    y_hubs = np.linspace(80.6, 46.4, 7)
    for row_idx, yh in enumerate(y_hubs):
        x_left_h = 68.5
        x_right_h = 77.5
        col_a = BLUE if row_idx < 2 else (GREEN if row_idx < 4 else (PURPLE if row_idx < 6 else ORANGE))
        col_b = GREEN if row_idx < 2 else (PURPLE if row_idx < 4 else (BLUE if row_idx < 6 else ORANGE))
        _draw_polygon_icon(ax_a, x_left_h, float(yh), 1.5, 1.9, 4, 0.0, WHITE, col_a, lw=0.85, zorder=4)
        _draw_polygon_icon(ax_a, x_right_h, float(yh), 1.5, 1.9, 4, 0.0, WHITE, col_b, lw=0.85, zorder=4)
        hub_coords.append((x_left_h - 1.7, float(yh)))

    ax_a.text(
        88.5,
        63.5,
        "14\nhubs",
        fontsize=6.0,
        fontweight="bold",
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.15,
        zorder=4,
    )
    ax_a.text(
        79.0,
        37.6,
        "No universal gene;\nnetworks aid trees",
        fontsize=6.0,
        ha="center",
        va="center",
        color=GREY_TXT,
        linespacing=1.16,
        zorder=4,
    )

    # Bipartite edges linking supermodules to shared hallmark-gene hubs
    edge_map = (
        (0, (0, 1, 2, 4)),
        (1, (1, 2, 3, 5)),
        (2, (2, 3, 4, 5)),
        (3, (4, 5, 6)),
    )
    for sm_i, hub_indices in edge_map:
        sx, sy, ec = sm_right_anchors[sm_i]
        for h_i in hub_indices:
            hx, hy = hub_coords[h_i]
            ax_a.plot((sx, hx), (sy, hy), color=ec, linewidth=0.75, alpha=0.55, zorder=2)

    # Bottom section of Panel (a): 5 MCP groups across 20 dsDNA families (ref. 28)
    _rounded_box(ax_a, 1.0, 1.0, 98.0, 25.0, fc=GREY_BG, ec=GREY_BAND, lw=0.7, pad=1.0, zorder=1)
    ax_a.text(
        4.0,
        21.8,
        "Structural capsid groups across dsDNA families " + _cite(28),
        fontsize=6.5,
        fontweight="bold",
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=3,
    )

    _rounded_box(ax_a, 3.5, 4.0, 26.5, 14.0, fc=WHITE, ec=BLUE, lw=0.75, pad=0.7, zorder=2)
    ax_a.text(16.75, 13.0, "20 dsDNA", fontsize=6.4, fontweight="bold", ha="center", va="center", color=BLUE_TXT, zorder=3)
    ax_a.text(16.75, 7.8, "virus families", fontsize=6.0, ha="center", va="center", color=DARK_TXT, zorder=3)

    _draw_arrow(ax_a, (30.4, 11.0), (36.8, 11.0), DARK_TXT, lw=1.05, zorder=4)

    _rounded_box(ax_a, 37.5, 4.0, 59.0, 14.0, fc=WHITE, ec=GREEN, lw=0.75, pad=0.7, zorder=2)
    group_colors = (BLUE, GREEN, PURPLE, ORANGE, RED)
    group_sides = (6, 5, 4, 8, 3)
    for g_idx in range(5):
        gx = 43.2 + g_idx * 5.0
        _draw_polygon_icon(ax_a, gx, 11.0, 1.7, 2.2, group_sides[g_idx], math.pi / 6.0, WHITE, group_colors[g_idx], lw=0.95, zorder=4)
    ax_a.text(
        80.8,
        11.0,
        "5 major capsid\nprotein groups " + _cite(28),
        fontsize=6.0,
        fontweight="bold",
        ha="center",
        va="center",
        color=GREEN_TXT,
        linespacing=1.18,
        zorder=4,
    )

    # =========================================================================
    # PANEL (b): Megataxonomy & RNA virus discovery expansion
    # =========================================================================
    _rounded_box(ax_b, 1.0, 55.8, 98.0, 43.2, fc="#FAFBFD", ec=GREY_BAND, lw=0.7, pad=1.0, zorder=1)
    ax_b.text(
        4.0,
        94.6,
        "Baltimore classes to ICTV megataxonomy " + _cite(22, 64, 109),
        fontsize=6.6,
        fontweight="bold",
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=3,
    )

    # Box 1: 7 Baltimore classes (ref. 22)
    _rounded_box(ax_b, 2.8, 58.8, 25.5, 31.6, fc=BLUE_BG, ec=BLUE, lw=0.75, pad=0.8, zorder=2)
    ax_b.text(15.55, 86.2, "7 Baltimore", fontsize=6.1, fontweight="bold", ha="center", va="center", color=BLUE_TXT, zorder=3)
    ax_b.text(15.55, 81.6, "classes " + _cite(22), fontsize=6.0, fontweight="bold", ha="center", va="center", color=BLUE_TXT, zorder=3)
    balt_cols = (BLUE, BLUE_TXT, GREEN, GREEN_TXT, PURPLE, ORANGE, RED)
    for b_idx in range(7):
        by = 76.6 - b_idx * 1.45
        rect = mpatches.Rectangle((6.0, by), 19.1, 0.85, facecolor=balt_cols[b_idx], edgecolor="none", alpha=0.84, zorder=3)
        ax_b.add_patch(rect)
    ax_b.text(
        15.55,
        62.8,
        "Genome &\nreplication",
        fontsize=6.0,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.12,
        zorder=3,
    )

    _draw_arrow(ax_b, (28.7, 74.6), (33.5, 74.6), DARK_TXT, lw=1.0, zorder=4)

    # Box 2: Proposed megataxonomy & ICTV 15 ranks (refs. 22, 64)
    _rounded_box(ax_b, 34.0, 58.8, 31.0, 31.6, fc=PURPLE_BG, ec=PURPLE, lw=0.75, pad=0.8, zorder=2)
    ax_b.text(49.5, 86.0, "Proposed", fontsize=6.1, fontweight="bold", ha="center", va="center", color=PURPLE_TXT, zorder=3)
    ax_b.text(49.5, 81.4, "megataxonomy " + _cite(22), fontsize=6.0, fontweight="bold", ha="center", va="center", color=PURPLE_TXT, zorder=3)
    _rounded_box(ax_b, 36.2, 61.2, 26.6, 16.0, fc=WHITE, ec=PURPLE, lw=0.6, pad=0.6, zorder=3)
    ax_b.text(
        49.5,
        69.2,
        "ICTV 15 ranks " + _cite(64) + "\nRealm to Species",
        fontsize=6.0,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.22,
        zorder=4,
    )

    _draw_arrow(ax_b, (65.4, 74.6), (70.2, 74.6), GREEN_TXT, lw=1.0, zorder=4)

    # Box 3: Ratified realm Riboviria (ref. 109)
    _rounded_box(ax_b, 70.7, 58.8, 26.5, 31.6, fc=GREEN_BG, ec=GREEN, lw=0.85, pad=0.8, zorder=2)
    ax_b.text(83.95, 85.8, "Ratified realm", fontsize=6.0, fontweight="bold", ha="center", va="center", color=GREEN_TXT, zorder=3)
    ax_b.text(83.95, 80.2, r"$\mathit{Riboviria}$", fontsize=6.8, fontweight="bold", ha="center", va="center", color=GREEN_TXT, zorder=3)
    ax_b.text(
        83.95,
        68.5,
        "Cognate RdRp;\nmonophyletic\n" + _cite(109),
        fontsize=6.0,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    # Bottom section: Metagenomic RNA virus discovery expansion (refs. 61, 63, 117)
    _rounded_box(ax_b, 1.0, 1.0, 98.0, 52.0, fc=GREY_BG, ec=GREY_BAND, lw=0.7, pad=1.0, zorder=1)
    ax_b.text(
        4.0,
        48.8,
        "Metagenomic RNA virus expansion " + _cite(61, 63, 117),
        fontsize=6.6,
        fontweight="bold",
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=3,
    )

    # Clean 2-column stacked progression cards (generous gaps & arrow clearance)
    # Tier 1: Aquatic RNA viruses (ref. 63)
    _rounded_box(ax_b, 3.2, 33.4, 93.6, 11.4, fc=BLUE_BG, ec=BLUE, lw=0.75, pad=0.8, zorder=2)
    ax_b.text(
        5.5,
        39.1,
        "1. Aquatic (~10 L)\n" + _cite(63),
        fontsize=6.0,
        fontweight="bold",
        ha="left",
        va="center",
        color=BLUE_TXT,
        linespacing=1.16,
        zorder=3,
    )
    ax_b.text(
        39.0,
        39.1,
        ">4,500 RNA viruses;\n5 RdRp branches, no new phyla",
        fontsize=6.0,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.16,
        zorder=3,
    )

    _draw_arrow(ax_b, (18.0, 33.2), (18.0, 29.7), GREY_TXT, lw=0.95, zorder=4)

    # Tier 2: Global Ocean RNA (ref. 61)
    _rounded_box(ax_b, 3.2, 18.0, 93.6, 11.4, fc=PURPLE_BG, ec=PURPLE, lw=0.75, pad=0.8, zorder=2)
    ax_b.text(
        5.5,
        23.7,
        "2. Global Ocean\n(~28 Tb) " + _cite(61),
        fontsize=6.0,
        fontweight="bold",
        ha="left",
        va="center",
        color=PURPLE_TXT,
        linespacing=1.16,
        zorder=3,
    )
    ax_b.text(
        39.0,
        23.7,
        r"2x phyla ($\mathit{Taraviricota}$, $\mathit{Arctiviricota}$)" + "\n>50% new classes",
        fontsize=6.0,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.16,
        zorder=3,
    )

    _draw_arrow(ax_b, (18.0, 17.8), (18.0, 14.3), GREY_TXT, lw=0.95, zorder=4)

    # Tier 3: Serratus cloud alignment (ref. 117)
    _rounded_box(ax_b, 3.2, 2.6, 93.6, 11.4, fc=ORANGE_BG, ec=ORANGE, lw=0.8, pad=0.8, zorder=2)
    ax_b.text(
        5.5,
        8.3,
        "3. Serratus\n(10.2 Pb) " + _cite(117),
        fontsize=6.0,
        fontweight="bold",
        ha="left",
        va="center",
        color=ORANGE_TXT,
        linespacing=1.16,
        zorder=3,
    )
    ax_b.text(
        39.0,
        8.3,
        r">$10^5$ novel RNA viruses" + "\nacross 5.7 million samples",
        fontsize=6.0,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.16,
        zorder=3,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig54_3_viral_megataxonomy_networks")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 54.3 for Chapter 54.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()