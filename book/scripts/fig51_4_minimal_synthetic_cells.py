# FILE: fig51_4_minimal_synthetic_cells.py
"""Figure 51.4: Top-down genome reduction and morphology restoration in synthetic minimal cells.

Schematic and cited-metric summary drawn for this book from Chapter 51
concepts and cited literature (Refs. 72, 138, 139).
"""

import argparse
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import (
    Ellipse,
    FancyArrowPatch,
    FancyBboxPatch,
    Polygon,
)
import numpy as np


MM = 1.0 / 25.4
SEED = 20261126

BLUE = "#1F72AE"
BLUE_DARK = "#145382"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
BLACK = "#1A1A1A"
DARK_GREY = "#333333"
GREY_TXT = "#6B6B6B"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#EAEAEA"

BLUE_BG = "#DEE4F0"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
PURPLE_BG = "#F1F0F7"
RED_BG = "#F6DEDE"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_luminance(color):
    r_ch, g_ch, b_ch = to_rgb(color)
    out = []
    for ch in (r_ch, g_ch, b_ch):
        if ch <= 0.03928:
            out.append(ch / 12.92)
        else:
            out.append(((ch + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = out
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _wcag_contrast(fg_color, bg_color):
    l1 = _rel_luminance(fg_color)
    l2 = _rel_luminance(bg_color)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _collect_visible_texts(fig, renderer):
    entries = []
    seen = set()

    def _add(txt, ax_obj, is_interior):
        if id(txt) in seen:
            return
        if not txt.get_visible():
            return
        label = txt.get_text()
        if not label or not label.strip():
            return
        bb = txt.get_window_extent(renderer=renderer)
        if bb.width <= 0.0 or bb.height <= 0.0:
            return
        seen.add(id(txt))
        entries.append((txt, bb, ax_obj, is_interior))

    for txt in fig.texts:
        _add(txt, None, False)

    for ax in fig.axes:
        for txt in ax.texts:
            _add(txt, ax, True)
        for title_obj in (ax.title, ax._left_title, ax._right_title):
            _add(title_obj, ax, False)
        if ax.axison:
            _add(ax.xaxis.label, ax, False)
            _add(ax.yaxis.label, ax, False)
            x_lo, x_hi = ax.get_xlim()
            x_min, x_max = min(x_lo, x_hi), max(x_lo, x_hi)
            for tick in ax.xaxis.get_major_ticks():
                loc = tick.get_loc()
                if x_min - 1e-9 <= loc <= x_max + 1e-9:
                    _add(tick.label1, ax, False)
            y_lo, y_hi = ax.get_ylim()
            y_min, y_max = min(y_lo, y_hi), max(y_lo, y_hi)
            for tick in ax.yaxis.get_major_ticks():
                loc = tick.get_loc()
                if y_min - 1e-9 <= loc <= y_max + 1e-9:
                    _add(tick.label1, ax, False)
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for txt in leg.get_texts():
                _add(txt, ax, False)
    return entries


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bb = fig.get_window_extent(renderer=renderer)
    fig_w = fig_bb.width
    fig_h = fig_bb.height

    entries = _collect_visible_texts(fig, renderer)
    errors = []

    for txt, bb, ax_obj, is_interior in entries:
        label_repr = repr(txt.get_text().replace("\n", " "))
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0 pt for {label_repr}")

        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            r_bg, g_bg, b_bg, a_bg = fc
            if a_bg > 0.5:
                bg = (r_bg, g_bg, b_bg)
        ratio = _wcag_contrast(txt.get_color(), bg)
        if ratio < 4.5:
            errors.append(f"WCAG contrast {ratio:.2f} < 4.5 for {label_repr}")

        if bb.x0 < 2.0 or bb.y0 < 2.0 or bb.x1 > fig_w - 2.0 or bb.y1 > fig_h - 2.0:
            errors.append(
                f"Out of figure bounds (>=2 px margin) for {label_repr}: "
                f"({bb.x0:.1f}, {bb.y0:.1f}, {bb.x1:.1f}, {bb.y1:.1f}) vs ({fig_w:.1f}, {fig_h:.1f})"
            )

        if is_interior and ax_obj is not None and ax_obj.axison:
            ax_bb = ax_obj.get_window_extent(renderer=renderer)
            if (
                bb.x0 < ax_bb.x0 - 0.5
                or bb.y0 < ax_bb.y0 - 0.5
                or bb.x1 > ax_bb.x1 + 0.5
                or bb.y1 > ax_bb.y1 + 0.5
            ):
                errors.append(
                    f"Interior annotation crosses axes frame for {label_repr}: "
                    f"({bb.x0:.1f}, {bb.y0:.1f}, {bb.x1:.1f}, {bb.y1:.1f}) vs "
                    f"({ax_bb.x0:.1f}, {ax_bb.y0:.1f}, {ax_bb.x1:.1f}, {ax_bb.y1:.1f})"
                )

    for idx_a, (txt_a, bb_a, _, _) in enumerate(entries):
        for idx_b, (txt_b, bb_b, _, _) in enumerate(entries):
            if idx_b <= idx_a:
                continue
            ov_x = min(bb_a.x1, bb_b.x1) - max(bb_a.x0, bb_b.x0)
            ov_y = min(bb_a.y1, bb_b.y1) - max(bb_a.y0, bb_b.y0)
            if ov_x > 0.5 and ov_y > 0.5:
                la = repr(txt_a.get_text().replace("\n", " "))
                lb = repr(txt_b.get_text().replace("\n", " "))
                errors.append(
                    f"Text overlap ({ov_x:.1f}x{ov_y:.1f} px) between {la} and {lb}"
                )

    if errors:
        raise RuntimeError("Layout/style gate failed:\n  - " + "\n  - ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300, facecolor="white")
    fig.savefig(path_noext + ".svg", facecolor="white")
    plt.close(fig)


def _draw_box(ax, x, y, w, h, fc, ec, lw=0.7, radius=1.6, ls="-", zorder=2):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.25,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _draw_arrow(ax, x0, y0, x1, y1, color, lw=1.1, zorder=5):
    arr = FancyArrowPatch(
        (x0, y0),
        (x1, y1),
        arrowstyle="-|>,head_length=3.0,head_width=2.0",
        color=color,
        linewidth=lw,
        shrinkA=0.0,
        shrinkB=0.0,
        zorder=zorder,
    )
    ax.add_patch(arr)


def _draw_pleomorphic_blob(ax, cx, cy, rx, ry, phase, amp1, amp2, fc, ec, zorder=3):
    theta = np.linspace(0.0, 2.0 * np.pi, 120)
    mod = 1.0 + amp1 * np.cos(2.0 * theta + phase) + amp2 * np.sin(3.0 * theta - phase)
    xs = cx + rx * mod * np.cos(theta)
    ys = cy + ry * mod * np.sin(theta)
    pts = np.column_stack((xs, ys))
    ax.add_patch(Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, linewidth=0.9, zorder=zorder))


def build_figure(out_dir):
    plt.rcParams.update(
        {
            "font.family": ["Liberation Sans", "DejaVu Sans"],
            "mathtext.default": "regular",
            "mathtext.fontset": "dejavusans",
            "font.size": 7.0,
            "axes.linewidth": 0.5,
            "axes.grid": False,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
        }
    )

    fig = plt.figure(figsize=(160 * MM, 88 * MM), facecolor="white")

    # Panel letters & titles (italic Latin species name via mathtext \mathbfit)
    fig.text(0.012, 0.938, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.040,
        0.941,
        r"Genome reduction of $\mathbfit{Mycoplasma\ mycoides}$",
        fontsize=8.0,
        fontweight="bold",
        color=BLACK,
        va="bottom",
    )
    fig.text(0.515, 0.938, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.543,
        0.941,
        "Cell division restoration and 7-gene morphology set",
        fontsize=8.0,
        fontweight="bold",
        color=BLACK,
        va="bottom",
    )

    # =========================================================================
    # Panel (a) top: Top-down genome size reduction (kb / kbp)
    # =========================================================================
    ax_a1 = fig.add_axes((0.145, 0.565, 0.348, 0.305))
    ax_a1.set_title(
        "Synthetic genome size (design–build–test)",
        fontsize=6.6,
        fontweight="bold",
        color=DARK_GREY,
        loc="left",
        pad=4.5,
    )

    strain_labels = (
        f"JCVI-syn3A {_cite(139)}",
        f"JCV-syn3.0 {_cite(72)}",
        f"JCV-syn1.0 {_cite(72)}",
    )
    genome_kb = np.array((543.0, 531.0, 1079.0))
    kb_colors = (GREEN, ORANGE, GREY_BAND)
    kb_edges = (GREEN_TXT, ORANGE_TXT, DARK_GREY)
    kb_val_labels = (f"543 kbp (+19 genes {_cite(138)})", "531 kb (minimal)", "1,079 kb")
    kb_txt_colors = (GREEN_TXT, ORANGE_TXT, DARK_GREY)
    y_g = np.arange(len(strain_labels))

    ax_a1.barh(
        y_g,
        genome_kb,
        height=0.56,
        color=kb_colors,
        edgecolor=kb_edges,
        linewidth=0.55,
        zorder=3,
    )
    ax_a1.set_xlim(0.0, 1620.0)
    ax_a1.set_ylim(-0.58, 2.58)
    ax_a1.set_yticks(y_g)
    ax_a1.set_yticklabels(strain_labels, fontsize=6.2, color=BLACK)
    ax_a1.set_xticks((0.0, 300.0, 600.0, 900.0, 1200.0, 1500.0))
    ax_a1.set_xticklabels(("0", "300", "600", "900", "1,200", "1,500"), fontsize=6.2, color=BLACK)
    ax_a1.set_xlabel("Genome size (kb / kbp)", fontsize=6.5, color=BLACK, labelpad=2.0)

    ax_a1.spines["top"].set_visible(False)
    ax_a1.spines["right"].set_visible(False)
    ax_a1.tick_params(axis="both", which="major", length=2.5, width=0.5, pad=2.0)

    for yi, val, vlab, tcol in zip(y_g, genome_kb, kb_val_labels, kb_txt_colors):
        ax_a1.text(
            val + 28.0,
            yi,
            vlab,
            fontsize=6.0,
            fontweight="bold",
            color=tcol,
            ha="left",
            va="center",
            zorder=4,
        )

    # =========================================================================
    # Panel (a) middle: Gene counts and uncharacterised essential gene fractions
    # =========================================================================
    ax_a2 = fig.add_axes((0.145, 0.215, 0.348, 0.215))
    ax_a2.set_title(
        "Gene count & uncharacterised burden",
        fontsize=6.6,
        fontweight="bold",
        color=DARK_GREY,
        loc="left",
        pad=4.5,
    )

    # Row 1 (top): JCV-syn3.0 = 473 essential genes (324 assigned + 149 unknown, Ref. 72)
    # Row 0 (bot): JCVI-syn3A = 493 genes (30 essential unclear beyond metabolism, Ref. 139)
    ax_a2.barh(1.0, 324.0, height=0.52, color=BLUE, edgecolor=BLUE_DARK, linewidth=0.55, zorder=3)
    ax_a2.barh(1.0, 149.0, left=324.0, height=0.52, color=ORANGE, edgecolor=ORANGE_TXT, linewidth=0.55, zorder=3)

    ax_a2.barh(0.0, 463.0, height=0.52, color=GREEN, edgecolor=GREEN_TXT, linewidth=0.55, zorder=3)
    ax_a2.barh(0.0, 30.0, left=463.0, height=0.52, color=PURPLE, edgecolor=PURPLE, linewidth=0.55, zorder=3)

    ax_a2.set_xlim(0.0, 820.0)
    ax_a2.set_ylim(-0.58, 1.58)
    ax_a2.set_yticks((0.0, 1.0))
    ax_a2.set_yticklabels((f"JCVI-syn3A {_cite(139)}", f"JCV-syn3.0 {_cite(72)}"), fontsize=6.2, color=BLACK)
    ax_a2.set_xticks((0.0, 200.0, 400.0, 600.0))
    ax_a2.set_xticklabels(("0", "200", "400", "600"), fontsize=6.2, color=BLACK)
    ax_a2.set_xlabel("Annotated genes", fontsize=6.5, color=BLACK, labelpad=2.0)

    ax_a2.spines["top"].set_visible(False)
    ax_a2.spines["right"].set_visible(False)
    ax_a2.tick_params(axis="both", which="major", length=2.5, width=0.5, pad=2.0)

    ax_a2.text(
        488.0,
        1.0,
        "473 essential\n(149 unknown)",
        fontsize=6.0,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="center",
        linespacing=1.08,
        zorder=4,
    )
    ax_a2.text(
        508.0,
        0.0,
        "493 total\n(30 unclear*)",
        fontsize=6.0,
        fontweight="bold",
        color=PURPLE,
        ha="left",
        va="center",
        linespacing=1.08,
        zorder=4,
    )

    # =========================================================================
    # Panel (a) bottom: JCVI-syn3A metabolic validation summary strip
    # =========================================================================
    ax_a3 = fig.add_axes((0.014, 0.022, 0.484, 0.108))
    ax_a3.set_xlim(0.0, 100.0)
    ax_a3.set_ylim(0.0, 100.0)
    ax_a3.axis("off")

    _draw_box(ax_a3, 0.8, 6.0, 98.4, 88.0, GREEN_BG, GREEN, lw=0.7, radius=1.8, zorder=1)
    ax_a3.text(
        3.2,
        67.0,
        f"JCVI-syn3A metabolic reconstruction {_cite(139)}: 98% reactions supported",
        fontsize=6.0,
        fontweight="bold",
        color=GREEN_TXT,
        ha="left",
        va="center",
        zorder=3,
    )
    ax_a3.text(
        3.2,
        29.0,
        "*30 essential genes unclear beyond metabolism; 92% in vivo essentiality",
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        zorder=3,
    )

    # =========================================================================
    # Panel (b): Microfluidic morphology & 7-of-19 division-restoration genes
    # =========================================================================
    ax_b = fig.add_axes((0.514, 0.022, 0.474, 0.896))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    # Aspect factor for drawing circular cells cleanly inside ax_b
    aspect_y_over_x = (0.474 * 160.0) / (0.896 * 88.0)

    # --- Top card: Microfluidic chemostat phenotype comparison (Ref. 138) ---
    _draw_box(ax_b, 0.8, 48.0, 98.4, 50.5, "#F9FBFC", BLUE, lw=0.7, radius=1.8, zorder=1)
    ax_b.text(
        3.0,
        95.0,
        f"Microfluidic chemostat cell division & morphology {_cite(138)}",
        fontsize=6.4,
        fontweight="bold",
        color=BLUE_DARK,
        ha="left",
        va="center",
        zorder=3,
    )

    # Left sub-card: JCVI-syn3.0 irregular pleomorphic cells
    _draw_box(ax_b, 2.8, 50.6, 38.2, 40.4, RED_BG, RED, lw=0.7, radius=1.5, zorder=2)
    ax_b.text(21.9, 87.2, "JCVI-syn3.0", fontsize=6.3, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=4)

    # Stylized pleomorphic cells with clean inter-cell separation
    _draw_pleomorphic_blob(ax_b, 11.4, 75.0, 5.2, 4.7, 0.5, 0.16, 0.11, "#FDECEC", RED_TXT, zorder=3)
    _draw_pleomorphic_blob(ax_b, 30.0, 76.8, 6.6, 2.8, 0.1, 0.18, 0.08, "#FDECEC", RED_TXT, zorder=3)
    _draw_pleomorphic_blob(ax_b, 22.8, 66.2, 4.2, 3.3, 1.3, 0.18, 0.10, "#FDECEC", RED_TXT, zorder=3)
    ax_b.add_patch(
        Ellipse((34.4, 67.0), 3.4, 3.4 * aspect_y_over_x, facecolor="#FDECEC", edgecolor=RED_TXT, linewidth=0.8, zorder=3)
    )
    ax_b.add_patch(
        Ellipse((11.2, 64.6), 2.9, 2.9 * aspect_y_over_x, facecolor="#FDECEC", edgecolor=RED_TXT, linewidth=0.8, zorder=3)
    )
    ax_b.text(
        21.9,
        55.2,
        "Irregular division &\npleomorphic shapes",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=4,
    )

    # Center transition arrow (+19 genes; 7 required together)
    _draw_arrow(ax_b, 42.4, 71.2, 57.6, 71.2, GREEN_TXT, lw=1.4, zorder=5)
    ax_b.text(50.0, 77.2, "+19 genes", fontsize=6.2, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)
    ax_b.text(
        50.0,
        64.0,
        "7 required\ntogether",
        fontsize=6.0,
        color=DARK_GREY,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=5,
    )

    # Right sub-card: JCVI-syn3A restored JCVI-syn1.0-like cells
    _draw_box(ax_b, 59.0, 50.6, 38.2, 40.4, GREEN_BG, GREEN, lw=0.7, radius=1.5, zorder=2)
    ax_b.text(78.1, 87.2, "JCVI-syn3A", fontsize=6.3, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)

    # Uniform spherical cells + symmetric dividing pair
    cell_d = 6.5
    for cx_c, cy_c in ((69.5, 77.0), (86.8, 77.0), (69.5, 65.8)):
        ax_b.add_patch(
            Ellipse((cx_c, cy_c), cell_d, cell_d * aspect_y_over_x, facecolor="#E1F4EC", edgecolor=GREEN_TXT, linewidth=0.95, zorder=3)
        )
    # Symmetric dividing pair with septum line
    ax_b.add_patch(
        Ellipse((81.4, 65.8), 5.9, 5.9 * aspect_y_over_x, facecolor="#E1F4EC", edgecolor=GREEN_TXT, linewidth=0.95, zorder=3)
    )
    ax_b.add_patch(
        Ellipse((87.0, 65.8), 5.9, 5.9 * aspect_y_over_x, facecolor="#E1F4EC", edgecolor=GREEN_TXT, linewidth=0.95, zorder=3)
    )
    ax_b.plot((84.2, 84.2), (63.0, 68.6), color=BLUE_DARK, linewidth=0.95, linestyle="--", zorder=4)

    ax_b.text(
        78.1,
        55.2,
        "JCVI-syn1.0-like\ndivision & morphology",
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=4,
    )

    # --- Bottom card: Visual 19-gene array & exact 7 required genes (Ref. 138) ---
    _draw_box(ax_b, 0.8, 1.2, 98.4, 44.2, "#F7F9FB", BLUE, lw=0.7, radius=1.8, zorder=1)
    ax_b.text(
        3.0,
        41.8,
        f"19 genes added to JCVI-syn3.0: 7 required jointly {_cite(138)}",
        fontsize=6.3,
        fontweight="bold",
        color=BLUE_DARK,
        ha="left",
        va="center",
        zorder=3,
    )

    # Draw 19 gene tiles across x = 3.2 .. 96.8
    tile_w = 4.0
    tile_gap = 0.96
    tile_y = 29.0
    tile_h = 7.4
    tile_start = 3.2

    tile_specs = (
        (BLUE, BLUE_DARK),
        (GREEN, GREEN_TXT),
        (PURPLE, PURPLE),
        (ORANGE, ORANGE_TXT),
        (ORANGE, ORANGE_TXT),
        (ORANGE, ORANGE_TXT),
        (ORANGE, ORANGE_TXT),
    )
    for idx in range(19):
        tx = tile_start + idx * (tile_w + tile_gap)
        if idx < 7:
            fc_t, ec_t = tile_specs[idx]
            lw_t = 0.75
        else:
            fc_t, ec_t = GREY_LIGHT, GREY_BAND
            lw_t = 0.6
        _draw_box(ax_b, tx, tile_y, tile_w, tile_h, fc_t, ec_t, lw=lw_t, radius=0.6, zorder=3)

    # Brackets below the 7 required tiles vs the other 12 added tiles
    x_req_end = tile_start + 6 * (tile_w + tile_gap) + tile_w
    x_oth_start = tile_start + 7 * (tile_w + tile_gap)
    x_oth_end = tile_start + 18 * (tile_w + tile_gap) + tile_w

    ax_b.plot((tile_start, tile_start, x_req_end, x_req_end), (27.4, 25.8, 25.8, 27.4), color=BLUE_DARK, linewidth=0.8, zorder=3)
    ax_b.text(
        0.5 * (tile_start + x_req_end),
        22.6,
        "7 required together",
        fontsize=6.0,
        fontweight="bold",
        color=BLUE_DARK,
        ha="center",
        va="center",
        zorder=4,
    )

    ax_b.plot((x_oth_start, x_oth_start, x_oth_end, x_oth_end), (27.4, 25.8, 25.8, 27.4), color=GREY_TXT, linewidth=0.75, zorder=3)
    ax_b.text(
        0.5 * (x_oth_start + x_oth_end),
        22.6,
        "Other 12 added genes",
        fontsize=6.0,
        color=DARK_GREY,
        ha="center",
        va="center",
        zorder=4,
    )

    # Clean 2-row color-coded legend identifying the 7 genes with italic gene symbols
    _draw_box(ax_b, 3.6, 12.6, 3.4, 3.6, BLUE, BLUE_DARK, lw=0.6, radius=0.4, zorder=3)
    ax_b.text(8.4, 14.4, "ftsZ", fontsize=6.2, fontweight="bold", fontstyle="italic", color=BLUE_DARK, ha="left", va="center", zorder=4)
    ax_b.text(15.2, 14.4, "(1 gene)", fontsize=6.0, color=BLACK, ha="left", va="center", zorder=4)

    _draw_box(ax_b, 33.8, 12.6, 3.4, 3.6, GREEN, GREEN_TXT, lw=0.6, radius=0.4, zorder=3)
    ax_b.text(38.6, 14.4, "sepF", fontsize=6.2, fontweight="bold", fontstyle="italic", color=GREEN_TXT, ha="left", va="center", zorder=4)
    ax_b.text(46.8, 14.4, "(1 gene)", fontsize=6.0, color=BLACK, ha="left", va="center", zorder=4)

    _draw_box(ax_b, 65.2, 12.6, 3.4, 3.6, PURPLE, PURPLE, lw=0.6, radius=0.4, zorder=3)
    ax_b.text(70.0, 14.4, "Hydrolase (1 gene)", fontsize=6.0, fontweight="bold", color=PURPLE, ha="left", va="center", zorder=4)

    _draw_box(ax_b, 3.6, 4.4, 3.4, 3.6, ORANGE, ORANGE_TXT, lw=0.6, radius=0.4, zorder=3)
    ax_b.text(
        8.4,
        6.2,
        "4 uncharacterised membrane-protein genes (all 7 needed jointly)",
        fontsize=6.0,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="center",
        zorder=4,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig51_4_minimal_synthetic_cells")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 51.4.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()