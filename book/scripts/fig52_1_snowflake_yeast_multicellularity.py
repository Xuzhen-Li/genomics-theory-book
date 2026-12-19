# FILE: fig52_1_snowflake_yeast_multicellularity.py
"""Figure 52.1: Laboratory evolution of multicellular snowflake yeast.

Schematic and quantitative summary drawn for this book from Chapter 52
concepts and cited experimental studies (refs 23, 45, 47, 49, 73, 74).
"""

import argparse
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch
import numpy as np

MM = 1.0 / 25.4

BLUE = "#1F72AE"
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


def _draw_yeast_cell(ax, cx, cy, width, height, angle_deg, face, edge, lw=0.7, zorder=4):
    cell = Ellipse(
        (cx, cy),
        width=width,
        height=height,
        angle=angle_deg,
        facecolor=face,
        edgecolor=edge,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(cell)


def _draw_snowflake_cluster(
    ax,
    center_x,
    center_y,
    scale=1.0,
    apoptotic_branch=None,
    detach_branch=False,
):
    cell_w = 0.034 * scale
    cell_h = 0.024 * scale
    step_1 = 0.038 * scale
    step_2 = 0.034 * scale

    _draw_yeast_cell(
        ax, center_x, center_y, cell_w, cell_h, 10.0, BLUE_BG, BLUE, lw=0.8, zorder=5
    )

    branch_angles = (20.0, 90.0, 155.0, 225.0, 305.0)
    for b_idx, ang_deg in enumerate(branch_angles):
        rad = math.radians(ang_deg)
        is_apop = (apoptotic_branch is not None) and (b_idx == apoptotic_branch)

        x1 = center_x + step_1 * math.cos(rad)
        y1 = center_y + step_1 * math.sin(rad)

        ax.plot(
            (center_x, x1),
            (center_y, y1),
            color=RED if is_apop else BLUE,
            linewidth=0.75,
            linestyle="--" if is_apop else "-",
            zorder=3,
        )

        if is_apop:
            _draw_yeast_cell(
                ax, x1, y1, cell_w, cell_h, ang_deg, RED_BG, RED, lw=0.95, zorder=6
            )
            ring = Circle(
                (x1, y1),
                radius=0.025 * scale,
                facecolor="none",
                edgecolor=RED,
                linewidth=0.75,
                linestyle=":",
                zorder=7,
            )
            ax.add_patch(ring)
        else:
            _draw_yeast_cell(
                ax, x1, y1, cell_w, cell_h, ang_deg, BLUE_BG, BLUE, lw=0.75, zorder=5
            )

        shift = (0.042 * scale) if (is_apop and detach_branch) else 0.0
        for sub_offset in (-28.0, 24.0):
            sub_ang = ang_deg + sub_offset
            sub_rad = math.radians(sub_ang)
            base_x = x1 + shift * math.cos(rad)
            base_y = y1 + shift * math.sin(rad)
            x2 = base_x + step_2 * math.cos(sub_rad)
            y2 = base_y + step_2 * math.sin(sub_rad)
            if not (is_apop and detach_branch):
                ax.plot(
                    (x1, x2),
                    (y1, y2),
                    color=BLUE,
                    linewidth=0.7,
                    zorder=3,
                )
            face_sub = GREEN_BG if (is_apop and detach_branch) else "#EBF1F8"
            edge_sub = GREEN if (is_apop and detach_branch) else BLUE
            _draw_yeast_cell(
                ax,
                x2,
                y2,
                cell_w * 0.92,
                cell_h * 0.92,
                sub_ang,
                face_sub,
                edge_sub,
                lw=0.7,
                zorder=5,
            )


def _draw_panel_a(ax):
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    ax.text(
        0.50,
        0.978,
        "Clonal snowflake yeast life cycle",
        ha="center",
        va="top",
        fontsize=8.0,
        fontweight="bold",
        color=DARK_TXT,
    )
    ax.text(
        0.50,
        0.918,
        r"$\it{Saccharomyces\ cerevisiae}$ (ACE2 disruption) " + _cite(23, 47),
        ha="center",
        va="top",
        fontsize=6.5,
        color=GREY_TXT,
    )

    stage_specs = (
        (0.02, 0.525, 0.375, 0.325, GREY_BG, GREY_BAND, "1. Unicellular ancestor"),
        (0.545, 0.525, 0.435, 0.325, "#F5F8FC", BLUE, "2. Clonal cluster"),
        (0.545, 0.035, 0.435, 0.340, "#FDF6F6", RED, "3. Apoptosis division of labour"),
        (0.02, 0.035, 0.375, 0.340, GREEN_BG, GREEN, "4. Multicellular propagule"),
    )
    for sx, sy, sw, sh, bg_col, edge_col, heading in stage_specs:
        box = FancyBboxPatch(
            (sx, sy),
            sw,
            sh,
            boxstyle="round,pad=0.012,rounding_size=0.025",
            facecolor=bg_col,
            edgecolor=edge_col,
            linewidth=0.8,
            zorder=1,
        )
        ax.add_patch(box)
        t_head = ax.text(
            sx + sw * 0.5,
            sy + sh - 0.020,
            heading,
            ha="center",
            va="top",
            fontsize=6.1,
            fontweight="bold",
            color=DARK_TXT,
            zorder=8,
        )
        t_head._bg_color = bg_col

    # Stage 1: two separating yeast cells
    _draw_yeast_cell(ax, 0.145, 0.70, 0.056, 0.040, 16.0, BLUE_BG, BLUE, lw=0.85, zorder=5)
    _draw_yeast_cell(ax, 0.270, 0.70, 0.046, 0.034, -14.0, "#EBF1F8", BLUE, lw=0.85, zorder=5)
    sep_arrow = FancyArrowPatch(
        (0.184, 0.70),
        (0.236, 0.70),
        arrowstyle="<->",
        mutation_scale=7.0,
        color=GREY_TXT,
        linewidth=0.8,
        zorder=6,
    )
    ax.add_patch(sep_arrow)
    t_s1 = ax.text(
        0.2075,
        0.552,
        "Mother-daughter\nseparation",
        ha="center",
        va="bottom",
        fontsize=6.1,
        color=DARK_TXT,
        linespacing=1.18,
    )
    t_s1._bg_color = GREY_BG

    # Stage 2: clonal snowflake cluster (ACE2 disruption)
    _draw_snowflake_cluster(ax, 0.762, 0.705, scale=0.85, apoptotic_branch=None)
    t_s2 = ax.text(
        0.762,
        0.548,
        "Non-separation; high heritability,\nno genetic conflict " + _cite(47),
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.15,
    )
    t_s2._bg_color = "#F5F8FC"

    # Stage 3: apoptosis-based division of labour
    _draw_snowflake_cluster(
        ax,
        0.748,
        0.222,
        scale=0.84,
        apoptotic_branch=0,
        detach_branch=True,
    )
    t_s3 = ax.text(
        0.762,
        0.055,
        "Internal apoptosis (red) releases\npropagules " + _cite(23),
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=RED_TXT,
        linespacing=1.15,
    )
    t_s3._bg_color = "#FDF6F6"

    # Stage 4: multicellular propagule + juvenile phase
    px, py = 0.202, 0.222
    ax.plot((px - 0.030, px + 0.022), (py + 0.012, py - 0.008), color=GREEN, linewidth=0.85, zorder=3)
    ax.plot((px + 0.022, px + 0.056), (py - 0.008, py + 0.024), color=GREEN, linewidth=0.85, zorder=3)
    ax.plot((px + 0.022, px + 0.054), (py - 0.008, py - 0.030), color=GREEN, linewidth=0.85, zorder=3)
    _draw_yeast_cell(ax, px - 0.030, py + 0.012, 0.044, 0.028, -18.0, "#D4EFE6", GREEN, lw=0.85, zorder=5)
    _draw_yeast_cell(ax, px + 0.022, py - 0.008, 0.044, 0.028, 8.0, "#D4EFE6", GREEN, lw=0.85, zorder=5)
    _draw_yeast_cell(ax, px + 0.056, py + 0.024, 0.038, 0.024, 34.0, "#D4EFE6", GREEN, lw=0.85, zorder=5)
    _draw_yeast_cell(ax, px + 0.054, py - 0.030, 0.038, 0.024, -26.0, "#D4EFE6", GREEN, lw=0.85, zorder=5)
    t_s4 = ax.text(
        0.2075,
        0.055,
        "Juvenile phase &\ndeterminate growth " + _cite(23),
        ha="center",
        va="bottom",
        fontsize=6.1,
        color=GREEN_TXT,
        linespacing=1.15,
    )
    t_s4._bg_color = GREEN_BG

    # Cycle transition arrows (cleanly centered inside generous gutters)
    arrow_12 = FancyArrowPatch(
        (0.415, 0.69),
        (0.525, 0.69),
        arrowstyle="-|>",
        mutation_scale=9.0,
        color=BLUE,
        linewidth=1.1,
        zorder=8,
    )
    ax.add_patch(arrow_12)
    ax.text(
        0.470,
        0.720,
        r"$\Delta\it{ace2}$",
        ha="center",
        va="bottom",
        fontsize=6.3,
        fontweight="bold",
        color=BLUE,
    )

    arrow_23 = FancyArrowPatch(
        (0.762, 0.508),
        (0.762, 0.392),
        arrowstyle="-|>",
        mutation_scale=9.0,
        color=RED,
        linewidth=1.1,
        zorder=8,
    )
    ax.add_patch(arrow_23)
    ax.text(
        0.785,
        0.450,
        "Packing\nstress " + _cite(49),
        ha="left",
        va="center",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.12,
    )

    arrow_34 = FancyArrowPatch(
        (0.525, 0.205),
        (0.415, 0.205),
        arrowstyle="-|>",
        mutation_scale=9.0,
        color=GREEN,
        linewidth=1.1,
        zorder=8,
    )
    ax.add_patch(arrow_34)
    ax.text(
        0.470,
        0.232,
        "Release",
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=GREEN_TXT,
    )

    arrow_42 = FancyArrowPatch(
        (0.360, 0.392),
        (0.545, 0.508),
        arrowstyle="-|>",
        mutation_scale=8.5,
        color=GREEN,
        linewidth=0.95,
        linestyle="--",
        connectionstyle="arc3,rad=0.16",
        zorder=8,
    )
    ax.add_patch(arrow_42)
    ax.text(
        0.395,
        0.468,
        "Regrowth",
        ha="center",
        va="center",
        fontsize=6.0,
        color=GREEN_TXT,
    )


def _draw_panel_b(ax_bar, ax_cards):
    labels = (
        "Radius\n(~291 gen) " + _cite(49),
        "Volume\n(low O$_2$, 600 cyc) " + _cite(45),
        "Toughness\n(anaerobic, 600 cyc) " + _cite(45),
        "Volume\n(anaerobic, 600 cyc) " + _cite(45),
    )
    values = (1.7, 6.0, 1.0e4, 2.0e4)
    bar_colors = (BLUE, ORANGE, GREEN, PURPLE)
    txt_colors = (BLUE, ORANGE_TXT, GREEN_TXT, PURPLE)
    val_labels = (
        "1.7-fold",
        "~6-fold",
        r"$\approx 10^4$-fold",
        r"$\approx 2\times 10^4$-fold",
    )

    y_pos = np.arange(len(values))
    ax_bar.axvline(1.0, color=GREY_BAND, linewidth=0.75, linestyle="--", zorder=1)
    ax_bar.barh(
        y_pos,
        values,
        height=0.58,
        color=bar_colors,
        edgecolor="#2C2C2C",
        linewidth=0.45,
        zorder=3,
    )

    ax_bar.set_xscale("log")
    ax_bar.set_xlim(1.0, 2.0e7)
    ax_bar.set_ylim(-0.62, 3.62)
    ax_bar.set_yticks(y_pos)
    ax_bar.set_yticklabels(labels, fontsize=6.1, color=DARK_TXT)
    ax_bar.set_xticks((1.0, 10.0, 100.0, 1000.0, 1.0e4, 1.0e5, 1.0e6))
    ax_bar.set_xticklabels(
        ("1", "10", r"$10^2$", r"$10^3$", r"$10^4$", r"$10^5$", r"$10^6$"),
        fontsize=6.5,
        color=DARK_TXT,
    )
    ax_bar.tick_params(axis="x", which="minor", bottom=False)
    ax_bar.tick_params(axis="y", length=2.5, pad=3.0)
    ax_bar.set_xlabel(
        "Reported fold increase over ancestor (log scale)",
        fontsize=6.9,
        color=DARK_TXT,
        labelpad=2.5,
    )
    ax_bar.set_title(
        "Experimental size & toughness gains " + _cite(45, 49),
        fontsize=7.8,
        fontweight="bold",
        color=DARK_TXT,
        pad=5.0,
        x=0.36,
    )
    ax_bar.spines["top"].set_visible(False)
    ax_bar.spines["right"].set_visible(False)

    for idx_val in range(len(values)):
        v_num = values[idx_val]
        ax_bar.text(
            v_num * 1.35,
            y_pos[idx_val],
            val_labels[idx_val],
            ha="left",
            va="center",
            fontsize=6.5,
            fontweight="normal",
            color=txt_colors[idx_val],
            zorder=5,
        )

    ax_cards.set_xlim(0.0, 1.0)
    ax_cards.set_ylim(0.0, 1.0)
    ax_cards.axis("off")

    left_card = FancyBboxPatch(
        (0.01, 0.05),
        0.46,
        0.90,
        boxstyle="round,pad=0.015,rounding_size=0.04",
        facecolor=ORANGE_BG,
        edgecolor=ORANGE,
        linewidth=0.85,
        zorder=1,
    )
    ax_cards.add_patch(left_card)
    t_lc_head = ax_cards.text(
        0.24,
        0.87,
        "Oxygen regime constraint " + _cite(73),
        ha="center",
        va="top",
        fontsize=6.3,
        fontweight="bold",
        color=ORANGE_TXT,
    )
    t_lc_head._bg_color = ORANGE_BG
    t_lc_body = ax_cards.text(
        0.24,
        0.42,
        "Intermediate O$_2$: suppresses size\n(O$_2$-mediated divergent selection)\nAnaerobic / high O$_2$: larger clusters",
        ha="center",
        va="center",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.22,
    )
    t_lc_body._bg_color = ORANGE_BG

    right_card = FancyBboxPatch(
        (0.51, 0.05),
        0.48,
        0.90,
        boxstyle="round,pad=0.015,rounding_size=0.04",
        facecolor=RED_BG,
        edgecolor=RED,
        linewidth=0.85,
        zorder=1,
    )
    ax_cards.add_patch(right_card)
    t_rc_head = ax_cards.text(
        0.75,
        0.87,
        "Aggregative floc trade-off " + _cite(74),
        ha="center",
        va="top",
        fontsize=6.3,
        fontweight="bold",
        color=RED_TXT,
    )
    t_rc_head._bg_color = RED_BG
    t_rc_body = ax_cards.text(
        0.75,
        0.42,
        "Alone: +35% growth, 2.5-fold settling\nChimeras: clonal $\\Delta\\it{ace2}$ displaces\nflocs via social exploitation",
        ha="center",
        va="center",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.22,
    )
    t_rc_body._bg_color = RED_BG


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

    ax_a = fig.add_axes((0.022, 0.04, 0.462, 0.88))
    ax_b_bar = fig.add_axes((0.660, 0.43, 0.318, 0.44))
    ax_b_cards = fig.add_axes((0.512, 0.035, 0.468, 0.27))

    _draw_panel_a(ax_a)
    _draw_panel_b(ax_b_bar, ax_b_cards)

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "fig52_1_snowflake_yeast_multicellularity")
    check_and_save(fig, out_path)
    plt.close(fig)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate Figure 52.1: snowflake yeast multicellularity."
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