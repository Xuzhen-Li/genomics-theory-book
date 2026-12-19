# FILE: fig52_4_cancer_multicellular_breakdown.py
"""Figure 52.4: Breakdown of multicellularity in cancer and cross-lineage somatic evolution.

Schematic drawn for this book from Chapter 52 concepts and cited
literature (refs 12, 75, 76, 82, 85, 98, 99, 101, 102, 105, 106, 127).
"""

import argparse
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch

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


def _draw_panel_a(ax):
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    ax.text(
        0.50,
        0.985,
        "Cancer: breakdown of five foundations",
        ha="center",
        va="top",
        fontsize=8.0,
        fontweight="bold",
        color=DARK_TXT,
    )
    ax.text(
        0.50,
        0.928,
        "Cellular cheating erodes multicellular rules " + _cite(75, 76),
        ha="center",
        va="top",
        fontsize=6.3,
        color=GREY_TXT,
    )

    hub_x = 0.50
    hub_y = 0.520
    hub_rx = 0.102
    hub_ry = 0.095

    # Five foundation node specifications with explicit arrow endpoints
    # (center_x, center_y, width, height, bg, edge, txt_col, label, end_x, end_y)
    node_specs = (
        (0.500, 0.835, 0.390, 0.082, BLUE_BG, BLUE, BLUE_TXT, "1. Proliferation inhibition", 0.500, 0.782),
        (0.840, 0.618, 0.275, 0.082, ORANGE_BG, ORANGE, ORANGE_TXT, "2. Cell death", 0.692, 0.592),
        (0.768, 0.268, 0.355, 0.082, GREEN_BG, GREEN, GREEN_TXT, "3. Division of labour", 0.660, 0.322),
        (0.232, 0.268, 0.355, 0.082, PURPLE_BG, PURPLE, PURPLE, "4. Resource allocation", 0.340, 0.322),
        (0.160, 0.618, 0.285, 0.125, BLUE_BG, BLUE, BLUE_TXT, "5. Extracellular\nenvironment\nmaintenance", 0.312, 0.592),
    )

    # Subtle dotted pentagon linking the five cooperative foundations
    pent_x = tuple(spec_x for spec_x, *_rest in node_specs)
    pent_y = tuple(spec_y for _x, spec_y, *_rest in node_specs)
    first_x = next(iter(pent_x))
    first_y = next(iter(pent_y))
    ax.plot(
        pent_x + (first_x,),
        pent_y + (first_y,),
        color=GREY_BAND,
        linewidth=0.85,
        linestyle=":",
        zorder=1,
    )

    # Central hub: Cancer (somatic cheating)
    hub_circle = Ellipse(
        (hub_x, hub_y),
        width=hub_rx * 2.0,
        height=hub_ry * 2.0,
        facecolor=RED_BG,
        edgecolor=RED,
        linewidth=1.25,
        zorder=5,
    )
    ax.add_patch(hub_circle)
    t_hub = ax.text(
        hub_x,
        hub_y,
        "Cancer\n(somatic\ncheating)\n" + _cite(75),
        ha="center",
        va="center",
        fontsize=6.0,
        fontweight="bold",
        color=RED_TXT,
        linespacing=1.12,
        zorder=7,
    )
    t_hub._bg_color = RED_BG

    for nx, ny, nw, nh, bg_c, ed_c, txt_c, lbl, ex, ey in node_specs:
        # Compute start right outside central ellipse perimeter along ray to (ex, ey)
        dx = ex - hub_x
        dy = ey - hub_y
        theta = math.atan2(dy, dx)
        sx = hub_x + (hub_rx + 0.010) * math.cos(theta)
        sy = hub_y + (hub_ry + 0.010) * math.sin(theta)

        arr = FancyArrowPatch(
            (sx, sy),
            (ex, ey),
            arrowstyle="-|>",
            mutation_scale=7.8,
            color=RED,
            linewidth=0.95,
            linestyle="--",
            zorder=3,
        )
        ax.add_patch(arr)

        mx = 0.5 * (sx + ex)
        my = 0.5 * (sy + ey)
        ax.plot((mx - 0.011, mx + 0.011), (my - 0.011, my + 0.011), color=RED, lw=1.15, zorder=4)
        ax.plot((mx - 0.011, mx + 0.011), (my + 0.011, my - 0.011), color=RED, lw=1.15, zorder=4)

        node_box = FancyBboxPatch(
            (nx - nw * 0.5, ny - nh * 0.5),
            nw,
            nh,
            boxstyle="round,pad=0.008,rounding_size=0.022",
            facecolor=bg_c,
            edgecolor=ed_c,
            linewidth=0.85,
            zorder=5,
        )
        ax.add_patch(node_box)
        t_nd = ax.text(
            nx,
            ny,
            lbl,
            ha="center",
            va="center",
            fontsize=6.1,
            fontweight="bold",
            color=txt_c,
            linespacing=1.12,
            zorder=7,
        )
        t_nd._bg_color = bg_c

    # Bottom evolutionary roots callout (ref 76)
    roots_box = FancyBboxPatch(
        (0.015, 0.020),
        0.970,
        0.148,
        boxstyle="round,pad=0.008,rounding_size=0.020",
        facecolor=GREY_BG,
        edgecolor=GREY_BAND,
        linewidth=0.75,
        zorder=2,
    )
    ax.add_patch(roots_box)
    t_rt_h = ax.text(
        0.50,
        0.152,
        "Deep metazoan origins of cancer-associated toolkit " + _cite(76),
        ha="center",
        va="top",
        fontsize=6.2,
        fontweight="bold",
        color=DARK_TXT,
    )
    t_rt_h._bg_color = GREY_BG
    t_rt_b = ax.text(
        0.50,
        0.036,
        r"$\mathit{Amphimedon\ queenslandica}$"
        + " shares pan-metazoan signalling,\ntranscription-factor & adhesion genes, many implicated in cancer "
        + _cite(76),
        ha="center",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.16,
    )
    t_rt_b._bg_color = GREY_BG


def _draw_fruiting_body_icon(ax, cx, cy):
    ax.plot((cx, cx), (cy - 0.055, cy + 0.018), color=GREY_TXT, linewidth=1.6, zorder=3)
    ax.add_patch(Ellipse((cx, cy - 0.055), 0.048, 0.015, facecolor=GREY_LIGHT, edgecolor=GREY_TXT, lw=0.7, zorder=4))
    ax.add_patch(Circle((cx, cy + 0.032), 0.032, facecolor=ORANGE_BG, edgecolor=ORANGE, lw=0.85, zorder=4))
    spores = (
        (-0.011, 0.038, BLUE_BG, BLUE),
        (0.011, 0.040, RED_BG, RED),
        (0.000, 0.020, RED_BG, RED),
        (-0.013, 0.019, BLUE_BG, BLUE),
        (0.013, 0.022, BLUE_BG, BLUE),
    )
    for dx, dy, fc, ec in spores:
        ax.add_patch(Circle((cx + dx, cy + dy), 0.008, facecolor=fc, edgecolor=ec, lw=0.55, zorder=5))


def _draw_meristem_icon(ax, cx, cy):
    ax.plot((cx, cx), (cy - 0.065, cy + 0.055), color=GREEN_TXT, linewidth=1.7, zorder=3)
    ax.plot((cx, cx - 0.034), (cy - 0.018, cy + 0.018), color=GREEN, linewidth=1.2, zorder=3)
    ax.plot((cx, cx + 0.034), (cy - 0.035, cy + 0.002), color=GREEN, linewidth=1.2, zorder=3)
    ax.add_patch(Circle((cx, cy + 0.058), 0.015, facecolor=GREEN, edgecolor=GREEN_TXT, lw=0.75, zorder=5))
    ax.add_patch(Circle((cx - 0.016, cy + 0.000), 0.010, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.75, zorder=5))
    ax.add_patch(Circle((cx + 0.016, cy - 0.017), 0.010, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.75, zorder=5))


def _draw_chimera_icon(ax, cx, cy):
    # Concentric L1 (outer) and L2 (inner) cell layers with clean external callouts
    ax.add_patch(Circle((cx, cy), 0.044, facecolor=PURPLE_BG, edgecolor=PURPLE, lw=1.0, zorder=3))
    ax.add_patch(Circle((cx, cy), 0.026, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.9, zorder=4))
    ax.add_patch(Circle((cx, cy), 0.010, facecolor="#FFFFFF", edgecolor=GREY_BAND, lw=0.7, zorder=5))
    ax.plot((cx, cx), (cy + 0.044, cy + 0.060), color=PURPLE, lw=0.75, zorder=6)
    ax.plot((cx, cx), (cy - 0.026, cy - 0.060), color=BLUE, lw=0.75, zorder=6)
    t_l1 = ax.text(cx, cy + 0.064, "L1", ha="center", va="bottom", fontsize=6.0, fontweight="bold", color=PURPLE, zorder=6)
    t_l1._bg_color = "#F6F3FB"
    t_l2 = ax.text(cx, cy - 0.064, "L2", ha="center", va="top", fontsize=6.0, fontweight="bold", color=BLUE_TXT, zorder=6)
    t_l2._bg_color = "#F6F3FB"


def _draw_panel_b(ax):
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    ax.text(
        0.50,
        0.985,
        "Cross-lineage somatic conflict & safeguards",
        ha="center",
        va="top",
        fontsize=8.0,
        fontweight="bold",
        color=DARK_TXT,
    )
    ax.text(
        0.50,
        0.928,
        "Social amoebae vs land plants & clonal crops",
        ha="center",
        va="top",
        fontsize=6.3,
        color=GREY_TXT,
    )

    # Band 1: Social amoebae (Dictyostelium)
    b1 = FancyBboxPatch(
        (0.015, 0.648),
        0.970,
        0.235,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor="#FDF6F6",
        edgecolor=RED,
        linewidth=0.85,
        zorder=1,
    )
    ax.add_patch(b1)
    _draw_fruiting_body_icon(ax, 0.082, 0.768)
    t_b1_h = ax.text(
        0.165,
        0.868,
        "Social amoebae: somatic parasites & bottlenecks",
        ha="left",
        va="top",
        fontsize=6.3,
        fontweight="bold",
        color=RED_TXT,
    )
    t_b1_h._bg_color = "#FDF6F6"
    t_b1_t = ax.text(
        0.165,
        0.664,
        r"$\mathit{Dictyostelium\ mucoroides}$"
        + ": natural somatic\ncell parasites "
        + _cite(12)
        + "\n"
        + r"$\mathit{Dictyostelium\ discoideum}$"
        + ": low "
        + r"$\mathit{r}$"
        + " favours cheats;\nhigh "
        + r"$\mathit{r}$"
        + " & single-cell bottleneck halt spread "
        + _cite(127),
        ha="left",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.18,
    )
    t_b1_t._bg_color = "#FDF6F6"

    # Band 2: Land plants & long-lived trees
    b2 = FancyBboxPatch(
        (0.015, 0.320),
        0.970,
        0.295,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor=GREEN_BG,
        edgecolor=GREEN,
        linewidth=0.85,
        zorder=1,
    )
    ax.add_patch(b2)
    _draw_meristem_icon(ax, 0.082, 0.470)
    t_b2_h = ax.text(
        0.165,
        0.600,
        "Land plants: meristem buffering & tree somatic rates",
        ha="left",
        va="top",
        fontsize=6.3,
        fontweight="bold",
        color=GREEN_TXT,
    )
    t_b2_h._bg_color = GREEN_BG
    t_b2_t = ax.text(
        0.165,
        0.335,
        "Quiescent axillary precursors (7-9 divisions from apex)\nslow Muller's ratchet "
        + _cite(82)
        + "; early germline debated "
        + _cite(85)
        + "\n234-yr oak: several fixed somatic variants "
        + _cite(102)
        + "\n"
        + r"$\mathit{Eucalyptus\ melliodora}$"
        + ": 100x size, only 10x rate/gen "
        + _cite(98)
        + "\n330-yr "
        + r"$\mathit{Populus\ trichocarpa}$"
        + ": lower rate/yr than annuals "
        + _cite(99),
        ha="left",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.18,
    )
    t_b2_t._bg_color = GREEN_BG

    # Band 3: Clonal crop — grapevine (Vitis vinifera)
    b3 = FancyBboxPatch(
        (0.015, 0.020),
        0.970,
        0.268,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor="#F6F3FB",
        edgecolor=PURPLE,
        linewidth=0.85,
        zorder=1,
    )
    ax.add_patch(b3)
    _draw_chimera_icon(ax, 0.082, 0.154)
    t_b3_h = ax.text(
        0.165,
        0.273,
        "Clonal crop: grapevine (" + r"$\mathit{Vitis\ vinifera}$" + ")",
        ha="left",
        va="top",
        fontsize=6.3,
        fontweight="bold",
        color=PURPLE,
    )
    t_b3_h._bg_color = "#F6F3FB"
    t_b3_t = ax.text(
        0.165,
        0.032,
        "Somatic mutations usually affect one layer:\nL1/L2 periclinal chimeras ('Pinot' accessions) "
        + _cite(105, 106)
        + "\n'Tempranillo Blanco': chromothripsis-like breaks\n("
        + r"$\geq 11$"
        + " breaks, 313 deleted genes); low gamete\nviability "
        + _cite(101),
        ha="left",
        va="bottom",
        fontsize=6.0,
        color=DARK_TXT,
        linespacing=1.14,
    )
    t_b3_t._bg_color = "#F6F3FB"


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

    ax_a = fig.add_axes((0.020, 0.032, 0.470, 0.895))
    ax_b = fig.add_axes((0.512, 0.032, 0.468, 0.895))

    _draw_panel_a(ax_a)
    _draw_panel_b(ax_b)

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "fig52_4_cancer_multicellular_breakdown")
    check_and_save(fig, out_path)
    plt.close(fig)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate Figure 52.4: cancer breakdown and cross-lineage somatic evolution."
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