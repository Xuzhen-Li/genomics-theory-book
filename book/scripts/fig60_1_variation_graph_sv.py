# FILE: fig60_1_variation_graph_sv.py
"""Figure 60.1: Variation graph at a structural variant locus.

Schematic drawn for this book from chapter concepts and cited literature
(variation graph and reference pangenome graph representations). Not raw
empirical data.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
from matplotlib.text import Text


MM = 1.0 / 25.4
SEED = 20261126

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
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_PANEL = "#F7F8FA"
INK = "#1A1A1A"


def _rel_luminance(rgb):
    r_ch, g_ch, b_ch = rgb
    def _linearize(val):
        if val <= 0.03928:
            return val / 12.92
        return ((val + 0.055) / 1.055) ** 2.4
    return 0.2126 * _linearize(r_ch) + 0.7152 * _linearize(g_ch) + 0.0722 * _linearize(b_ch)


def _wcag_contrast(fg_color, bg_color):
    lum1 = _rel_luminance(mcolors.to_rgb(fg_color))
    lum2 = _rel_luminance(mcolors.to_rgb(bg_color))
    hi = max(lum1, lum2)
    lo = min(lum1, lum2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    """Validate typography, contrast, bounds, and overlap; save PNG + SVG."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.get_window_extent(renderer)
    margin_px = 2.0

    errors = []
    placed_boxes = []

    for txt in fig.findobj(match=Text):
        if not txt.get_visible():
            continue
        content = txt.get_text()
        if not content or not content.strip():
            continue

        fsize = txt.get_fontsize()
        if fsize < 6.0 - 1e-6:
            errors.append(f"Font too small ({fsize:.2f} pt < 6.0 pt): {content!r}")

        fg_col = txt.get_color()
        bg_col = getattr(txt, "_check_bg", None)
        if bg_col is None:
            bbox_patch = txt.get_bbox_patch()
            if bbox_patch is not None and bbox_patch.get_visible():
                fc = bbox_patch.get_facecolor()
                r_c, g_c, b_c, a_c = mcolors.to_rgba(fc)
                if a_c > 0.5:
                    bg_col = (r_c, g_c, b_c)
        if bg_col is None:
            bg_col = "#FFFFFF"

        ratio = _wcag_contrast(fg_col, bg_col)
        if ratio < 4.5:
            errors.append(
                f"WCAG contrast {ratio:.2f} < 4.5 for {content!r} (fg={fg_col}, bg={bg_col})"
            )

        tb = txt.get_window_extent(renderer)
        if tb.width <= 0.0 or tb.height <= 0.0:
            continue

        if (
            tb.x0 < fig_bbox.x0 + margin_px
            or tb.y0 < fig_bbox.y0 + margin_px
            or tb.x1 > fig_bbox.x1 - margin_px
            or tb.y1 > fig_bbox.y1 - margin_px
        ):
            errors.append(f"Text outside figure bounds: {content!r}")

        ax = txt.axes
        if ax is not None and ax.axison and txt in ax.texts:
            ab = ax.get_window_extent(renderer)
            crosses_x = (tb.x0 < ab.x0 < tb.x1) or (tb.x0 < ab.x1 < tb.x1)
            crosses_y = (tb.y0 < ab.y0 < tb.y1) or (tb.y0 < ab.y1 < tb.y1)
            if crosses_x or crosses_y:
                errors.append(f"Annotation crosses data axes frame: {content!r}")

        for prev_txt, pb in placed_boxes:
            ox = min(tb.x1, pb.x1) - max(tb.x0, pb.x0)
            oy = min(tb.y1, pb.y1) - max(tb.y0, pb.y0)
            if ox > 1.5 and oy > 1.5:
                errors.append(f"Text overlap ({ox:.1f}x{oy:.1f} px): {content!r} vs {prev_txt!r}")
        placed_boxes.append((content, tb))

    if errors:
        raise ValueError("Layout/style gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def _add_text(ax, x, y, text, bg="#FFFFFF", **kwargs):
    t = ax.text(x, y, text, **kwargs)
    t._check_bg = bg
    return t


def _draw_node(ax, x0, x1, yc, height, label, fill_color, edge_color, text_color, fontsize=6.5):
    box = FancyBboxPatch(
        (x0, yc - height / 2.0),
        x1 - x0,
        height,
        boxstyle="round,pad=0.0,rounding_size=1.4",
        facecolor=fill_color,
        edgecolor=edge_color,
        linewidth=0.85,
        zorder=4,
    )
    ax.add_patch(box)
    _add_text(
        ax,
        0.5 * (x0 + x1),
        yc,
        label,
        bg=fill_color,
        color=text_color,
        fontsize=fontsize,
        fontweight="bold",
        ha="center",
        va="center",
        zorder=5,
    )


def _draw_arrow(ax, p0, p1, color, lw=1.2, rad=0.0, ls="-", scale=1.35, zorder=3):
    arr = FancyArrowPatch(
        p0,
        p1,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=3.2,head_width=1.7",
        color=color,
        linewidth=lw,
        linestyle=ls,
        mutation_scale=scale,
        shrinkA=0.5,
        shrinkB=0.5,
        zorder=zorder,
    )
    ax.add_patch(arr)


def build_figure():
    _ = np.random.default_rng(SEED)

    plt.rcParams.update(
        {
            "font.family": ("Liberation Sans", "DejaVu Sans"),
            "font.size": 7.0,
            "axes.linewidth": 0.5,
            "axes.grid": False,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
        }
    )

    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="#FFFFFF")

    t_a = fig.text(0.012, 0.935, "a", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    t_a._check_bg = "#FFFFFF"
    t_b = fig.text(0.508, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    t_b._check_bg = "#FFFFFF"

    # -------------------------------------------------------------------------
    # Panel (a): Bidirected variation graph at an SV locus
    # -------------------------------------------------------------------------
    ax_a = fig.add_axes((0.015, 0.025, 0.475, 0.90))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    _add_text(
        ax_a, 50.0, 96.5, "Bidirected variation graph at an SV locus",
        color=INK, fontsize=8.0, fontweight="bold", ha="center", va="center",
    )
    _add_text(
        ax_a, 50.0, 90.8, "Linear reference backbone with alternative SV paths",
        color=GREY_TXT, fontsize=6.3, ha="center", va="center",
    )

    # Backbone coordinates
    ym = 56.5
    nh = 8.4
    nodes = (
        ("S1", 2.0, 10.5),
        ("S2", 25.5, 33.5),
        ("S3", 40.0, 50.0),
        ("S4", 56.5, 64.5),
        ("S5 (+/−)", 70.5, 84.5),
        ("S6", 90.5, 98.0),
    )
    for name, x0, x1 in nodes:
        fs = 6.1 if "S5" in name else 6.6
        _draw_node(ax_a, x0, x1, ym, nh, name, BLUE, "#145380", "#FFFFFF", fontsize=fs)

    # Forward reference arrows between consecutive backbone nodes
    ref_edges = (
        (10.5, 25.5),
        (33.5, 40.0),
        (50.0, 56.5),
        (64.5, 70.5),
        (84.5, 90.5),
    )
    for x_start, x_end in ref_edges:
        _draw_arrow(ax_a, (x_start, ym), (x_end, ym), BLUE, lw=1.35, rad=0.0, scale=1.3, zorder=3)

    # Subtle linear reference label above S3
    _add_text(
        ax_a, 45.0, 65.5, "Linear ref spine",
        color=BLUE, fontsize=6.1, ha="center", va="center",
    )

    # 1. Insertion branch (S1 -> INS -> S2)
    ins_y = 74.5
    _draw_node(ax_a, 13.0, 23.0, ins_y, 7.6, "INS", GREEN_BG, GREEN, GREEN_TXT, fontsize=6.4)
    _draw_arrow(ax_a, (9.8, ym + 4.1), (13.0, ins_y), GREEN, lw=1.3, rad=-0.22, scale=1.3, zorder=3)
    _draw_arrow(ax_a, (23.0, ins_y), (26.2, ym + 4.1), GREEN, lw=1.3, rad=-0.22, scale=1.3, zorder=3)
    _add_text(
        ax_a, 18.0, 83.2, "Insertion (≥50 bp)",
        color=GREEN_TXT, fontsize=6.5, fontweight="bold", ha="center", va="center",
    )

    # 2. Deletion bypass (S2 -> S4 skipping S3)
    _draw_arrow(ax_a, (33.0, ym - 4.1), (57.0, ym - 4.1), ORANGE, lw=1.35, rad=0.38, scale=1.3, zorder=3)
    _add_text(
        ax_a, 43.0, 40.2, "Deletion bypass (skips S3)",
        color=ORANGE_TXT, fontsize=6.3, fontweight="bold", ha="center", va="center",
    )

    # 3. Bidirected inversion (S4 right -> S5 right; reverse S5; S5 left -> S6 left)
    _draw_arrow(ax_a, (64.0, ym + 4.2), (83.8, ym + 4.2), PURPLE, lw=1.35, rad=-0.56, scale=1.3, zorder=3)
    _draw_arrow(ax_a, (71.2, ym - 4.2), (91.0, ym - 4.2), PURPLE, lw=1.35, rad=0.56, scale=1.3, zorder=3)
    _add_text(
        ax_a, 75.5, 81.2, "Inversion (bidirected)",
        color=PURPLE, fontsize=6.5, fontweight="bold", ha="center", va="center",
    )
    _add_text(
        ax_a, 74.5, 74.0, "enters 3′ end",
        color=PURPLE, fontsize=6.0, ha="center", va="center",
    )
    _add_text(
        ax_a, 82.0, 40.2, "exits S5(−) to S6",
        color=PURPLE, fontsize=6.1, ha="center", va="center",
    )

    # Bottom Path Key box in Panel (a)
    key_box = FancyBboxPatch(
        (2.0, 2.5), 96.0, 27.5,
        boxstyle="round,pad=0.0,rounding_size=1.8",
        facecolor=GREY_PANEL, edgecolor="#D0D7DE", linewidth=0.65, zorder=1,
    )
    ax_a.add_patch(key_box)

    path_rows = (
        (25.2, BLUE, BLUE, "Reference:", "S1 → S2 → S3 → S4 → S5(+) → S6"),
        (19.0, GREEN, GREEN_TXT, "Insertion:", "S1 → INS → S2 → S3 → S4 → S5(+) → S6"),
        (12.8, ORANGE, ORANGE_TXT, "Deletion:", "S1 → S2 → S4 → S5(+) → S6"),
        (6.6, PURPLE, PURPLE, "Inversion:", "S1 → S2 → S3 → S4 → S5(−) → S6"),
    )
    for y_row, line_col, txt_col, role_lbl, path_str in path_rows:
        ax_a.plot((5.0, 10.5), (y_row, y_row), color=line_col, lw=1.8, solid_capstyle="round", zorder=3)
        _add_text(
            ax_a, 12.2, y_row, role_lbl, bg=GREY_PANEL,
            color=txt_col, fontsize=6.3, fontweight="bold", ha="left", va="center", zorder=4,
        )
        _add_text(
            ax_a, 30.8, y_row, path_str, bg=GREY_PANEL,
            color=INK, fontsize=6.1, ha="left", va="center", zorder=4,
        )

    # -------------------------------------------------------------------------
    # Panel (b): Short-read alignment — single linear reference vs. graph
    # -------------------------------------------------------------------------
    ax_b = fig.add_axes((0.512, 0.025, 0.475, 0.90))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    _add_text(
        ax_b, 50.0, 96.5, "Short-read alignment: linear vs. graph",
        color=INK, fontsize=8.0, fontweight="bold", ha="center", va="center",
    )
    _add_text(
        ax_b, 50.0, 90.8, "Reference bias contrasted with polymorphic paths",
        color=GREY_TXT, fontsize=6.3, ha="center", va="center",
    )

    # --- Top sub-panel: Single linear reference ---
    top_bg = "#FCF7F7"
    top_box = FancyBboxPatch(
        (2.0, 49.5), 96.0, 37.0,
        boxstyle="round,pad=0.0,rounding_size=1.8",
        facecolor=top_bg, edgecolor="#DFB3B3", linewidth=0.7, zorder=1,
    )
    ax_b.add_patch(top_box)

    _add_text(
        ax_b, 5.0, 83.2, "Single linear reference", bg=top_bg,
        color=INK, fontsize=6.9, fontweight="bold", ha="left", va="center", zorder=4,
    )
    _add_text(
        ax_b, 95.0, 83.2, "Reference bias", bg=top_bg,
        color=RED_TXT, fontsize=6.5, fontweight="bold", ha="right", va="center", zorder=4,
    )

    # Linear reference bar (contiguous segments S1..S6)
    bar_y = 73.2
    bar_h = 5.2
    lin_segs = (
        ("S1", 5.0, 18.0),
        ("S2", 18.0, 31.0),
        ("S3", 31.0, 49.0),
        ("S4", 49.0, 62.0),
        ("S5(+)", 62.0, 82.0),
        ("S6", 82.0, 95.0),
    )
    for seg_lbl, sx0, sx1 in lin_segs:
        rect = Rectangle(
            (sx0, bar_y), sx1 - sx0, bar_h,
            facecolor=BLUE, edgecolor="#FFFFFF", linewidth=0.7, zorder=3,
        )
        ax_b.add_patch(rect)
        _add_text(
            ax_b, 0.5 * (sx0 + sx1), bar_y + 0.5 * bar_h, seg_lbl, bg=BLUE,
            color="#FFFFFF", fontsize=6.0, fontweight="bold", ha="center", va="center", zorder=4,
        )

    # Aligned reference reads (blue bars)
    for rx0, rx1, ry in ((7.0, 21.0, 68.5), (51.0, 66.0, 68.5)):
        ax_b.add_patch(Rectangle((rx0, ry), rx1 - rx0, 2.0, facecolor=BLUE, edgecolor="none", zorder=3))
    _add_text(
        ax_b, 95.0, 69.5, "Ref reads map", bg=top_bg,
        color=BLUE, fontsize=6.0, ha="right", va="center", zorder=4,
    )

    # Soft-clipped insertion read (blue flank + angled dashed red clip)
    ax_b.add_patch(Rectangle((9.0, 62.8), 9.0, 2.0, facecolor=BLUE, edgecolor="none", zorder=3))
    ax_b.plot((18.0, 24.0), (63.8, 60.4), color=RED, lw=1.6, ls="--", zorder=4)
    _add_text(
        ax_b, 15.0, 57.2, "INS clipped", bg=top_bg,
        color=RED_TXT, fontsize=6.0, ha="center", va="center", zorder=4,
    )

    # Split/failing deletion read across S3
    ax_b.add_patch(Rectangle((25.0, 62.8), 6.0, 2.0, facecolor=ORANGE, edgecolor="none", zorder=3))
    ax_b.plot((31.0, 49.0), (63.8, 63.8), color=RED, lw=1.0, ls=":", zorder=3)
    ax_b.add_patch(Rectangle((49.0, 62.8), 5.5, 2.0, facecolor=RED_BG, edgecolor=RED, lw=0.7, ls="--", zorder=3))
    _add_text(
        ax_b, 43.0, 57.2, "DEL split / low MAPQ", bg=top_bg,
        color=RED_TXT, fontsize=6.0, ha="center", va="center", zorder=4,
    )

    # Discordant/unmapped inversion read at S4|S5
    ax_b.add_patch(Rectangle((57.5, 62.8), 4.5, 2.0, facecolor=PURPLE, edgecolor="none", zorder=3))
    ax_b.add_patch(Rectangle((62.0, 62.8), 9.5, 2.0, facecolor=RED_BG, edgecolor=RED, lw=0.7, ls="--", zorder=3))
    ax_b.plot((64.8, 68.8), (62.5, 65.1), color=RED, lw=1.1, zorder=4)
    ax_b.plot((64.8, 68.8), (65.1, 62.5), color=RED, lw=1.1, zorder=4)
    _add_text(
        ax_b, 79.0, 57.2, "INV discordant", bg=top_bg,
        color=RED_TXT, fontsize=6.0, ha="center", va="center", zorder=4,
    )

    _add_text(
        ax_b, 50.0, 52.1, "Non-reference reads clip, misalign or stay unmapped",
        bg=top_bg, color=RED_TXT, fontsize=6.0, ha="center", va="center", zorder=4,
    )

    # Connector between top and bottom sub-panels
    _draw_arrow(ax_b, (31.0, 49.0), (31.0, 44.3), GREY_TXT, lw=1.0, rad=0.0, scale=0.95, zorder=3)
    _add_text(
        ax_b, 34.0, 46.7, "Same short reads mapped to graph",
        color=GREY_TXT, fontsize=6.1, ha="left", va="center", zorder=4,
    )

    # --- Bottom sub-panel: Polymorphic variation graph ---
    bot_bg = "#F4FAF7"
    bot_box = FancyBboxPatch(
        (2.0, 2.5), 96.0, 41.3,
        boxstyle="round,pad=0.0,rounding_size=1.8",
        facecolor=bot_bg, edgecolor="#9ECBB9", linewidth=0.7, zorder=1,
    )
    ax_b.add_patch(bot_box)

    _add_text(
        ax_b, 5.0, 40.3, "Polymorphic variation graph", bg=bot_bg,
        color=INK, fontsize=6.9, fontweight="bold", ha="left", va="center", zorder=4,
    )
    _add_text(
        ax_b, 95.0, 40.3, "Reduced bias", bg=bot_bg,
        color=GREEN_TXT, fontsize=6.5, fontweight="bold", ha="right", va="center", zorder=4,
    )

    # Compact graph backbone inside bottom panel
    gy = 21.8
    gh = 4.6
    g_nodes = (
        ("S1", 4.5, 12.0),
        ("S2", 26.5, 34.0),
        ("S3", 40.5, 49.5),
        ("S4", 56.0, 63.5),
        ("S5", 70.5, 81.5),
        ("S6", 88.5, 95.5),
    )
    for name, gx0, gx1 in g_nodes:
        _draw_node(ax_b, gx0, gx1, gy, gh, name, BLUE, "#145380", "#FFFFFF", fontsize=6.0)

    g_edges = (
        (12.0, 26.5),
        (34.0, 40.5),
        (49.5, 56.0),
        (63.5, 70.5),
        (81.5, 88.5),
    )
    for gx_s, gx_e in g_edges:
        _draw_arrow(ax_b, (gx_s, gy), (gx_e, gy), BLUE, lw=0.95, rad=0.0, scale=0.95, zorder=3)

    # Mini INS node + mapped green read smoothly arching above INS
    g_ins_y = 29.8
    _draw_node(ax_b, 14.5, 24.0, g_ins_y, 4.2, "INS", GREEN_BG, GREEN, GREEN_TXT, fontsize=6.0)
    _draw_arrow(ax_b, (11.5, gy + 2.2), (14.5, g_ins_y), GREEN, lw=0.95, rad=-0.20, scale=0.95, zorder=3)
    _draw_arrow(ax_b, (24.0, g_ins_y), (27.0, gy + 2.2), GREEN, lw=0.95, rad=-0.20, scale=0.95, zorder=3)
    t_ins = np.linspace(0.0, 1.0, 30)
    ins_rx = 11.2 + (27.3 - 11.2) * t_ins
    ins_ry = 28.0 + 6.2 * np.sin(np.pi * t_ins)
    ax_b.plot(ins_rx, ins_ry, color=GREEN, lw=2.1, solid_capstyle="round", zorder=5)
    _add_text(
        ax_b, 39.5, 34.4, "INS read maps", bg=bot_bg,
        color=GREEN_TXT, fontsize=6.0, fontweight="bold", ha="center", va="center", zorder=5,
    )

    # Mini DEL bypass + mapped orange read cleanly below bypass
    _draw_arrow(ax_b, (33.5, gy - 2.2), (56.5, gy - 2.2), ORANGE, lw=1.0, rad=0.32, scale=0.95, zorder=3)
    t_arc = np.linspace(0.16, 0.84, 30)
    del_rx = 33.5 + (56.5 - 33.5) * t_arc
    del_ry = (gy - 2.2) - 6.8 * np.sin(np.pi * t_arc)
    ax_b.plot(del_rx, del_ry, color=ORANGE, lw=2.1, solid_capstyle="round", zorder=5)
    _add_text(
        ax_b, 45.0, 9.6, "DEL read maps", bg=bot_bg,
        color=ORANGE_TXT, fontsize=6.0, fontweight="bold", ha="center", va="center", zorder=5,
    )

    # Mini INV bidirected path + mapped purple read well below "INV read maps" label
    _draw_arrow(ax_b, (63.0, gy + 2.2), (81.5, gy + 2.2), PURPLE, lw=1.0, rad=-0.42, scale=0.95, zorder=3)
    _draw_arrow(ax_b, (70.5, gy - 2.2), (89.0, gy - 2.2), PURPLE, lw=1.0, rad=0.42, scale=0.95, zorder=3)
    t_inv = np.linspace(0.10, 0.90, 30)
    inv_rx = 63.0 + (81.5 - 63.0) * t_inv
    inv_ry = (gy + 2.4) + 6.9 * np.sin(np.pi * t_inv)
    ax_b.plot(inv_rx, inv_ry, color=PURPLE, lw=2.1, solid_capstyle="round", zorder=5)
    _add_text(
        ax_b, 73.0, 34.6, "INV read maps", bg=bot_bg,
        color=PURPLE, fontsize=6.0, fontweight="bold", ha="center", va="center", zorder=5,
    )

    # Reference reads neatly aligned along backbone
    ax_b.add_patch(Rectangle((5.2, 15.8), 11.5, 1.8, facecolor=BLUE, edgecolor="none", zorder=4))
    _add_text(
        ax_b, 11.0, 12.2, "Ref reads", bg=bot_bg,
        color=BLUE, fontsize=6.0, ha="center", va="center", zorder=4,
    )

    _add_text(
        ax_b, 50.0, 5.0, "Reads align continuously across matching alternative paths",
        bg=bot_bg, color=GREEN_TXT, fontsize=6.0, ha="center", va="center", zorder=4,
    )

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx and sys.argv[arg_idx].strip() else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(outdir, "fig60_1_variation_graph_sv")
    check_and_save(fig, out_stem)
    plt.close(fig)
    print(f"Saved {out_stem}.png and {out_stem}.svg")


if __name__ == "__main__":
    main()