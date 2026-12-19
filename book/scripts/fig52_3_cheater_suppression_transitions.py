# FILE: fig52_3_cheater_suppression_transitions.py
"""Figure 52.3: Major transitions in individuality and cheater suppression.

Schematic drawn for this book from Chapter 52 concepts and cited
literature (refs 1, 2, 24, 26, 127).
"""

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon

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
PURPLE_BG = "#EFEBF7"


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


def _draw_cell_cluster(ax, cx, cy, offsets, colors, radius=0.018, ring_col=None):
    if ring_col is not None:
        hull = Circle(
            (cx, cy),
            radius=radius * 2.55,
            facecolor="none",
            edgecolor=ring_col,
            linewidth=0.85,
            linestyle="--",
            zorder=3,
        )
        ax.add_patch(hull)
    for idx_c in range(len(offsets)):
        dx, dy = offsets[idx_c]
        fc, ec = colors[idx_c]
        ax.add_patch(
            Circle(
                (cx + dx, cy + dy),
                radius=radius,
                facecolor=fc,
                edgecolor=ec,
                linewidth=0.7,
                zorder=5,
            )
        )


def _draw_panel_a(ax):
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    ax.text(
        0.50,
        0.985,
        "Two-step transition & relatedness control",
        ha="center",
        va="top",
        fontsize=8.0,
        fontweight="bold",
        color=DARK_TXT,
    )
    ax.text(
        0.50,
        0.928,
        "Individuality transitions, bottlenecks & "
        + r"$\mathit{D.\ discoideum}$ "
        + _cite(1, 2, 26, 127),
        ha="center",
        va="top",
        fontsize=6.2,
        color=GREY_TXT,
    )

    # Top flow: Two-step major transition in individuality (ref 1)
    step1_box = FancyBboxPatch(
        (0.015, 0.700),
        0.345,
        0.180,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=0.8,
        zorder=1,
    )
    ax.add_patch(step1_box)
    t_st1_h = ax.text(
        0.1875,
        0.865,
        "Step 1: Group formation",
        ha="center",
        va="top",
        fontsize=6.2,
        fontweight="bold",
        color=BLUE_TXT,
    )
    t_st1_h._bg_color = BLUE_BG
    t_st1_b = ax.text(
        0.1875,
        0.720,
        "Independent units form\na cooperative group " + _cite(1),
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.18,
    )
    t_st1_b._bg_color = BLUE_BG

    step2_box = FancyBboxPatch(
        (0.515, 0.700),
        0.470,
        0.180,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor=GREEN_BG,
        edgecolor=GREEN,
        linewidth=0.8,
        zorder=1,
    )
    ax.add_patch(step2_box)
    t_st2_h = ax.text(
        0.750,
        0.865,
        "Step 2: Integrated entity " + _cite(1),
        ha="center",
        va="top",
        fontsize=6.2,
        fontweight="bold",
        color=GREEN_TXT,
    )
    t_st2_h._bg_color = GREEN_BG
    t_st2_b = ax.text(
        0.750,
        0.715,
        "Cooperation, division of labour,\ncommunication, mutual dependence,\nnegligible within-group conflict",
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.14,
    )
    t_st2_b._bg_color = GREEN_BG

    arr_step = FancyArrowPatch(
        (0.378, 0.785),
        (0.497, 0.785),
        arrowstyle="-|>",
        mutation_scale=9.0,
        color=DARK_TXT,
        linewidth=1.1,
        zorder=6,
    )
    ax.add_patch(arr_step)
    ax.text(
        0.4375,
        0.812,
        "Ecology\n& mode",
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.08,
    )

    # Minor role callout strip (ref 1)
    note_strip = FancyBboxPatch(
        (0.015, 0.568),
        0.970,
        0.095,
        boxstyle="round,pad=0.008,rounding_size=0.018",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.7,
        zorder=1,
    )
    ax.add_patch(note_strip)
    t_note = ax.text(
        0.50,
        0.6155,
        "Active repression of competition & kin discrimination\nplayed relatively minor roles at many key points "
        + _cite(1),
        ha="center",
        va="center",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.16,
    )
    t_note._bg_color = GREY_BG

    # Bottom two comparison cards: Clonal (r = 1) vs Nonclonal (r <= 1)
    left_card = FancyBboxPatch(
        (0.015, 0.020),
        0.468,
        0.515,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor="#F5F8FC",
        edgecolor=BLUE,
        linewidth=0.85,
        zorder=1,
    )
    ax.add_patch(left_card)
    t_lh = ax.text(
        0.249,
        0.518,
        "Clonal life cycle (" + r"$\mathit{r} = 1$" + ") " + _cite(2, 26),
        ha="center",
        va="top",
        fontsize=6.2,
        fontweight="bold",
        color=BLUE_TXT,
    )
    t_lh._bg_color = "#F5F8FC"

    # Bottleneck icon inside left card
    funnel = Polygon(
        ((0.065, 0.435), (0.145, 0.435), (0.120, 0.375), (0.090, 0.375)),
        closed=True,
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=0.7,
        zorder=2,
    )
    ax.add_patch(funnel)
    ax.add_patch(Circle((0.105, 0.408), 0.017, facecolor=BLUE, edgecolor="#134E7A", lw=0.7, zorder=4))
    arr_bot = FancyArrowPatch(
        (0.155, 0.405),
        (0.240, 0.405),
        arrowstyle="-|>",
        mutation_scale=8.0,
        color=BLUE,
        linewidth=1.0,
        zorder=5,
    )
    ax.add_patch(arr_bot)
    clonal_offsets = (
        (0.0, 0.0),
        (0.032, 0.012),
        (-0.030, 0.016),
        (0.022, -0.026),
        (-0.026, -0.022),
        (0.002, 0.033),
    )
    clonal_cols = tuple((BLUE_BG, BLUE) for _ in range(6))
    _draw_cell_cluster(ax, 0.335, 0.405, clonal_offsets, clonal_cols, radius=0.015, ring_col=BLUE)

    t_l_sub = ax.text(
        0.249,
        0.320,
        "Single-cell bottleneck",
        ha="center",
        va="top",
        fontsize=6.0,
        fontweight="bold",
        color=BLUE_TXT,
    )
    t_l_sub._bg_color = "#F5F8FC"

    t_l_body = ax.text(
        0.249,
        0.040,
        "Redistributes variation among\ngroups "
        + _cite(2)
        + "; links to obligate\nmulticellularity, more cell types\n& sterile cells "
        + _cite(26)
        + "\nHigh "
        + r"$\mathit{r}$"
        + " stops "
        + r"$\mathit{D.\ discoideum}$"
        + "\ncheaters from spreading "
        + _cite(127),
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.18,
    )
    t_l_body._bg_color = "#F5F8FC"

    # Right card: Nonclonal / chimeric (r <= 1)
    right_card = FancyBboxPatch(
        (0.517, 0.020),
        0.468,
        0.515,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor="#FDF6F6",
        edgecolor=RED,
        linewidth=0.85,
        zorder=1,
    )
    ax.add_patch(right_card)
    t_rh = ax.text(
        0.751,
        0.518,
        "Nonclonal / chimeric (" + r"$\mathit{r} \leq 1$" + ") " + _cite(26),
        ha="center",
        va="top",
        fontsize=6.2,
        fontweight="bold",
        color=RED_TXT,
    )
    t_rh._bg_color = "#FDF6F6"

    agg_sources = (
        (0.575, 0.442, BLUE_BG, BLUE),
        (0.568, 0.405, ORANGE_BG, ORANGE),
        (0.578, 0.368, RED_BG, RED),
    )
    for ax_s, ay_s, fc_s, ec_s in agg_sources:
        ax.add_patch(Circle((ax_s, ay_s), 0.014, facecolor=fc_s, edgecolor=ec_s, lw=0.75, zorder=4))
    arr_agg = FancyArrowPatch(
        (0.605, 0.405),
        (0.715, 0.405),
        arrowstyle="-|>",
        mutation_scale=8.0,
        color=RED,
        linewidth=1.0,
        zorder=5,
    )
    ax.add_patch(arr_agg)
    chim_cols = (
        (RED_BG, RED),
        (BLUE_BG, BLUE),
        (RED_BG, RED),
        (ORANGE_BG, ORANGE),
        (BLUE_BG, BLUE),
        (RED_BG, RED),
    )
    _draw_cell_cluster(ax, 0.825, 0.405, clonal_offsets, chim_cols, radius=0.015, ring_col=RED)

    t_r_sub = ax.text(
        0.751,
        0.320,
        "Mixed genotypes (red = cheaters)",
        ha="center",
        va="top",
        fontsize=6.0,
        fontweight="bold",
        color=RED_TXT,
    )
    t_r_sub._bg_color = "#FDF6F6"

    t_r_body = ax.text(
        0.751,
        0.040,
        "Higher within-group conflict;\nweaker association with obligate\nmulticellularity & sterile soma "
        + _cite(26)
        + "\nLow "
        + r"$\mathit{r}$"
        + " favours destructive\ncheaters in "
        + r"$\mathit{D.\ discoideum}$"
        + "\nchimeras "
        + _cite(127),
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.18,
    )
    t_r_body._bg_color = "#FDF6F6"


def _draw_panel_b(ax):
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    ax.text(
        0.50,
        0.985,
        "Bacterial life-cycle regimes",
        ha="center",
        va="top",
        fontsize=8.0,
        fontweight="bold",
        color=DARK_TXT,
    )
    ax.text(
        0.50,
        0.928,
        "Cheat-purging vs cheat-embracing transitions " + _cite(24),
        ha="center",
        va="top",
        fontsize=6.3,
        color=GREY_TXT,
    )

    cluster_offsets = (
        (0.0, 0.0),
        (0.028, 0.012),
        (-0.026, 0.015),
        (0.020, -0.024),
        (-0.024, -0.020),
    )

    # Top regime card: Cheat-purging life cycle
    card1 = FancyBboxPatch(
        (0.015, 0.500),
        0.970,
        0.382,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor="#FFF9F2",
        edgecolor=ORANGE,
        linewidth=0.85,
        zorder=1,
    )
    ax.add_patch(card1)
    t_c1_h = ax.text(
        0.50,
        0.868,
        "1. Cheat-purging life cycle " + _cite(24),
        ha="center",
        va="top",
        fontsize=6.6,
        fontweight="bold",
        color=ORANGE_TXT,
    )
    t_c1_h._bg_color = "#FFF9F2"

    y_mid1 = 0.748
    coop_cols = tuple((BLUE_BG, BLUE) for _ in range(5))
    _draw_cell_cluster(ax, 0.150, y_mid1, cluster_offsets, coop_cols, radius=0.015, ring_col=BLUE)
    t_1a = ax.text(
        0.150,
        0.672,
        "Cooperative\ngroup",
        ha="center",
        va="top",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.12,
    )
    t_1a._bg_color = "#FFF9F2"

    mix_cols = (
        (RED_BG, RED),
        (BLUE_BG, BLUE),
        (BLUE_BG, BLUE),
        (RED_BG, RED),
        (BLUE_BG, BLUE),
    )
    _draw_cell_cluster(ax, 0.500, y_mid1, cluster_offsets, mix_cols, radius=0.015, ring_col=ORANGE)
    t_1b = ax.text(
        0.500,
        0.672,
        "Cheater cells\nemerge",
        ha="center",
        va="top",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.12,
    )
    t_1b._bg_color = "#FFF9F2"

    ax.add_patch(Circle((0.805, y_mid1 + 0.020), 0.018, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.85, zorder=4))
    ax.add_patch(Circle((0.875, y_mid1 - 0.020), 0.018, facecolor=RED_BG, edgecolor=RED, lw=0.85, zorder=4))
    ax.plot((0.853, 0.897), (y_mid1 - 0.042, y_mid1 + 0.002), color=RED, lw=1.4, zorder=6)
    ax.plot((0.853, 0.897), (y_mid1 + 0.002, y_mid1 - 0.042), color=RED, lw=1.4, zorder=6)
    t_1c = ax.text(
        0.840,
        0.672,
        "Cheats purged;\ncooperators pass",
        ha="center",
        va="top",
        fontsize=6.0,
        color=ORANGE_TXT,
        linespacing=1.12,
    )
    t_1c._bg_color = "#FFF9F2"

    for ax1, ax2 in ((0.250, 0.398), (0.605, 0.755)):
        ax.add_patch(
            FancyArrowPatch(
                (ax1, y_mid1),
                (ax2, y_mid1),
                arrowstyle="-|>",
                mutation_scale=8.5,
                color=ORANGE_TXT,
                linewidth=1.0,
                zorder=6,
            )
        )

    out1 = FancyBboxPatch(
        (0.045, 0.514),
        0.910,
        0.056,
        boxstyle="round,pad=0.006,rounding_size=0.015",
        facecolor=ORANGE_BG,
        edgecolor=ORANGE,
        linewidth=0.7,
        zorder=2,
    )
    ax.add_patch(out1)
    t_out1 = ax.text(
        0.50,
        0.542,
        "Result: group and cell fitness did not decouple " + _cite(24),
        ha="center",
        va="center",
        fontsize=6.1,
        fontweight="bold",
        color=ORANGE_TXT,
    )
    t_out1._bg_color = ORANGE_BG

    # Bottom regime card: Cheat-embracing life cycle
    card2 = FancyBboxPatch(
        (0.015, 0.088),
        0.970,
        0.382,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor="#F6F3FB",
        edgecolor=PURPLE,
        linewidth=0.85,
        zorder=1,
    )
    ax.add_patch(card2)
    t_c2_h = ax.text(
        0.50,
        0.456,
        "2. Cheat-embracing life cycle " + _cite(24),
        ha="center",
        va="top",
        fontsize=6.6,
        fontweight="bold",
        color=PURPLE,
    )
    t_c2_h._bg_color = "#F6F3FB"

    y_mid2 = 0.338
    _draw_cell_cluster(ax, 0.150, y_mid2, cluster_offsets, coop_cols, radius=0.015, ring_col=BLUE)
    t_2a = ax.text(
        0.150,
        0.262,
        "Cooperative\ngroup",
        ha="center",
        va="top",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.12,
    )
    t_2a._bg_color = "#F6F3FB"

    embrace_cols = (
        (PURPLE_BG, PURPLE),
        (BLUE_BG, BLUE),
        (BLUE_BG, BLUE),
        (PURPLE_BG, PURPLE),
        (BLUE_BG, BLUE),
    )
    _draw_cell_cluster(ax, 0.500, y_mid2, cluster_offsets, embrace_cols, radius=0.015, ring_col=PURPLE)
    t_2b = ax.text(
        0.500,
        0.262,
        "Cheats embraced\nwithin cycle",
        ha="center",
        va="top",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.12,
    )
    t_2b._bg_color = "#F6F3FB"

    next_cols = (
        (GREEN_BG, GREEN),
        (BLUE_BG, BLUE),
        (PURPLE_BG, PURPLE),
        (BLUE_BG, BLUE),
        (GREEN_BG, GREEN),
    )
    _draw_cell_cluster(ax, 0.840, y_mid2, cluster_offsets, next_cols, radius=0.015, ring_col=GREEN)
    t_2c = ax.text(
        0.840,
        0.262,
        "Next-generation\ncollective",
        ha="center",
        va="top",
        fontsize=6.0,
        color=GREEN_TXT,
        linespacing=1.12,
    )
    t_2c._bg_color = "#F6F3FB"

    for ax1, ax2 in ((0.250, 0.398), (0.605, 0.740)):
        ax.add_patch(
            FancyArrowPatch(
                (ax1, y_mid2),
                (ax2, y_mid2),
                arrowstyle="-|>",
                mutation_scale=8.5,
                color=PURPLE,
                linewidth=1.0,
                zorder=6,
            )
        )

    out2 = FancyBboxPatch(
        (0.045, 0.104),
        0.910,
        0.056,
        boxstyle="round,pad=0.006,rounding_size=0.015",
        facecolor=PURPLE_BG,
        edgecolor=PURPLE,
        linewidth=0.7,
        zorder=2,
    )
    ax.add_patch(out2)
    t_out2 = ax.text(
        0.50,
        0.132,
        "Result: group and cell fitness decoupled " + _cite(24),
        ha="center",
        va="center",
        fontsize=6.1,
        fontweight="bold",
        color=PURPLE,
    )
    t_out2._bg_color = PURPLE_BG

    ax.text(
        0.50,
        0.032,
        "Bottlenecks curb conflict "
        + _cite(2, 26, 127)
        + ", yet policing is not the sole route "
        + _cite(1, 24),
        ha="center",
        va="center",
        fontsize=6.0,
        color=GREY_TXT,
    )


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

    ax_a = fig.add_axes((0.020, 0.032, 0.472, 0.895))
    ax_b = fig.add_axes((0.512, 0.032, 0.468, 0.895))

    _draw_panel_a(ax_a)
    _draw_panel_b(ax_b)

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "fig52_3_cheater_suppression_transitions")
    check_and_save(fig, out_path)
    plt.close(fig)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate Figure 52.3: major transitions and cheater suppression."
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