# FILE: fig52_2_cne_and_evolutionary_ratchets.py
"""Figure 52.2: Constructive neutral evolution and evolutionary ratchets.

Schematic and conceptual model drawn for this book from Chapter 52
theory and cited literature (refs 8, 31, 32, 33). Panel (b) depicts
illustrative theoretical trajectories rather than raw empirical data.
"""

import argparse
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Wedge
import numpy as np

MM = 1.0 / 25.4

BLUE = "#1F72AE"
BLUE_TXT = "#135280"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
GREY_TXT = "#6B6B6B"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
DARK_TXT = "#1F1F1F"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_luminance(color):
    r_val, g_val, b_val, _alpha = to_rgba(color)
    channels = []
    for ch in (r_val, g_val, b_val):
        if ch <= 0.03928:
            channels.append(ch / 12.92)
        else:
            channels.append(((ch + 0.055) / 1.055) ** 2.4)
    c_r, c_g, c_b = channels
    return 0.2126 * c_r + 0.7152 * c_g + 0.0722 * c_b


def _contrast_ratio(fg_color, bg_color):
    l_fg = _rel_luminance(fg_color)
    l_bg = _rel_luminance(bg_color)
    lighter = max(l_fg, l_bg)
    darker = min(l_fg, l_bg)
    return (lighter + 0.05) / (darker + 0.05)


def _collect_visible_texts(fig):
    items = []
    for txt in fig.texts:
        if txt.get_visible() and txt.get_text().strip():
            items.append((txt, None, False))
    for ax in fig.axes:
        is_data_ax = bool(ax.axison)
        for txt in ax.texts:
            if txt.get_visible() and txt.get_text().strip():
                items.append((txt, ax, is_data_ax))
        for special in (ax.title, ax.xaxis.label, ax.yaxis.label):
            if special.get_visible() and special.get_text().strip():
                items.append((special, ax, False))
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for txt in leg.get_texts():
                if txt.get_visible() and txt.get_text().strip():
                    items.append((txt, ax, False))
        if is_data_ax:
            x_lo, x_hi = sorted(ax.get_xlim())
            y_lo, y_hi = sorted(ax.get_ylim())
            eps_x = max(abs(x_hi - x_lo) * 1e-6, 1e-12)
            eps_y = max(abs(y_hi - y_lo) * 1e-6, 1e-12)
            for tick in ax.xaxis.get_major_ticks():
                loc = tick.get_loc()
                if (x_lo - eps_x) <= loc <= (x_hi + eps_x):
                    lbl = tick.label1
                    if lbl.get_visible() and lbl.get_text().strip():
                        items.append((lbl, ax, False))
            for tick in ax.yaxis.get_major_ticks():
                loc = tick.get_loc()
                if (y_lo - eps_y) <= loc <= (y_hi + eps_y):
                    lbl = tick.label1
                    if lbl.get_visible() and lbl.get_text().strip():
                        items.append((lbl, ax, False))
    return items


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.get_window_extent(renderer=renderer)
    fig_w = fig_bbox.width
    fig_h = fig_bbox.height

    errors = []
    text_entries = _collect_visible_texts(fig)
    bboxes = []

    for txt, ax, check_ax_frame in text_entries:
        label_str = txt.get_text().replace("\n", " | ")
        fsize = float(txt.get_fontsize())
        if fsize < 6.0 - 1e-6:
            errors.append(f"Font size < 6.0 pt ({fsize:.2f} pt): {label_str}")

        bg_color = getattr(txt, "_bg_color", None)
        if bg_color is None:
            bbox_patch = txt.get_bbox_patch()
            if bbox_patch is not None:
                bg_color = bbox_patch.get_facecolor()
            else:
                bg_color = "#FFFFFF"
        ratio = _contrast_ratio(txt.get_color(), bg_color)
        if ratio < 4.5 - 1e-6:
            errors.append(
                f"Low WCAG contrast ({ratio:.2f}:1 < 4.5:1) for {label_str}"
            )

        bb = txt.get_window_extent(renderer=renderer)
        margin_px = 2.0
        if (
            bb.x0 < margin_px
            or bb.y0 < margin_px
            or bb.x1 > (fig_w - margin_px)
            or bb.y1 > (fig_h - margin_px)
        ):
            errors.append(
                f"Out of figure bounds (margin {margin_px} px): {label_str}"
            )

        if check_ax_frame and ax is not None:
            ax_bb = ax.get_window_extent(renderer=renderer)
            if (
                bb.x0 < ax_bb.x0
                or bb.y0 < ax_bb.y0
                or bb.x1 > ax_bb.x1
                or bb.y1 > ax_bb.y1
            ):
                errors.append(
                    f"Annotation crosses data axes frame: {label_str}"
                )

        bboxes.append((bb, label_str))

    n_boxes = len(bboxes)
    for idx_a in range(n_boxes):
        bb_a, name_a = bboxes[idx_a]
        for idx_b in range(idx_a + 1, n_boxes):
            bb_b, name_b = bboxes[idx_b]
            overlaps_x = (bb_a.x0 < bb_b.x1) and (bb_b.x0 < bb_a.x1)
            overlaps_y = (bb_a.y0 < bb_b.y1) and (bb_b.y0 < bb_a.y1)
            if overlaps_x and overlaps_y:
                errors.append(
                    f"Text overlap: '{name_a}' overlaps '{name_b}'"
                )

    if errors:
        raise RuntimeError(
            "Figure layout gate failed:\n" + "\n".join(errors)
        )

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def _draw_vatpase_ring(ax, cx, cy, ring_r, sub_r, mode):
    n_sub = 6
    angles_deg = tuple(90.0 + idx * 60.0 for idx in range(n_sub))
    positions = []
    for ang_deg in angles_deg:
        rad = math.radians(ang_deg)
        positions.append((cx + ring_r * math.cos(rad), cy + ring_r * math.sin(rad)))

    for idx in range(n_sub):
        next_idx = (idx + 1) % n_sub
        x1, y1 = positions[idx]
        x2, y2 = positions[next_idx]
        bond_col = PURPLE if mode == "obligate" else GREY_BAND
        bond_lw = 1.15 if mode == "obligate" else 0.9
        ax.plot((x1, x2), (y1, y2), color=bond_col, linewidth=bond_lw, zorder=2)

    for idx in range(n_sub):
        sx, sy = positions[idx]
        if mode == "ancestral":
            face_col = BLUE_BG
            edge_col = BLUE
        else:
            is_p1 = (idx % 2) == 0
            face_col = BLUE_BG if is_p1 else GREEN_BG
            edge_col = BLUE if is_p1 else GREEN

        sub = Circle(
            (sx, sy),
            radius=sub_r,
            facecolor=face_col,
            edgecolor=edge_col,
            linewidth=0.85,
            zorder=4,
        )
        ax.add_patch(sub)

        if mode == "obligate":
            ang_deg = angles_deg[idx]
            is_p1 = (idx % 2) == 0
            lost_theta = (ang_deg + 90.0) if is_p1 else (ang_deg - 90.0)
            lost_wedge = Wedge(
                (sx, sy),
                r=sub_r * 0.94,
                theta1=lost_theta - 38.0,
                theta2=lost_theta + 38.0,
                facecolor=RED_BG,
                edgecolor=RED,
                linewidth=0.65,
                zorder=5,
            )
            ax.add_patch(lost_wedge)

    if mode == "ancestral":
        center_lbl = "A"
        center_col = BLUE_TXT
    elif mode == "redundant":
        center_lbl = "P1/P2"
        center_col = DARK_TXT
    else:
        center_lbl = "P1+P2"
        center_col = RED_TXT

    t_center = ax.text(
        cx,
        cy,
        center_lbl,
        ha="center",
        va="center",
        fontsize=6.0,
        fontweight="bold",
        color=center_col,
        zorder=6,
    )
    t_center._bg_color = "#FAFAFA"


def _draw_panel_a(ax):
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    ax.text(
        0.50,
        0.985,
        "Constructive neutral evolution (CNE)",
        ha="center",
        va="top",
        fontsize=8.0,
        fontweight="bold",
        color=DARK_TXT,
    )
    ax.text(
        0.50,
        0.930,
        "Biased variation, epistasis & excess capacity " + _cite(8, 31),
        ha="center",
        va="top",
        fontsize=6.3,
        color=GREY_TXT,
    )

    # Top track: three-stage neutral complexification (refs 8, 31)
    box_w = 0.275
    box_h = 0.335
    box_y = 0.525
    stage_x = (0.015, 0.362, 0.710)
    stage_bg = (BLUE_BG, ORANGE_BG, RED_BG)
    stage_edge = (BLUE, ORANGE, RED)
    stage_titles = (
        "1. Excess capacity",
        "2. Epistatic masking",
        "3. Obligate complex",
    )
    stage_title_cols = (BLUE_TXT, ORANGE_TXT, RED_TXT)
    stage_bodies = (
        "Protein A acts alone;\npartner B nearby",
        "Neutral loss in A\nmasked by B " + _cite(8),
        "Both required;\nstepwise path " + _cite(31),
    )

    for idx_s in range(len(stage_x)):
        bx = stage_x[idx_s]
        bg_c = stage_bg[idx_s]
        ed_c = stage_edge[idx_s]
        rect = FancyBboxPatch(
            (bx, box_y),
            box_w,
            box_h,
            boxstyle="round,pad=0.010,rounding_size=0.022",
            facecolor=bg_c,
            edgecolor=ed_c,
            linewidth=0.8,
            zorder=1,
        )
        ax.add_patch(rect)

        t_hd = ax.text(
            bx + box_w * 0.5,
            box_y + box_h - 0.018,
            stage_titles[idx_s],
            ha="center",
            va="top",
            fontsize=6.1,
            fontweight="bold",
            color=stage_title_cols[idx_s],
            zorder=6,
        )
        t_hd._bg_color = bg_c

        t_bd = ax.text(
            bx + box_w * 0.5,
            box_y + 0.020,
            stage_bodies[idx_s],
            ha="center",
            va="bottom",
            fontsize=6.0,
            color=DARK_TXT,
            linespacing=1.15,
            zorder=6,
        )
        t_bd._bg_color = bg_c

    ic_y = box_y + 0.188
    ax.add_patch(Circle((0.105, ic_y), 0.035, facecolor=BLUE, edgecolor="#164F79", lw=0.7, zorder=4))
    t_a1 = ax.text(0.105, ic_y, "A", ha="center", va="center", fontsize=6.2, fontweight="bold", color="#FFFFFF", zorder=5)
    t_a1._bg_color = BLUE
    ax.add_patch(Circle((0.205, ic_y), 0.031, facecolor=GREEN_TXT, edgecolor="#074B38", lw=0.7, zorder=4))
    t_b1 = ax.text(0.205, ic_y, "B", ha="center", va="center", fontsize=6.2, fontweight="bold", color="#FFFFFF", zorder=5)
    t_b1._bg_color = GREEN_TXT
    ax.plot((0.143, 0.171), (ic_y, ic_y), color=GREY_TXT, lw=0.8, linestyle=":", zorder=3)

    ax.add_patch(Circle((0.460, ic_y), 0.035, facecolor=ORANGE_TXT, edgecolor="#6E3500", lw=0.7, zorder=4))
    t_a2 = ax.text(0.460, ic_y, "A*", ha="center", va="center", fontsize=6.0, fontweight="bold", color="#FFFFFF", zorder=5)
    t_a2._bg_color = ORANGE_TXT
    ax.add_patch(Circle((0.535, ic_y), 0.031, facecolor=GREEN_TXT, edgecolor="#074B38", lw=0.7, zorder=4))
    t_b2 = ax.text(0.535, ic_y, "B", ha="center", va="center", fontsize=6.2, fontweight="bold", color="#FFFFFF", zorder=5)
    t_b2._bg_color = GREEN_TXT
    ax.plot((0.494, 0.504), (ic_y, ic_y), color=DARK_TXT, lw=1.2, zorder=3)

    lock_box = FancyBboxPatch(
        (0.768, ic_y - 0.043),
        0.160,
        0.086,
        boxstyle="round,pad=0.006,rounding_size=0.035",
        facecolor="none",
        edgecolor=PURPLE,
        linewidth=1.0,
        linestyle="--",
        zorder=3,
    )
    ax.add_patch(lock_box)
    ax.add_patch(Circle((0.812, ic_y), 0.033, facecolor=RED, edgecolor="#8A1B17", lw=0.7, zorder=4))
    t_a3 = ax.text(0.812, ic_y, "A*", ha="center", va="center", fontsize=6.0, fontweight="bold", color="#FFFFFF", zorder=5)
    t_a3._bg_color = RED
    ax.add_patch(Circle((0.884, ic_y), 0.033, facecolor=PURPLE, edgecolor="#3B3863", lw=0.7, zorder=4))
    t_b3 = ax.text(0.884, ic_y, "B*", ha="center", va="center", fontsize=6.0, fontweight="bold", color="#FFFFFF", zorder=5)
    t_b3._bg_color = PURPLE

    for ax1, ax2 in ((0.302, 0.350), (0.649, 0.698)):
        arr = FancyArrowPatch(
            (ax1, box_y + box_h * 0.52),
            (ax2, box_y + box_h * 0.52),
            arrowstyle="-|>",
            mutation_scale=8.0,
            color=DARK_TXT,
            linewidth=0.95,
            zorder=7,
        )
        ax.add_patch(arr)

    ax.plot((0.02, 0.98), (0.488, 0.488), color=GREY_BAND, linewidth=0.65, zorder=1)

    # Bottom track: fungal V-ATPase ring ancestral test (ref 32)
    ax.text(
        0.50,
        0.468,
        "Ancestral test: fungal V-ATPase ring " + _cite(32),
        ha="center",
        va="top",
        fontsize=7.0,
        fontweight="bold",
        color=DARK_TXT,
    )

    ring_panel = FancyBboxPatch(
        (0.015, 0.016),
        0.970,
        0.396,
        boxstyle="round,pad=0.008,rounding_size=0.022",
        facecolor="#FAFAFA",
        edgecolor=GREY_BAND,
        linewidth=0.7,
        zorder=1,
    )
    ax.add_patch(ring_panel)

    ring_y = 0.272
    _draw_vatpase_ring(ax, 0.145, ring_y, ring_r=0.072, sub_r=0.023, mode="ancestral")
    _draw_vatpase_ring(ax, 0.495, ring_y, ring_r=0.072, sub_r=0.023, mode="redundant")
    _draw_vatpase_ring(ax, 0.845, ring_y, ring_r=0.072, sub_r=0.023, mode="obligate")

    arr_r1 = FancyArrowPatch(
        (0.268, ring_y - 0.012),
        (0.372, ring_y - 0.012),
        arrowstyle="-|>",
        mutation_scale=8.5,
        color=BLUE,
        linewidth=1.0,
        zorder=7,
    )
    ax.add_patch(arr_r1)
    t_dup = ax.text(
        0.320,
        ring_y + 0.018,
        "Gene\nduplication",
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=BLUE_TXT,
        linespacing=1.10,
    )
    t_dup._bg_color = "#FAFAFA"

    arr_r2 = FancyArrowPatch(
        (0.618, ring_y - 0.012),
        (0.722, ring_y - 0.012),
        arrowstyle="-|>",
        mutation_scale=8.5,
        color=RED,
        linewidth=1.0,
        zorder=7,
    )
    ax.add_patch(arr_r2)
    t_mut = ax.text(
        0.670,
        ring_y + 0.018,
        "1 mut /\nlineage",
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=RED_TXT,
        linespacing=1.10,
    )
    t_mut._bg_color = "#FAFAFA"

    ring_caps = (
        (0.155, "Ancestral homomer\n(all interfaces intact)", DARK_TXT),
        (0.495, "Redundant paralogues\n(P1 & P2 compatible)", DARK_TXT),
        (0.835, "Complementary loss;\nno novel function " + _cite(32), RED_TXT),
    )
    for rx, rtxt, rcol in ring_caps:
        tr = ax.text(
            rx,
            0.038,
            rtxt,
            ha="center",
            va="bottom",
            fontsize=6.0,
            color=rcol,
            linespacing=1.15,
            zorder=6,
        )
        tr._bg_color = "#FAFAFA"


def _draw_panel_b(ax_curve, ax_ratchet):
    # Conceptual trajectory curves (illustrative, no fabricated empirical data)
    x_vals = np.linspace(0.0, 1.0, 160)
    y_none = np.full_like(x_vals, 0.96)
    y_type1 = 0.96 * np.exp(-1.15 * x_vals)
    y_type2 = 0.96 * np.exp(-2.05 * x_vals)
    y_synergy = 0.96 * np.exp(-5.10 * x_vals)

    ax_curve.fill_between(x_vals, 0.0, y_synergy, color=RED_BG, alpha=0.65, zorder=1)
    ax_curve.plot(
        x_vals,
        y_none,
        color=GREY_TXT,
        linewidth=1.1,
        linestyle="--",
        label="No ratcheting",
        zorder=2,
    )
    ax_curve.plot(
        x_vals,
        y_type1,
        color=ORANGE,
        linewidth=1.45,
        label="Class I (costly in single cells)",
        zorder=3,
    )
    ax_curve.plot(
        x_vals,
        y_type2,
        color=BLUE,
        linewidth=1.45,
        label="Class II (lowers reversion prob.)",
        zorder=4,
    )
    ax_curve.plot(
        x_vals,
        y_synergy,
        color=RED,
        linewidth=1.9,
        label="Class I + II (synergistic) " + _cite(33),
        zorder=5,
    )

    ax_curve.set_xlim(0.0, 1.02)
    ax_curve.set_ylim(0.0, 1.08)
    ax_curve.set_xticks((0.0, 0.33, 0.67, 1.0))
    ax_curve.set_xticklabels(("0", "Low", "Moderate", "High"), fontsize=6.5, color=DARK_TXT)
    ax_curve.set_yticks((0.0, 0.48, 0.96))
    ax_curve.set_yticklabels(("0", "Mid", "High"), fontsize=6.5, color=DARK_TXT)
    ax_curve.set_xlabel(
        "Accumulated ratcheting mutations (illustrative)",
        fontsize=6.9,
        color=DARK_TXT,
        labelpad=2.5,
    )
    ax_curve.set_ylabel(
        "Reversion propensity",
        fontsize=7.0,
        color=DARK_TXT,
        labelpad=3.0,
    )
    ax_curve.set_title(
        "Synergistic ratcheting mutations " + _cite(33),
        fontsize=7.8,
        fontweight="bold",
        color=DARK_TXT,
        pad=5.0,
    )
    ax_curve.spines["top"].set_visible(False)
    ax_curve.spines["right"].set_visible(False)

    ax_curve.text(
        0.04,
        0.06,
        "Conceptual model\n(illustrative)",
        ha="left",
        va="bottom",
        fontsize=6.0,
        color=GREY_TXT,
        linespacing=1.15,
        zorder=6,
    )

    leg = ax_curve.legend(
        loc="upper right",
        bbox_to_anchor=(1.0, 0.87),
        fontsize=6.0,
        frameon=True,
        facecolor="#FFFFFF",
        edgecolor=GREY_BAND,
        framealpha=0.96,
        handlelength=1.6,
        labelspacing=0.28,
        borderpad=0.35,
    )
    leg.get_frame().set_linewidth(0.5)

    # Bottom schematic strip: irreversible ratchet between single cells & clusters
    ax_ratchet.set_xlim(0.0, 1.0)
    ax_ratchet.set_ylim(0.0, 1.0)
    ax_ratchet.axis("off")

    outer = FancyBboxPatch(
        (0.01, 0.04),
        0.98,
        0.92,
        boxstyle="round,pad=0.012,rounding_size=0.035",
        facecolor="#FAFAFA",
        edgecolor=GREY_BAND,
        linewidth=0.75,
        zorder=1,
    )
    ax_ratchet.add_patch(outer)

    left_box = FancyBboxPatch(
        (0.035, 0.27),
        0.23,
        0.47,
        boxstyle="round,pad=0.010,rounding_size=0.035",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=0.85,
        zorder=2,
    )
    ax_ratchet.add_patch(left_box)
    t_lb = ax_ratchet.text(
        0.15,
        0.505,
        "Unicellular\nstate",
        ha="center",
        va="center",
        fontsize=6.2,
        fontweight="bold",
        color=BLUE_TXT,
        linespacing=1.16,
        zorder=4,
    )
    t_lb._bg_color = BLUE_BG

    right_box = FancyBboxPatch(
        (0.705, 0.27),
        0.26,
        0.47,
        boxstyle="round,pad=0.010,rounding_size=0.035",
        facecolor=GREEN_BG,
        edgecolor=GREEN,
        linewidth=0.85,
        zorder=2,
    )
    ax_ratchet.add_patch(right_box)
    t_rb = ax_ratchet.text(
        0.835,
        0.505,
        "Nascent\nmulticellular\ncluster",
        ha="center",
        va="center",
        fontsize=6.1,
        fontweight="bold",
        color=GREEN_TXT,
        linespacing=1.12,
        zorder=4,
    )
    t_rb._bg_color = GREEN_BG

    fwd_arr = FancyArrowPatch(
        (0.285, 0.63),
        (0.685, 0.63),
        arrowstyle="-|>",
        mutation_scale=9.5,
        color=GREEN,
        linewidth=1.35,
        zorder=5,
    )
    ax_ratchet.add_patch(fwd_arr)
    t_fwd = ax_ratchet.text(
        0.485,
        0.79,
        "Group formation & ratcheting",
        ha="center",
        va="bottom",
        fontsize=6.1,
        fontweight="bold",
        color=GREEN_TXT,
    )
    t_fwd._bg_color = "#FAFAFA"

    rev_arr = FancyArrowPatch(
        (0.685, 0.37),
        (0.285, 0.37),
        arrowstyle="-|>",
        mutation_scale=9.0,
        color=RED,
        linewidth=1.15,
        linestyle="--",
        zorder=5,
    )
    ax_ratchet.add_patch(rev_arr)
    ax_ratchet.plot((0.460, 0.510), (0.30, 0.44), color=RED, linewidth=1.6, zorder=6)
    ax_ratchet.plot((0.460, 0.510), (0.44, 0.30), color=RED, linewidth=1.6, zorder=6)

    t_rev = ax_ratchet.text(
        0.485,
        0.13,
        "Reversion constrained by Class I + II synergy " + _cite(33),
        ha="center",
        va="center",
        fontsize=6.0,
        color=RED_TXT,
    )
    t_rev._bg_color = "#FAFAFA"


def build_figure(out_dir):
    plt.rcParams.update(
        {
            "font.family": ["Liberation Sans", "DejaVu Sans"],
            "mathtext.fontset": "dejavusans",
            "svg.fonttype": "none",
            "savefig.dpi": 300,
            "axes.linewidth": 0.5,
            "axes.grid": False,
            "font.size": 7.0,
        }
    )

    fig = plt.figure(figsize=(160.0 * MM, 88.0 * MM), facecolor="#FFFFFF")

    fig.text(0.012, 0.935, "a", fontsize=10.0, fontweight="bold", va="bottom", color=DARK_TXT)
    fig.text(0.505, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", color=DARK_TXT)

    ax_a = fig.add_axes((0.020, 0.035, 0.472, 0.89))
    ax_b_curve = fig.add_axes((0.578, 0.415, 0.398, 0.455))
    ax_b_ratchet = fig.add_axes((0.515, 0.035, 0.465, 0.255))

    _draw_panel_a(ax_a)
    _draw_panel_b(ax_b_curve, ax_b_ratchet)

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "fig52_2_cne_and_evolutionary_ratchets")
    check_and_save(fig, out_path)
    plt.close(fig)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate Figure 52.2: CNE and evolutionary ratchets."
    )
    parser.add_argument(
        "out_dir",
        nargs="?",
        default=".",
        help="Directory to write PNG and SVG outputs.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()