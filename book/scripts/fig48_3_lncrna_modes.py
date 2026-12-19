# FILE: fig48_3_lncrna_modes.py
"""Figure 48.3: Modes of action and functional dissection of long non-coding RNAs.

Illustrative two-panel schematic grounded in Chapter 48 (refs 2, 12, 44, 49, 50,
51, 93). Not raw empirical data.
"""

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

MM = 1.0 / 25.4
SEED = 20261126

# House palette (STYLE_SPEC_batch8_v2.md)
BLUE = "#1F72AE"
BLUE_TXT = "#145280"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
BLACK = "#1A1A1A"
GREY_DARK = "#4A4A4A"
GREY_TXT = "#6B6B6B"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"
PURPLE_BG = "#ECEBF5"


def _cite(*nums):
    """Build a bracketed citation string without numeric bracket literals."""
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_lum(rgb):
    r, g, b = rgb

    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def _contrast_ratio(fg_color, bg_color):
    fg_r, fg_g, fg_b, fg_a = mcolors.to_rgba(fg_color)
    bg_r, bg_g, bg_b, _ = mcolors.to_rgba(bg_color)
    comp = (
        fg_r * fg_a + bg_r * (1.0 - fg_a),
        fg_g * fg_a + bg_g * (1.0 - fg_a),
        fg_b * fg_a + bg_b * (1.0 - fg_a),
    )
    l1 = _rel_lum(comp)
    l2 = _rel_lum((bg_r, bg_g, bg_b))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    """Automated typography, WCAG contrast, bounds, and overlap gate."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w = fig.bbox.width
    fig_h = fig.bbox.height

    errors = []
    text_boxes = []
    for t in fig.findobj(matplotlib.text.Text):
        if not t.get_visible():
            continue
        txt = t.get_text().strip()
        if not txt:
            continue

        # 1. Font size >= 6.0 pt
        fs = float(t.get_fontsize())
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} pt < 6.0 pt: {txt!r}")

        # 2. WCAG contrast >= 4.5:1
        bg = getattr(t, "_bg_color", None)
        bbox_patch = t.get_bbox_patch()
        if bg is None and bbox_patch is not None and bbox_patch.get_visible():
            fc = bbox_patch.get_facecolor()
            fr, fg_c, fb, fa = mcolors.to_rgba(fc)
            if fa > 0.0:
                bg = (
                    fr * fa + 1.0 * (1.0 - fa),
                    fg_c * fa + 1.0 * (1.0 - fa),
                    fb * fa + 1.0 * (1.0 - fa),
                    1.0,
                )
        if bg is None:
            bg = "#FFFFFF"
        cr = _contrast_ratio(t.get_color(), bg)
        if cr < 4.5:
            errors.append(f"Contrast {cr:.2f} < 4.5 for {txt!r} (fg={t.get_color()}, bg={bg})")

        # 3. Inside figure bounds with >= 2 px margin
        tb = matplotlib.text.Text.get_window_extent(t, renderer)
        x0, y0, x1, y1 = tb.extents
        if x0 < 2.0 or y0 < 2.0 or x1 > fig_w - 2.0 or y1 > fig_h - 2.0:
            errors.append(
                f"Text out of bounds ({x0:.1f},{y0:.1f},{x1:.1f},{y1:.1f}) "
                f"vs ({fig_w:.1f},{fig_h:.1f}): {txt!r}"
            )
        text_boxes.append((txt, x0, y0, x1, y1))

    # 4. Pairwise text-text non-overlap check
    n_tb = len(text_boxes)
    for i in range(n_tb):
        txt_i, ax0, ay0, ax1, ay1 = text_boxes[i]
        for j in range(i + 1, n_tb):
            txt_j, bx0, by0, bx1, by1 = text_boxes[j]
            if (ax0 < bx1 - 1.0) and (ax1 > bx0 + 1.0) and (ay0 < by1 - 1.0) and (ay1 > by0 + 1.0):
                errors.append(f"Text overlap: {txt_i!r} vs {txt_j!r}")

    # 5. Annotation text inside data axes does not cross the axes frame
    for ax in fig.axes:
        if not ax.axison:
            continue
        ax_b = ax.get_window_extent(renderer=renderer)
        ax0, ay0, ax1, ay1 = ax_b.extents
        for t in ax.texts:
            if not t.get_visible() or not t.get_text().strip():
                continue
            tb = matplotlib.text.Text.get_window_extent(t, renderer)
            x0, y0, x1, y1 = tb.extents
            if x0 < ax0 + 0.5 or y0 < ay0 + 0.5 or x1 > ax1 - 0.5 or y1 > ay1 - 0.5:
                errors.append(
                    f"Data-axes annotation crosses frame: {t.get_text().strip()!r}"
                )

    if errors:
        raise RuntimeError("Figure gate failed:\n  " + "\n  ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300, facecolor="white")
    fig.savefig(path_noext + ".svg", facecolor="white")


def _draw_card(ax, x, y, w, h, facecolor, edgecolor, lw=0.65, radius=1.8, zorder=1):
    box = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(box)


def _draw_wavy_strand(ax, x0, x1, y_mid, amp=1.3, cycles=3.0, color=BLUE, lw=1.4, zorder=4):
    xs = np.linspace(x0, x1, 90)
    t = (xs - x0) / max(x1 - x0, 1e-6)
    ys = y_mid + amp * np.sin(2.0 * np.pi * cycles * t)
    ax.plot(xs, ys, color=color, lw=lw, zorder=zorder)
    return xs, ys


def _draw_cross(ax, cx, cy, r=1.85, color=RED, lw=1.35, zorder=7):
    ax.plot((cx - r, cx + r), (cy - r, cy + r), color=color, lw=lw, zorder=zorder)
    ax.plot((cx - r, cx + r), (cy + r, cy - r), color=color, lw=lw, zorder=zorder)


def build_figure(outdir):
    plt.rcParams.update(
        {
            "font.family": ("Liberation Sans", "DejaVu Sans"),
            "mathtext.fontset": "custom",
            "mathtext.rm": "Liberation Sans",
            "mathtext.it": "Liberation Sans:italic",
            "mathtext.bf": "Liberation Sans:bold",
            "font.size": 7.0,
            "axes.linewidth": 0.5,
            "axes.grid": False,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
        }
    )

    rng = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="white")

    # Panel letters & titles
    fig.text(0.012, 0.935, "a", fontsize=10, fontweight="bold", va="bottom", ha="left", color=BLACK)
    fig.text(
        0.036,
        0.937,
        "Three proposed RNA-mediated modes",
        fontsize=8,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=BLACK,
    )
    fig.text(0.505, 0.935, "b", fontsize=10, fontweight="bold", va="bottom", ha="left", color=BLACK)
    fig.text(
        0.529,
        0.937,
        "Functional dissection: RNA vs. cis locus",
        fontsize=8,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=BLACK,
    )

    # ------------------------------------------------------------------
    # PANEL (a): Scaffold, Guide, Decoy / ceRNA stacked cards
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.015, 0.025, 0.476, 0.895))
    ax_a.axis("off")
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)

    # --- Card 1: Scaffold ---
    _draw_card(ax_a, 1.0, 68.0, 98.0, 30.8, facecolor="#FAFAFA", edgecolor=BLUE, lw=0.75, radius=2.0)
    _draw_card(ax_a, 2.0, 90.2, 96.0, 7.6, facecolor=BLUE_BG, edgecolor="none", lw=0.0, radius=1.3, zorder=2)
    t_c1 = ax_a.text(
        4.2,
        94.0,
        "1. Scaffold: modular RNP assembly " + _cite(51),
        fontsize=6.6,
        fontweight="bold",
        color=BLUE_TXT,
        ha="left",
        va="center",
        zorder=4,
    )
    t_c1._bg_color = BLUE_BG

    # Left schematic: wavy Xist RNA scaffolding 3 distinct protein modules
    _draw_wavy_strand(ax_a, 4.5, 48.0, 75.0, amp=1.3, cycles=3.0, color=BLUE, lw=1.6, zorder=4)
    # Module 1: Chromatin modifier (PURPLE circle)
    m1 = mpatches.Circle((13.0, 82.0), radius=4.0, facecolor=PURPLE, edgecolor="#FFFFFF", lw=0.6, zorder=5)
    ax_a.add_patch(m1)
    tm1 = ax_a.text(13.0, 82.0, "Chr", fontsize=6.0, fontweight="bold", color="#FFFFFF", ha="center", va="center", zorder=6)
    tm1._bg_color = PURPLE
    # Module 2: Nuclear matrix (GREEN rounded box)
    m2 = mpatches.FancyBboxPatch((22.0, 78.2), 9.6, 7.6, boxstyle="round,pad=0.0,rounding_size=1.4", facecolor=GREEN, edgecolor="#FFFFFF", lw=0.6, zorder=5)
    ax_a.add_patch(m2)
    tm2 = ax_a.text(26.8, 82.0, "Mat", fontsize=6.0, fontweight="bold", color=BLACK, ha="center", va="center", zorder=6)
    tm2._bg_color = GREEN
    # Module 3: RNA remodeller (ORANGE hexagon)
    m3 = mpatches.RegularPolygon((40.8, 82.0), numVertices=6, radius=4.3, facecolor=ORANGE, edgecolor="#FFFFFF", lw=0.6, zorder=5)
    ax_a.add_patch(m3)
    tm3 = ax_a.text(40.8, 82.0, "Rem", fontsize=6.0, fontweight="bold", color=BLACK, ha="center", va="center", zorder=6)
    tm3._bg_color = ORANGE
    # Short vertical tethers to RNA
    for mx in (13.0, 26.8, 40.8):
        ax_a.plot((mx, mx), (76.1, 78.0), color=BLUE_TXT, lw=0.8, zorder=4)

    t_xist_lbl = ax_a.text(26.2, 70.6, "Xist", fontsize=6.1, fontstyle="italic", fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5)
    t_xist_lbl._bg_color = "#FAFAFA"

    # Right text block
    t_s_txt = ax_a.text(
        52.0,
        79.2,
        r"$\it{Xist}$ binds 81 proteins" + "\nin two-step assembly\n(chromatin, matrix,\nRNA pathways " + _cite(51) + ")",
        fontsize=6.05,
        color=BLACK,
        ha="left",
        va="center",
        linespacing=1.28,
        zorder=5,
    )
    t_s_txt._bg_color = "#FAFAFA"

    # --- Card 2: Guide ---
    _draw_card(ax_a, 1.0, 34.6, 98.0, 30.8, facecolor="#FAFAFA", edgecolor=GREEN, lw=0.75, radius=2.0)
    _draw_card(ax_a, 2.0, 56.8, 96.0, 7.6, facecolor=GREEN_BG, edgecolor="none", lw=0.0, radius=1.3, zorder=2)
    t_c2 = ax_a.text(
        4.2,
        60.6,
        "2. Guide: Polycomb targeting to chromatin " + _cite(12, 49),
        fontsize=6.6,
        fontweight="bold",
        color=GREEN_TXT,
        ha="left",
        va="center",
        zorder=4,
    )
    t_c2._bg_color = GREEN_BG

    # Left schematic: target DNA with H3K27me3 flags + PRC2 guided by lncRNA
    ax_a.plot((4.5, 48.0), (40.5, 40.5), color=GREY_DARK, lw=1.6, zorder=3)
    tgt = mpatches.Rectangle((17.0, 39.3), 24.0, 2.4, facecolor=RED_BG, edgecolor=RED, lw=0.55, zorder=4)
    ax_a.add_patch(tgt)
    for hx in (22.0, 29.0, 36.0):
        ax_a.plot((hx, hx), (41.7, 45.2), color=RED_TXT, lw=0.75, zorder=4)
        flag = mpatches.Circle((hx, 45.6), radius=1.25, facecolor=RED, edgecolor="none", zorder=5)
        ax_a.add_patch(flag)
    prc2 = mpatches.FancyBboxPatch((21.5, 48.0), 15.0, 6.2, boxstyle="round,pad=0.0,rounding_size=1.8", facecolor=PURPLE, edgecolor=BLACK, lw=0.5, zorder=5)
    ax_a.add_patch(prc2)
    t_prc2 = ax_a.text(29.0, 51.1, "PRC2", fontsize=6.1, fontweight="bold", color="#FFFFFF", ha="center", va="center", zorder=6)
    t_prc2._bg_color = PURPLE
    t_g = np.linspace(0.0, 1.0, 60)
    gx_r = 6.5 + 15.0 * t_g
    gy_r = 49.5 + 3.6 * np.sin(2.0 * np.pi * t_g)
    ax_a.plot(gx_r, gy_r, color=GREEN, lw=1.6, zorder=4)
    ax_a.annotate(
        "",
        xy=(19.5, 42.5),
        xytext=(13.5, 47.2),
        arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=0.9, mutation_scale=7),
        zorder=5,
    )
    t_g_dna = ax_a.text(29.0, 36.8, "H3K27me3 / silent loop", fontsize=6.0, color=RED_TXT, ha="center", va="center", zorder=5)
    t_g_dna._bg_color = "#FAFAFA"

    # Right text block
    t_g_txt = ax_a.text(
        52.0,
        45.8,
        r"$\it{HOTAIR}$ → PRC2 at $\it{HOXD}$" + "\n(40 kb, in trans " + _cite(12) + ")\n" + r"$\it{COLDAIR}$ / $\it{COLDWRAP}$" + "\n" + r"→ $\it{FLC}$ loop " + _cite(49),
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        linespacing=1.26,
        zorder=5,
    )
    t_g_txt._bg_color = "#FAFAFA"

    # --- Card 3: Decoy / ceRNA (contested) ---
    _draw_card(ax_a, 1.0, 1.2, 98.0, 30.8, facecolor="#FAFAFA", edgecolor=ORANGE, lw=0.75, radius=2.0)
    _draw_card(ax_a, 2.0, 23.4, 96.0, 7.6, facecolor=ORANGE_BG, edgecolor="none", lw=0.0, radius=1.3, zorder=2)
    t_c3 = ax_a.text(
        4.2,
        27.2,
        "3. Decoy / ceRNA sponge (contested) " + _cite(50),
        fontsize=6.6,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="center",
        zorder=4,
    )
    t_c3._bg_color = ORANGE_BG

    # Left schematic: lncRNA sponging miRNAs in competition with mRNA + contested badge
    _draw_wavy_strand(ax_a, 4.5, 43.0, 16.5, amp=1.0, cycles=2.5, color=ORANGE, lw=1.6, zorder=4)
    for mx in (10.5, 20.5, 30.5):
        bar = mpatches.Rectangle((mx - 2.8, 18.6), 5.6, 1.8, facecolor=RED, edgecolor="none", zorder=5)
        ax_a.add_patch(bar)
        ax_a.plot((mx, mx), (17.5, 18.6), color=RED_TXT, lw=0.7, zorder=4)
    t_mir = ax_a.text(42.2, 19.6, "miRNA", fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=5)
    t_mir._bg_color = "#FAFAFA"

    # Target mRNA below with dashed competition arrow + question mark
    ax_a.plot((6.0, 34.0), (6.5, 6.5), color=BLUE, lw=1.4, zorder=3)
    t_mrna = ax_a.text(20.0, 3.6, "Target mRNA", fontsize=6.0, color=BLUE_TXT, ha="center", va="center", zorder=5)
    t_mrna._bg_color = "#FAFAFA"
    ax_a.annotate(
        "",
        xy=(20.5, 7.8),
        xytext=(20.5, 14.8),
        arrowprops=dict(arrowstyle="<|-|>", color=GREY_DARK, lw=0.85, linestyle="--", mutation_scale=7),
        zorder=4,
    )
    q_circ = mpatches.Circle((41.5, 8.2), radius=3.3, facecolor=RED_BG, edgecolor=RED, lw=0.8, zorder=5)
    ax_a.add_patch(q_circ)
    t_q = ax_a.text(41.5, 8.2, "?", fontsize=6.8, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=6)
    t_q._bg_color = RED_BG

    # Right text block
    t_d_txt = ax_a.text(
        52.0,
        12.4,
        "Shared miRNA sites\nproposed as sponges;\nphysiological titration\ncontested by models " + _cite(50),
        fontsize=6.05,
        color=BLACK,
        ha="left",
        va="center",
        linespacing=1.28,
        zorder=5,
    )
    t_d_txt._bg_color = "#FAFAFA"

    # ------------------------------------------------------------------
    # PANEL (b): Whole-locus deletion vs. targeted cis dissection
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.505, 0.025, 0.483, 0.895))
    ax_b.axis("off")
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)

    # --- Top Card: Confounded whole-locus deletion ---
    _draw_card(ax_b, 1.0, 65.5, 98.0, 33.3, facecolor="#FAFAFA", edgecolor=RED, lw=0.75, radius=2.0)
    _draw_card(ax_b, 2.0, 90.2, 96.0, 7.6, facecolor=RED_BG, edgecolor="none", lw=0.0, radius=1.3, zorder=2)
    t_del_hdr = ax_b.text(
        50.0,
        94.0,
        "Whole-locus deletion: confounded readout " + _cite(93),
        fontsize=6.6,
        fontweight="bold",
        color=RED_TXT,
        ha="center",
        va="center",
        zorder=4,
    )
    t_del_hdr._bg_color = RED_BG

    # Genomic DNA with promoter, overlapping DNA enhancer, exons & lncRNA
    ax_b.plot((4.5, 95.5), (76.2, 76.2), color=GREY_DARK, lw=1.5, zorder=3)
    p_box = mpatches.Rectangle((12.0, 74.6), 10.5, 3.2, facecolor=BLUE, edgecolor=BLUE_TXT, lw=0.5, zorder=4)
    ax_b.add_patch(p_box)
    ax_b.plot((17.2, 17.2), (77.8, 82.0), color=BLACK, lw=0.85, zorder=4)
    ax_b.annotate("", xy=(23.5, 82.0), xytext=(17.0, 82.0), arrowprops=dict(arrowstyle="-|>", color=BLACK, lw=0.85, mutation_scale=7), zorder=4)
    enh_ov = mpatches.Ellipse((36.0, 76.2), 15.0, 4.6, facecolor=ORANGE, edgecolor=ORANGE_TXT, lw=0.55, zorder=4)
    ax_b.add_patch(enh_ov)
    t_dna_el = ax_b.text(36.0, 76.2, "DNA elem.", fontsize=6.0, fontweight="bold", color=BLACK, ha="center", va="center", zorder=5)
    t_dna_el._bg_color = ORANGE
    ex1 = mpatches.Rectangle((56.0, 74.6), 9.0, 3.2, facecolor=GREEN, edgecolor=GREEN_TXT, lw=0.5, zorder=4)
    ex2 = mpatches.Rectangle((71.5, 74.6), 10.5, 3.2, facecolor=GREEN, edgecolor=GREEN_TXT, lw=0.5, zorder=4)
    ax_b.add_patch(ex1)
    ax_b.add_patch(ex2)
    _draw_wavy_strand(ax_b, 25.5, 67.0, 84.8, amp=1.0, cycles=3.0, color=BLUE, lw=1.35, zorder=4)
    t_rna_top = ax_b.text(77.0, 84.8, "lncRNA", fontsize=6.0, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5)
    t_rna_top._bg_color = "#FAFAFA"

    # Red dashed whole-locus deletion box spanning promoter + DNA element + exons + RNA
    del_box = mpatches.FancyBboxPatch(
        (9.5, 72.2),
        77.5,
        15.8,
        boxstyle="round,pad=0.0,rounding_size=1.2",
        facecolor="none",
        edgecolor=RED,
        lw=1.0,
        linestyle="--",
        zorder=6,
    )
    ax_b.add_patch(del_box)
    _draw_cross(ax_b, 49.5, 84.8, r=1.85, color=RED, lw=1.35)
    _draw_cross(ax_b, 49.5, 76.2, r=1.85, color=RED, lw=1.35)

    t_del_ft = ax_b.text(
        50.0,
        68.6,
        "Removes RNA + overlapping DNA elements together " + _cite(93),
        fontsize=6.1,
        color=BLACK,
        ha="center",
        va="center",
        zorder=5,
    )
    t_del_ft._bg_color = "#FAFAFA"

    # --- Bottom Card: Targeted cis dissection (4 mechanisms + 12-locus result) ---
    _draw_card(ax_b, 1.0, 1.2, 98.0, 61.5, facecolor="#FAFAFA", edgecolor=GREY_BAND, lw=0.7, radius=2.0)
    _draw_card(ax_b, 2.0, 54.1, 96.0, 7.6, facecolor=PURPLE_BG, edgecolor="none", lw=0.0, radius=1.3, zorder=2)
    t_cis_hdr = ax_b.text(
        50.0,
        57.9,
        "Targeted cis dissection: 4 competing causes " + _cite(2, 44),
        fontsize=6.6,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        zorder=4,
    )
    t_cis_hdr._bg_color = PURPLE_BG

    # 2x2 grid of 4 mechanism tiles
    tile_w = 45.8
    tile_h = 13.8
    tx_l, tx_r = (3.2, 51.0)
    ty_t, ty_b = (38.5, 22.8)

    # Tile 1 (top-left): RNA transcript itself
    _draw_card(ax_b, tx_l, ty_t, tile_w, tile_h, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.7, radius=1.5, zorder=2)
    _draw_wavy_strand(ax_b, tx_l + 2.8, tx_l + 15.0, ty_t + 6.9, amp=1.2, cycles=2.0, color=BLUE, lw=1.4, zorder=4)
    t_t1a = ax_b.text(tx_l + 17.6, ty_t + 9.4, "RNA transcript", fontsize=6.25, fontweight="bold", color=BLUE_TXT, ha="left", va="center", zorder=4)
    t_t1b = ax_b.text(tx_l + 17.6, ty_t + 4.3, "Cis or trans RNA " + _cite(2), fontsize=6.0, color=BLACK, ha="left", va="center", zorder=4)
    t_t1a._bg_color = BLUE_BG
    t_t1b._bg_color = BLUE_BG

    # Tile 2 (top-right): Promoter enhancer-like DNA
    _draw_card(ax_b, tx_r, ty_t, tile_w, tile_h, facecolor=ORANGE_BG, edgecolor=ORANGE, lw=0.7, radius=1.5, zorder=2)
    ax_b.plot((tx_r + 2.5, tx_r + 15.5), (ty_t + 5.2, ty_t + 5.2), color=GREY_DARK, lw=1.1, zorder=3)
    p_mini = mpatches.Rectangle((tx_r + 3.8, ty_t + 4.0), 4.8, 2.4, facecolor=ORANGE, edgecolor=ORANGE_TXT, lw=0.45, zorder=4)
    ax_b.add_patch(p_mini)
    arc_p = mpatches.FancyArrowPatch(
        (tx_r + 6.2, ty_t + 6.6),
        (tx_r + 14.2, ty_t + 6.6),
        connectionstyle="arc3,rad=-0.55",
        arrowstyle="-|>",
        color=ORANGE_TXT,
        lw=0.9,
        mutation_scale=7,
        zorder=4,
    )
    ax_b.add_patch(arc_p)
    t_t2a = ax_b.text(tx_r + 17.6, ty_t + 9.4, "Promoter DNA", fontsize=6.25, fontweight="bold", color=ORANGE_TXT, ha="left", va="center", zorder=4)
    t_t2b = ax_b.text(tx_r + 17.6, ty_t + 4.3, "Enhancer-like cis " + _cite(44), fontsize=6.0, color=BLACK, ha="left", va="center", zorder=4)
    t_t2a._bg_color = ORANGE_BG
    t_t2b._bg_color = ORANGE_BG

    # Tile 3 (bottom-left): Act of transcription
    _draw_card(ax_b, tx_l, ty_b, tile_w, tile_h, facecolor=GREEN_BG, edgecolor=GREEN, lw=0.7, radius=1.5, zorder=2)
    ax_b.plot((tx_l + 2.5, tx_l + 15.5), (ty_b + 5.6, ty_b + 5.6), color=GREY_DARK, lw=1.1, zorder=3)
    pol_mini = mpatches.Ellipse((tx_l + 8.5, ty_b + 7.2), 5.6, 4.2, facecolor=GREEN, edgecolor=GREEN_TXT, lw=0.5, zorder=4)
    ax_b.add_patch(pol_mini)
    ax_b.annotate("", xy=(tx_l + 15.6, ty_b + 7.2), xytext=(tx_l + 11.4, ty_b + 7.2), arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=0.9, mutation_scale=7), zorder=5)
    t_t3a = ax_b.text(tx_l + 17.6, ty_b + 9.4, "Transcription", fontsize=6.25, fontweight="bold", color=GREEN_TXT, ha="left", va="center", zorder=4)
    t_t3b = ax_b.text(tx_l + 17.6, ty_b + 4.3, "Pol II passage " + _cite(44), fontsize=6.0, color=BLACK, ha="left", va="center", zorder=4)
    t_t3a._bg_color = GREEN_BG
    t_t3b._bg_color = GREEN_BG

    # Tile 4 (bottom-right): Splicing
    _draw_card(ax_b, tx_r, ty_b, tile_w, tile_h, facecolor=PURPLE_BG, edgecolor=PURPLE, lw=0.7, radius=1.5, zorder=2)
    ax_b.plot((tx_r + 2.5, tx_r + 15.5), (ty_b + 5.2, ty_b + 5.2), color=GREY_DARK, lw=1.0, zorder=3)
    e1_m = mpatches.Rectangle((tx_r + 3.0, ty_b + 3.9), 4.0, 2.6, facecolor=PURPLE, edgecolor="none", zorder=4)
    e2_m = mpatches.Rectangle((tx_r + 11.0, ty_b + 3.9), 4.0, 2.6, facecolor=PURPLE, edgecolor="none", zorder=4)
    ax_b.add_patch(e1_m)
    ax_b.add_patch(e2_m)
    ax_b.plot((tx_r + 7.0, tx_r + 9.0, tx_r + 11.0), (ty_b + 6.5, ty_b + 10.2, ty_b + 6.5), color=PURPLE, lw=0.95, zorder=4)
    t_t4a = ax_b.text(tx_r + 17.6, ty_b + 9.4, "Splicing", fontsize=6.25, fontweight="bold", color=PURPLE, ha="left", va="center", zorder=4)
    t_t4b = ax_b.text(tx_r + 17.6, ty_b + 4.3, "Splice-site effect " + _cite(44), fontsize=6.0, color=BLACK, ha="left", va="center", zorder=4)
    t_t4a._bg_color = PURPLE_BG
    t_t4b._bg_color = PURPLE_BG

    # Bottom summary strip: 12 genetically dissected mouse lncRNA loci (ref 44)
    _draw_card(ax_b, 3.2, 3.0, 93.6, 17.5, facecolor=GREY_BG, edgecolor=GREY_BAND, lw=0.55, radius=1.4, zorder=2)
    t_bm_hdr = ax_b.text(
        50.0,
        17.6,
        "Mouse genetic dissection (12 lncRNA loci) " + _cite(44),
        fontsize=6.2,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        zorder=4,
    )
    t_bm_hdr._bg_color = GREY_BG

    # Stacked horizontal bar (total width 88.0 -> 7/12 = 51.33, 5/12 = 36.67)
    bar_x0 = 6.0
    bar_y0 = 9.8
    bar_h = 4.8
    w_no = 88.0 * (7.0 / 12.0)
    w_cis = 88.0 * (5.0 / 12.0)

    seg_no = mpatches.Rectangle((bar_x0, bar_y0), w_no, bar_h, facecolor=GREY_BAND, edgecolor="#FFFFFF", lw=0.7, zorder=3)
    seg_cis = mpatches.Rectangle((bar_x0 + w_no, bar_y0), w_cis, bar_h, facecolor=ORANGE, edgecolor="#FFFFFF", lw=0.7, zorder=3)
    ax_b.add_patch(seg_no)
    ax_b.add_patch(seg_cis)

    t_b1 = ax_b.text(bar_x0 + 0.5 * w_no, bar_y0 + 0.5 * bar_h, "7 / 12: no cis effect", fontsize=6.05, fontweight="bold", color=BLACK, ha="center", va="center", zorder=5)
    t_b1._bg_color = GREY_BAND
    t_b2 = ax_b.text(bar_x0 + w_no + 0.5 * w_cis, bar_y0 + 0.5 * bar_h, "5 / 12: cis effect", fontsize=6.05, fontweight="bold", color=BLACK, ha="center", va="center", zorder=5)
    t_b2._bg_color = ORANGE

    t_zero = ax_b.text(
        50.0,
        6.0,
        "0 / 5 cis effects required the lncRNA transcript itself",
        fontsize=6.0,
        fontweight="bold",
        color=RED_TXT,
        ha="center",
        va="center",
        zorder=5,
    )
    t_zero._bg_color = GREY_BG

    _ = rng.random()

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig48_3_lncrna_modes")
    check_and_save(fig, out_stem)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Render Figure 48.3.")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.outdir)


if __name__ == "__main__":
    main()