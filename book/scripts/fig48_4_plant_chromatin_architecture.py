# FILE: fig48_4_plant_chromatin_architecture.py
"""Figure 48.4: Plant chromatin architecture, lncRNAs and biomolecular condensates.

Illustrative two-panel schematic grounded in Chapter 48 (refs 29, 49, 100, 102,
104, 105, 106, 107, 108, 109). Not raw empirical data.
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


def _draw_wavy_strand(ax, x0, x1, y_mid, amp=1.0, cycles=2.2, color=BLUE, lw=1.35, zorder=4):
    xs = np.linspace(x0, x1, 80)
    t = (xs - x0) / max(x1 - x0, 1e-6)
    ys = y_mid + amp * np.sin(2.0 * np.pi * cycles * t)
    ax.plot(xs, ys, color=color, lw=lw, zorder=zorder)


def build_figure(outdir):
    plt.rcParams.update(
        {
            "font.family": ("Liberation Sans", "DejaVu Sans"),
            "mathtext.fontset": "custom",
            "mathtext.rm": "Liberation Sans",
            "mathtext.it": "Liberation Sans:italic",
            "mathtext.bf": "Liberation Sans:bold",
            "mathtext.bfit": "Liberation Sans:bold:italic",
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
        "Chromatin folding across plant genomes",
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
        r"lncRNAs and condensates in $\mathbfit{Arabidopsis}$",
        fontsize=8,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=BLACK,
    )

    # ------------------------------------------------------------------
    # PANEL (a): Chromatin folding across plant genomes
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.015, 0.025, 0.476, 0.895))
    ax_a.axis("off")
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)

    # Top framing banner (ref 29)
    _draw_card(ax_a, 1.0, 88.8, 98.0, 10.0, facecolor=GREY_BG, edgecolor=GREY_BAND, lw=0.65, radius=1.6, zorder=1)
    t_banner = ax_a.text(
        50.0,
        93.8,
        "No canonical insulators; domain identification depends on\ngenome size, gene density & gene\u2013transposon layout "
        + _cite(29),
        fontsize=6.05,
        fontweight="bold",
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.24,
        zorder=4,
    )
    t_banner._bg_color = GREY_BG

    # --- Species Card 1: Arabidopsis thaliana (refs 108, 109) ---
    _draw_card(ax_a, 1.0, 59.8, 98.0, 26.8, facecolor="#FAFAFA", edgecolor=GREEN, lw=0.75, radius=2.0, zorder=1)
    _draw_card(ax_a, 2.0, 79.4, 96.0, 6.4, facecolor=GREEN_BG, edgecolor="none", lw=0.0, radius=1.2, zorder=2)
    t_at_sp = ax_a.text(
        4.0,
        82.6,
        "Arabidopsis thaliana",
        fontsize=6.4,
        fontweight="bold",
        fontstyle="italic",
        color=GREEN_TXT,
        ha="left",
        va="center",
        zorder=4,
    )
    t_at_sp._bg_color = GREEN_BG
    t_at_tag = ax_a.text(
        96.0,
        82.6,
        "No large animal-like TADs " + _cite(108, 109),
        fontsize=6.05,
        fontweight="bold",
        color=GREEN_TXT,
        ha="right",
        va="center",
        zorder=4,
    )
    t_at_tag._bg_color = GREEN_BG

    # Left schematic: (top) scattered small H3K27me3/H3K9me2 interactive patches
    ax_a.plot((4.5, 45.5), (73.4, 73.4), color=GREY_DARK, lw=1.35, zorder=3)
    patch_specs = (
        (8.0, 15.0, PURPLE, PURPLE_BG),
        (20.5, 27.5, RED, RED_BG),
        (33.0, 40.0, PURPLE, PURPLE_BG),
    )
    for x_l, x_r, col, fill_c in patch_specs:
        xs_arc = np.linspace(x_l, x_r, 40)
        ys_arc = 73.4 + 3.8 * np.sin(np.pi * (xs_arc - x_l) / (x_r - x_l))
        ax_a.fill_between(xs_arc, 73.4, ys_arc, facecolor=fill_c, edgecolor=col, lw=0.85, zorder=4)
        ax_a.scatter((x_l, x_r), (73.4, 73.4), s=7.0, color=col, zorder=5)

    # Left schematic: (bottom) 5-chromosome KNOT heterochromatic hub
    knot_cx, knot_cy = (19.0, 65.8)
    arm_angles_deg = (152.0, 180.0, 208.0, 28.0, -28.0)
    arm_cols = (GREY_DARK, BLUE, GREEN, ORANGE, RED)
    for ang_d, ac in zip(arm_angles_deg, arm_cols):
        rad = np.deg2rad(ang_d)
        ex = knot_cx + 11.2 * np.cos(rad)
        ey = knot_cy + 5.2 * np.sin(rad)
        ax_a.plot((knot_cx, ex), (knot_cy, ey), color=ac, lw=1.35, zorder=3)
        ax_a.scatter((ex,), (ey,), s=6.5, color=ac, zorder=4)
    knot_hub = mpatches.Circle((knot_cx, knot_cy), radius=2.7, facecolor=PURPLE, edgecolor=BLACK, lw=0.55, zorder=5)
    ax_a.add_patch(knot_hub)
    t_knot = ax_a.text(
        38.2,
        65.8,
        "KNOT\n(5 chr)",
        fontsize=6.0,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        linespacing=1.12,
        zorder=5,
    )
    t_knot._bg_color = "#FAFAFA"

    # Right text block
    t_at_txt = ax_a.text(
        49.2,
        69.6,
        "Small scattered H3K27me3\nor H3K9me2 regions "
        + _cite(108)
        + "\nKNOT heterochromatic\nislands on all 5 chr "
        + _cite(109),
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        linespacing=1.22,
        zorder=5,
    )
    t_at_txt._bg_color = "#FAFAFA"

    # --- Species Card 2: Rice (ref 106) ---
    _draw_card(ax_a, 1.0, 30.5, 98.0, 26.8, facecolor="#FAFAFA", edgecolor=BLUE, lw=0.75, radius=2.0, zorder=1)
    _draw_card(ax_a, 2.0, 50.1, 96.0, 6.4, facecolor=BLUE_BG, edgecolor="none", lw=0.0, radius=1.2, zorder=2)
    t_rc_sp = ax_a.text(
        4.0,
        53.3,
        "Rice",
        fontsize=6.4,
        fontweight="bold",
        color=BLUE_TXT,
        ha="left",
        va="center",
        zorder=4,
    )
    t_rc_sp._bg_color = BLUE_BG
    t_rc_tag = ax_a.text(
        96.0,
        53.3,
        "Thousands of TADs (~1/4 genome) " + _cite(106),
        fontsize=6.05,
        fontweight="bold",
        color=BLUE_TXT,
        ha="right",
        va="center",
        zorder=4,
    )
    t_rc_tag._bg_color = BLUE_BG

    # Left schematic: Hi-C TAD triangles with TCP-motif boundaries + non-TAD gap
    base_y = 38.2
    ax_a.plot((4.5, 45.5), (base_y, base_y), color=GREY_DARK, lw=1.3, zorder=3)
    tad_tri = (
        (6.0, 17.6, 45.2),
        (17.6, 29.2, 45.2),
        (34.6, 44.2, 43.8),
    )
    for xl, xr, top_y in tad_tri:
        tri = mpatches.Polygon(
            ((xl, base_y), (0.5 * (xl + xr), top_y), (xr, base_y)),
            closed=True,
            facecolor=BLUE_BG,
            edgecolor=BLUE,
            lw=0.85,
            zorder=4,
        )
        ax_a.add_patch(tri)
    for bx in (6.0, 17.6, 29.2, 34.6, 44.2):
        diam = mpatches.RegularPolygon((bx, base_y), numVertices=4, radius=1.5, facecolor=ORANGE, edgecolor=ORANGE_TXT, lw=0.5, zorder=6)
        ax_a.add_patch(diam)
    t_tad_lbl = ax_a.text(17.6, 47.4, "TADs", fontsize=6.0, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5)
    t_tad_lbl._bg_color = "#FAFAFA"
    t_tcp_lbl = ax_a.text(25.0, 33.1, "TCP-motif boundaries", fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    t_tcp_lbl._bg_color = "#FAFAFA"
    ax_a.plot((17.6, 17.6), (35.1, 36.4), color=ORANGE_TXT, lw=0.75, zorder=5)

    # Right text block
    t_rc_txt = ax_a.text(
        49.2,
        40.3,
        "Thousands of TADs cover\n~1/4 of the genome;\nboundaries enriched for\nTCP DNA motifs " + _cite(106),
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        linespacing=1.22,
        zorder=5,
    )
    t_rc_txt._bg_color = "#FAFAFA"

    # --- Species Card 3: Maize (ref 104) ---
    _draw_card(ax_a, 1.0, 1.2, 98.0, 26.8, facecolor="#FAFAFA", edgecolor=ORANGE, lw=0.75, radius=2.0, zorder=1)
    _draw_card(ax_a, 2.0, 20.8, 96.0, 6.4, facecolor=ORANGE_BG, edgecolor="none", lw=0.0, radius=1.2, zorder=2)
    t_mz_sp = ax_a.text(
        4.0,
        24.0,
        "Maize",
        fontsize=6.4,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="center",
        zorder=4,
    )
    t_mz_sp._bg_color = ORANGE_BG
    t_mz_tag = ax_a.text(
        96.0,
        24.0,
        "Long-range CRE\u2013gene loops " + _cite(104),
        fontsize=6.05,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="right",
        va="center",
        zorder=4,
    )
    t_mz_tag._bg_color = ORANGE_BG

    # Left schematic: distal CRE looped to target gene across intervening DNA
    mz_y = 8.4
    ax_a.plot((4.5, 45.5), (mz_y, mz_y), color=GREY_DARK, lw=1.35, zorder=3)
    for sx in (18.5, 22.0, 25.5, 29.0):
        ax_a.plot((sx, sx), (mz_y - 0.8, mz_y + 0.8), color=GREY_BAND, lw=0.8, zorder=3)
    cre_box = mpatches.Rectangle((6.2, mz_y - 1.6), 9.4, 3.2, facecolor=ORANGE, edgecolor=ORANGE_TXT, lw=0.55, zorder=4)
    gene_box = mpatches.Rectangle((33.5, mz_y - 1.6), 10.2, 3.2, facecolor=GREEN, edgecolor=GREEN_TXT, lw=0.55, zorder=4)
    ax_a.add_patch(cre_box)
    ax_a.add_patch(gene_box)
    ax_a.plot((34.2, 34.2), (mz_y + 1.6, mz_y + 4.3), color=GREEN_TXT, lw=0.85, zorder=5)
    ax_a.annotate("", xy=(38.6, mz_y + 4.3), xytext=(34.0, mz_y + 4.3), arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=0.85, mutation_scale=6), zorder=5)
    mz_loop = mpatches.FancyArrowPatch(
        (10.9, mz_y + 1.9),
        (33.2, mz_y + 2.0),
        connectionstyle="arc3,rad=-0.48",
        arrowstyle="-|>",
        color=ORANGE_TXT,
        lw=1.4,
        mutation_scale=8,
        zorder=5,
    )
    ax_a.add_patch(mz_loop)
    t_mz_lp = ax_a.text(22.2, 17.8, "Chromatin loop", fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    t_mz_lp._bg_color = "#FAFAFA"
    t_cre = ax_a.text(10.9, 4.0, "Distal CRE", fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    t_cre._bg_color = "#FAFAFA"
    t_gn = ax_a.text(38.6, 4.0, "Gene", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)
    t_gn._bg_color = "#FAFAFA"

    # Right text block
    t_mz_txt = ax_a.text(
        49.2,
        11.0,
        "Chromatin loops link\ndistal cis-regulatory\nelements (CREs) directly\nto target genes " + _cite(104),
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        linespacing=1.22,
        zorder=5,
    )
    t_mz_txt._bg_color = "#FAFAFA"

    # ------------------------------------------------------------------
    # PANEL (b): Plant lncRNAs and condensates in Arabidopsis
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.505, 0.025, 0.483, 0.895))
    ax_b.axis("off")
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)

    # --- Top Module: lncRNA chromatin & Pol II control (refs 49, 105, 107) ---
    _draw_card(ax_b, 1.0, 44.2, 98.0, 54.6, facecolor="#FAFAFA", edgecolor=BLUE, lw=0.75, radius=2.0, zorder=1)
    _draw_card(ax_b, 2.0, 91.4, 96.0, 6.4, facecolor=BLUE_BG, edgecolor="none", lw=0.0, radius=1.2, zorder=2)
    t_b1_hdr = ax_b.text(
        50.0,
        94.6,
        "lncRNA chromatin & Pol II control " + _cite(49, 105, 107),
        fontsize=6.45,
        fontweight="bold",
        color=BLUE_TXT,
        ha="center",
        va="center",
        zorder=4,
    )
    t_b1_hdr._bg_color = BLUE_BG

    # Sub-card 1: Local chromatin loops (APOLO ref 107; COLDAIR & COLDWRAP at FLC ref 49)
    _draw_card(ax_b, 3.0, 68.4, 94.0, 21.6, facecolor=GREEN_BG, edgecolor=GREEN, lw=0.65, radius=1.5, zorder=2)

    # Left omega-loop schematic with wavy lncRNA feeding cleanly into PcG at loop base
    ax_b.plot((6.0, 21.5), (74.2, 74.2), color=GREY_DARK, lw=1.45, zorder=3)
    ax_b.plot((33.5, 44.5), (74.2, 74.2), color=GREY_DARK, lw=1.45, zorder=3)
    theta = np.linspace(-0.42 * np.pi, 1.42 * np.pi, 80)
    lx = 27.5 + 6.4 * np.cos(theta)
    ly = 81.4 + 5.7 * np.sin(theta)
    ax_b.plot(lx, ly, color=GREEN_TXT, lw=1.55, zorder=3)
    # Polycomb complex bridging loop base
    pcg = mpatches.FancyBboxPatch((22.3, 73.2), 10.4, 4.6, boxstyle="round,pad=0.0,rounding_size=1.5", facecolor=PURPLE, edgecolor=BLACK, lw=0.5, zorder=5)
    ax_b.add_patch(pcg)
    t_pcg = ax_b.text(27.5, 75.5, "PcG", fontsize=6.0, fontweight="bold", color="#FFFFFF", ha="center", va="center", zorder=6)
    t_pcg._bg_color = PURPLE
    # Wavy blue lncRNA tethered directly into PcG on left without crossing loop flank
    _draw_wavy_strand(ax_b, 6.2, 21.8, 76.6, amp=0.95, cycles=2.2, color=BLUE, lw=1.35, zorder=4)
    t_lnc_sm = ax_b.text(12.6, 81.4, "lncRNA", fontsize=6.0, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5)
    t_lnc_sm._bg_color = GREEN_BG
    t_lp_lbl = ax_b.text(27.5, 70.6, "Local loop", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)
    t_lp_lbl._bg_color = GREEN_BG

    # Right text block
    t_loop_txt = ax_b.text(
        48.5,
        79.2,
        r"$\it{APOLO}$: local loop "
        + _cite(107)
        + "\n"
        + r"$\it{COLDAIR}$ & $\it{COLDWRAP}$:"
        + "\n"
        + r"Polycomb $\it{FLC}$ repressive"
        + "\n"
        + "loop (vernalisation) "
        + _cite(49),
        fontsize=6.0,
        color=BLACK,
        ha="left",
        va="center",
        linespacing=1.22,
        zorder=5,
    )
    t_loop_txt._bg_color = GREEN_BG

    # Sub-card 2: RNAPII collision (SVALKA suppresses CBF1 ref 105)
    _draw_card(ax_b, 3.0, 46.0, 94.0, 20.8, facecolor=RED_BG, edgecolor=RED, lw=0.65, radius=1.5, zorder=2)

    # Left schematic: converging RNAPII on CBF1 vs SVALKA
    col_y = 54.0
    ax_b.plot((6.0, 44.0), (col_y, col_y), color=GREY_DARK, lw=1.4, zorder=3)
    cbf_box = mpatches.Rectangle((7.0, col_y - 1.4), 11.2, 2.8, facecolor=BLUE, edgecolor=BLUE_TXT, lw=0.5, zorder=4)
    svk_box = mpatches.Rectangle((31.8, col_y - 1.4), 11.2, 2.8, facecolor=RED, edgecolor=RED_TXT, lw=0.5, zorder=4)
    ax_b.add_patch(cbf_box)
    ax_b.add_patch(svk_box)
    # Two converging RNAPII ovals with visible arrow shafts
    pol_l = mpatches.Ellipse((14.2, 58.8), 6.2, 3.8, facecolor=BLUE, edgecolor=BLUE_TXT, lw=0.5, zorder=5)
    pol_r = mpatches.Ellipse((35.8, 58.8), 6.2, 3.8, facecolor=RED, edgecolor=RED_TXT, lw=0.5, zorder=5)
    ax_b.add_patch(pol_l)
    ax_b.add_patch(pol_r)
    ax_b.annotate("", xy=(22.8, 58.8), xytext=(17.5, 58.8), arrowprops=dict(arrowstyle="-|>", color=BLUE_TXT, lw=1.0, mutation_scale=7), zorder=5)
    ax_b.annotate("", xy=(27.2, 58.8), xytext=(32.5, 58.8), arrowprops=dict(arrowstyle="-|>", color=RED_TXT, lw=1.0, mutation_scale=7), zorder=5)
    # Collision spark starburst
    star_ang = np.linspace(0.0, 2.0 * np.pi, 16, endpoint=False)
    star_r = np.where(np.arange(16) % 2 == 0, 2.3, 1.0)
    star_pts = np.column_stack((25.0 + star_r * np.cos(star_ang), 58.8 + star_r * np.sin(star_ang)))
    spark = mpatches.Polygon(star_pts, closed=True, facecolor=ORANGE, edgecolor=RED_TXT, lw=0.55, zorder=6)
    ax_b.add_patch(spark)

    t_pol_hdr = ax_b.text(25.0, 64.0, "RNAPII collision", fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=5)
    t_pol_hdr._bg_color = RED_BG
    t_cbf = ax_b.text(12.6, 49.0, "CBF1", fontsize=6.0, fontweight="bold", fontstyle="italic", color=BLUE_TXT, ha="center", va="center", zorder=5)
    t_cbf._bg_color = RED_BG
    t_svk = ax_b.text(37.4, 49.0, "SVALKA", fontsize=6.0, fontweight="bold", fontstyle="italic", color=RED_TXT, ha="center", va="center", zorder=5)
    t_svk._bg_color = RED_BG

    # Right text block
    t_svk_txt = ax_b.text(
        48.5,
        56.4,
        r"$\it{SVALKA}$ suppresses"
        + "\n"
        + r"$\it{CBF1}$ via RNAPII"
        + "\n"
        + "collision "
        + _cite(105),
        fontsize=6.05,
        color=BLACK,
        ha="left",
        va="center",
        linespacing=1.28,
        zorder=5,
    )
    t_svk_txt._bg_color = RED_BG

    # --- Bottom Module: Plant biomolecular condensates (refs 100, 102) ---
    _draw_card(ax_b, 1.0, 1.2, 98.0, 40.4, facecolor="#FAFAFA", edgecolor=PURPLE, lw=0.75, radius=2.0, zorder=1)
    _draw_card(ax_b, 2.0, 34.2, 96.0, 6.4, facecolor=PURPLE_BG, edgecolor="none", lw=0.0, radius=1.2, zorder=2)
    t_b2_hdr = ax_b.text(
        50.0,
        37.4,
        "Plant biomolecular condensates " + _cite(100, 102),
        fontsize=6.45,
        fontweight="bold",
        color=PURPLE,
        ha="center",
        va="center",
        zorder=4,
    )
    t_b2_hdr._bg_color = PURPLE_BG

    tile_w = 45.8
    tile_h = 29.4
    tx_l, tx_r = (3.0, 51.2)
    ty_c = 3.0

    # Left tile: FLL2 promotes FCA bodies (ref 102)
    _draw_card(ax_b, tx_l, ty_c, tile_w, tile_h, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.65, radius=1.5, zorder=2)
    t_fca_hdr = ax_b.text(tx_l + 0.5 * tile_w, 29.8, "FCA nuclear bodies", fontsize=6.15, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=4)
    t_fca_hdr._bg_color = BLUE_BG

    disp_fca_x = (8.0, 12.2, 16.5, 9.8, 14.5, 11.2)
    disp_fca_y = (24.0, 24.5, 22.8, 19.6, 19.2, 21.8)
    disp_fca_c = (GREEN, BLUE, GREEN, BLUE, GREEN, BLUE)
    ax_b.scatter(disp_fca_x, disp_fca_y, s=11.0, color=disp_fca_c, edgecolors="none", zorder=4)
    ax_b.annotate("", xy=(28.8, 21.6), xytext=(19.8, 21.6), arrowprops=dict(arrowstyle="-|>", color=BLUE_TXT, lw=1.05, mutation_scale=7), zorder=5)
    t_fll_arr = ax_b.text(24.3, 24.6, "+FLL2", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)
    t_fll_arr._bg_color = BLUE_BG

    fca_drop = mpatches.Circle((37.6, 21.6), radius=5.0, facecolor="#FFFFFF", edgecolor=BLUE, lw=1.05, zorder=4)
    ax_b.add_patch(fca_drop)
    in_x = 37.6 + np.array((-2.2, 0.2, 2.1, -1.6, 1.4, -0.2, 2.3, -2.1))
    in_y = 21.6 + np.array((1.8, 2.4, 1.3, -0.4, -1.9, -2.3, -0.5, -1.9))
    in_c = (GREEN, BLUE, GREEN, BLUE, GREEN, BLUE, BLUE, GREEN)
    ax_b.scatter(in_x, in_y, s=9.5, color=in_c, edgecolors="none", zorder=5)

    t_fca_d = ax_b.text(12.2, 14.5, "Diffuse", fontsize=6.0, fontweight="bold", color=GREY_DARK, ha="center", va="center", zorder=5)
    t_fca_d._bg_color = BLUE_BG
    t_fca_b = ax_b.text(37.6, 14.5, "FCA body", fontsize=6.0, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5)
    t_fca_b._bg_color = BLUE_BG

    t_fca_ft = ax_b.text(
        tx_l + 0.5 * tile_w,
        7.8,
        "FLL2 promotes FCA\n3\u2032-processing bodies " + _cite(102),
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.22,
        zorder=5,
    )
    t_fca_ft._bg_color = BLUE_BG

    # Right tile: ELF3 temperature-responsive droplets (ref 100)
    _draw_card(ax_b, tx_r, ty_c, tile_w, tile_h, facecolor=ORANGE_BG, edgecolor=ORANGE, lw=0.65, radius=1.5, zorder=2)
    t_elf_hdr = ax_b.text(tx_r + 0.5 * tile_w, 29.8, "ELF3 thermosensor", fontsize=6.15, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=4)
    t_elf_hdr._bg_color = ORANGE_BG

    disp_e_x = (56.2, 60.4, 64.2, 57.6, 62.6, 59.8)
    disp_e_y = (24.0, 24.5, 22.8, 19.6, 19.2, 21.8)
    ax_b.scatter(disp_e_x, disp_e_y, s=10.5, color=PURPLE, edgecolors="none", zorder=4)
    ax_b.annotate("", xy=(77.0, 21.6), xytext=(68.0, 21.6), arrowprops=dict(arrowstyle="-|>", color=ORANGE_TXT, lw=1.05, mutation_scale=7), zorder=5)
    t_tmp_up = ax_b.text(72.5, 24.6, "Warming", fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    t_tmp_up._bg_color = ORANGE_BG

    elf_drop = mpatches.Circle((85.8, 21.6), radius=5.0, facecolor="#FFFFFF", edgecolor=ORANGE, lw=1.1, zorder=4)
    ax_b.add_patch(elf_drop)
    ex_in = 85.8 + np.array((-2.0, 0.3, 2.2, -1.5, 1.5, -0.3, 2.0, -2.0))
    ey_in = 21.6 + np.array((1.8, 2.3, 1.1, -0.3, -1.8, -2.2, -0.7, -1.8))
    ax_b.scatter(ex_in, ey_in, s=9.5, color=PURPLE, edgecolors="none", zorder=5)

    t_cool = ax_b.text(60.2, 14.5, "Cool", fontsize=6.0, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5)
    t_cool._bg_color = ORANGE_BG
    t_warm = ax_b.text(85.8, 14.5, "Warm", fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    t_warm._bg_color = ORANGE_BG

    t_elf_ft = ax_b.text(
        tx_r + 0.5 * tile_w,
        7.8,
        "ELF3 forms temperature-\nresponsive droplets " + _cite(100),
        fontsize=6.0,
        color=BLACK,
        ha="center",
        va="center",
        linespacing=1.22,
        zorder=5,
    )
    t_elf_ft._bg_color = ORANGE_BG

    _ = rng.random()

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig48_4_plant_chromatin_architecture")
    check_and_save(fig, out_stem)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Render Figure 48.4.")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.outdir)


if __name__ == "__main__":
    main()