# FILE: fig49_3_reprogramming_cell_atlases.py
"""Figure 49.3: Transcription-factor reprogramming and single-cell reference
atlases of cell identity.

Illustrative schematic and summary comparison drawn from Chapter 49 concepts
and cited literature (Refs. 8, 12, 17, 79, 80, 81, 108, 113, 114); not raw
empirical data.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import colors as mcolors

MM = 1.0 / 25.4
SEED = 20261126

# House palette (STYLE_SPEC_batch8_v2)
BLUE = "#1F72AE"
BLUE_DARK = "#155A8A"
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
DARK = "#1A1A1A"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
PURPLE_BG = "#ECEBF5"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_luminance(color):
    r, g, b = mcolors.to_rgb(color)

    def _lin(ch):
        return ch / 12.92 if ch <= 0.03928 else ((ch + 0.055) / 1.055) ** 2.4

    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _contrast_ratio(fg, bg):
    l1 = _rel_luminance(fg)
    l2 = _rel_luminance(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    """Automated layout, typography, WCAG contrast, bounds, and frame gate."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.get_size_inches()
    dpi = fig.dpi
    max_x = fig_w * dpi
    max_y = fig_h * dpi
    margin_px = 2.0

    errors = []
    all_texts = fig.findobj(matplotlib.text.Text)
    visible_boxes = []

    for txt in all_texts:
        raw = txt.get_text()
        if not raw or not raw.strip() or not txt.get_visible():
            continue
        alpha = txt.get_alpha()
        if alpha is not None and alpha == 0:
            continue

        # 1. Minimum font size check (>= 6.0 pt)
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0 pt: {raw!r}")

        # 2. WCAG contrast >= 4.5:1 against white (or opaque bbox facecolor)
        fg = txt.get_color()
        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            r, g, b, a = mcolors.to_rgba(fc)
            if a >= 0.9:
                bg = (r, g, b)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            errors.append(
                f"WCAG contrast {cr:.2f} < 4.5 for {raw!r} (fg={fg}, bg={bg})"
            )

        # 3. Text bounding box inside figure with >= 2 px margin
        tb = txt.get_window_extent(renderer=renderer)
        if tb.width <= 0 or tb.height <= 0:
            continue
        if (
            tb.x0 < margin_px
            or tb.y0 < margin_px
            or tb.x1 > max_x - margin_px
            or tb.y1 > max_y - margin_px
        ):
            errors.append(
                f"Text out of figure bounds ({tb.x0:.1f},{tb.y0:.1f},"
                f"{tb.x1:.1f},{tb.y1:.1f} vs {max_x:.1f}x{max_y:.1f}): {raw!r}"
            )
        visible_boxes.append((raw, tb))

    # 4. Pairwise text-overlap check (zero text collisions)
    n_boxes = len(visible_boxes)
    for i in range(n_boxes):
        raw_i, bi = visible_boxes[i]
        for j in range(i + 1, n_boxes):
            raw_j, bj = visible_boxes[j]
            ox = min(bi.x1, bj.x1) - max(bi.x0, bj.x0)
            oy = min(bi.y1, bj.y1) - max(bi.y0, bj.y0)
            if ox > 1.0 and oy > 1.0:
                errors.append(f"Text overlap between {raw_i!r} and {raw_j!r}")

    # 5. Annotations inside data axes must not cross the axes frame
    for ax in fig.axes:
        if not ax.axison:
            continue
        ax_bb = ax.get_window_extent(renderer=renderer)
        for txt in ax.texts:
            raw = txt.get_text()
            if not raw or not raw.strip() or not txt.get_visible():
                continue
            tb = txt.get_window_extent(renderer=renderer)
            if (
                tb.x0 < ax_bb.x0 - 0.5
                or tb.y0 < ax_bb.y0 - 0.5
                or tb.x1 > ax_bb.x1 + 0.5
                or tb.y1 > ax_bb.y1 + 0.5
            ):
                errors.append(
                    f"Annotation crosses data axes frame: {raw!r}"
                )

    if errors:
        raise RuntimeError("Layout gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def build_figure():
    plt.rcParams.update({
        "font.family": ["Liberation Sans", "DejaVu Sans"],
        "mathtext.fontset": "custom",
        "mathtext.rm": "Liberation Sans",
        "mathtext.it": "Liberation Sans:italic",
        "mathtext.bf": "Liberation Sans:bold",
        "font.size": 7.0,
        "axes.titlesize": 8.0,
        "axes.labelsize": 7.3,
        "xtick.labelsize": 6.5,
        "ytick.labelsize": 6.3,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    rng = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor="#FFFFFF")

    # Panel labels & titles
    fig.text(
        0.012, 0.930, "a", fontsize=10.0, fontweight="bold",
        color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.038, 0.932,
        "Reprogramming & direct conversion",
        fontsize=8.0, fontweight="bold", color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.512, 0.930, "b", fontsize=10.0, fontweight="bold",
        color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.538, 0.932,
        "Single-cell reference atlases & trajectories",
        fontsize=8.0, fontweight="bold", color=DARK, va="bottom", ha="left",
    )

    # ------------------------------------------------------------------
    # PANEL (a): Reprogramming to iPS cells + direct somatic conversion
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.014, 0.024, 0.474, 0.886))
    ax_a.axis("off")
    ax_a.set_xlim((-0.015, 1.015))
    ax_a.set_ylim((-0.015, 1.015))

    # Top container: OSKM reprogramming to pluripotency (Refs. 8, 17)
    top_box = mpatches.FancyBboxPatch(
        (0.01, 0.695), 0.98, 0.288,
        boxstyle="round,pad=0.010,rounding_size=0.024",
        facecolor="#F7FAFD", edgecolor=BLUE, linewidth=0.75,
    )
    ax_a.add_patch(top_box)
    ax_a.text(
        0.50, 0.942,
        "Reprogramming to pluripotency (iPS cells) " + _cite(8, 17),
        fontsize=6.6, fontweight="bold", color=BLUE_DARK, ha="center", va="center",
    )

    src_ips = mpatches.FancyBboxPatch(
        (0.035, 0.728), 0.285, 0.160,
        boxstyle="round,pad=0.008,rounding_size=0.018",
        facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.75,
    )
    ax_a.add_patch(src_ips)
    ax_a.text(
        0.178, 0.808, "Mouse & human\nfibroblasts",
        fontsize=6.15, fontweight="bold", color=DARK, ha="center", va="center",
    )

    ax_a.annotate(
        "", xy=(0.642, 0.822), xytext=(0.340, 0.822),
        arrowprops=dict(arrowstyle="-|>", color=BLUE_DARK, lw=1.25, mutation_scale=9.0),
    )
    ax_a.text(
        0.491, 0.872, "OSKM factors",
        fontsize=6.15, fontweight="bold", color=BLUE_DARK, ha="center", va="center",
    )
    ax_a.text(
        0.491, 0.758, "Oct3/4, Sox2,\nc-Myc, Klf4",
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.18,
    )

    dst_ips = mpatches.FancyBboxPatch(
        (0.658, 0.728), 0.308, 0.160,
        boxstyle="round,pad=0.008,rounding_size=0.018",
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.9,
    )
    ax_a.add_patch(dst_ips)
    ax_a.text(
        0.812, 0.808, "Induced pluripotent\nstem (iPS) cells",
        fontsize=6.15, fontweight="bold", color=BLUE_DARK, ha="center", va="center",
    )

    # Bottom container: Direct somatic conversion (Refs. 12, 79, 80, 81)
    bot_box = mpatches.FancyBboxPatch(
        (0.01, 0.015), 0.98, 0.642,
        boxstyle="round,pad=0.010,rounding_size=0.024",
        facecolor="#FAFAFA", edgecolor=GREY_BAND, linewidth=0.7,
    )
    ax_a.add_patch(bot_box)
    ax_a.text(
        0.50, 0.616,
        "Direct somatic conversion (transdifferentiation)",
        fontsize=6.6, fontweight="bold", color=DARK, ha="center", va="center",
    )

    # Grouped left box for fibroblast conversions (Refs. 12, 79, 80)
    fib_box = mpatches.FancyBboxPatch(
        (0.035, 0.190), 0.215, 0.372,
        boxstyle="round,pad=0.008,rounding_size=0.018",
        facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.75,
    )
    ax_a.add_patch(fib_box)
    ax_a.text(
        0.142, 0.376, "Mouse\nfibroblasts\n(in vitro)",
        fontsize=6.1, fontweight="bold", color=DARK, ha="center", va="center",
        linespacing=1.25,
    )

    # Separate left box for in vivo pancreatic exocrine conversion (Ref. 81)
    exo_box = mpatches.FancyBboxPatch(
        (0.035, 0.042), 0.215, 0.112,
        boxstyle="round,pad=0.008,rounding_size=0.018",
        facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.75,
    )
    ax_a.add_patch(exo_box)
    ax_a.text(
        0.142, 0.098, "Pancreatic\nexocrine cells",
        fontsize=6.05, fontweight="bold", color=ORANGE_TXT, ha="center", va="center",
        linespacing=1.2,
    )

    conv_rows = (
        (0.512, "Single cDNA " + _cite(12), "Myoblasts", GREEN_BG, GREEN, GREEN_TXT),
        (0.376, "Ascl1, Brn2, Myt1l " + _cite(79), "Neurons", PURPLE_BG, PURPLE, PURPLE),
        (0.240, "Gata4, Mef2c, Tbx5 " + _cite(80), "Cardiomyocyte-\nlike cells", RED_BG, RED, RED_TXT),
        (0.098, "Ngn3, Pdx1, Mafa " + _cite(81), "Pancreatic β-cells\n(in vivo)", ORANGE_BG, ORANGE, ORANGE_TXT),
    )

    for ry, flbl, tlbl, fc, ec, tc in conv_rows:
        ax_a.annotate(
            "", xy=(0.655, ry), xytext=(0.268, ry),
            arrowprops=dict(arrowstyle="-|>", color=tc, lw=1.05, mutation_scale=8.0),
        )
        ax_a.text(
            0.460, ry + 0.034, flbl,
            fontsize=6.0, color=DARK, ha="center", va="center",
        )
        tbox = mpatches.FancyBboxPatch(
            (0.668, ry - 0.046), 0.296, 0.092,
            boxstyle="round,pad=0.006,rounding_size=0.016",
            facecolor=fc, edgecolor=ec, linewidth=0.8,
        )
        ax_a.add_patch(tbox)
        ax_a.text(
            0.816, ry, tlbl,
            fontsize=6.05, fontweight="bold", color=tc, ha="center", va="center",
            linespacing=1.15,
        )

    # ------------------------------------------------------------------
    # PANEL (b): Top atlas cell-scale bar chart + bottom trajectory manifold
    # ------------------------------------------------------------------
    ax_b1 = fig.add_axes((0.672, 0.525, 0.308, 0.355))
    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)

    y_pos = np.array((0.0, 1.0, 2.0))
    cell_counts = np.array((2000000.0, 116312.0, 500000.0))
    bar_colors = (ORANGE, GREEN, BLUE)
    y_labels = (
        "Mouse organogenesis\n(9.5–13.5 d, 61 emb.)",
        "Mouse gastrulation\n(6.5–8.5 dpf)",
        "Tabula Sapiens\n(24 human tissues)",
    )

    ax_b1.barh(
        y_pos, cell_counts, height=0.52,
        color=bar_colors, edgecolor="none", alpha=0.88, zorder=2,
    )
    ax_b1.set_xscale("log")
    ax_b1.set_xlim((2.0e4, 1.8e8))
    ax_b1.set_ylim((-0.55, 2.55))
    ax_b1.set_yticks(y_pos)
    ax_b1.set_yticklabels(y_labels, fontsize=6.15, color=DARK)
    ax_b1.set_xticks((1.0e5, 1.0e6, 1.0e7))
    ax_b1.set_xticklabels((r"$10^5$", r"$10^6$", r"$10^7$"), fontsize=6.5, color=DARK)
    ax_b1.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
    ax_b1.set_xlabel("Cells profiled (log scale)", fontsize=7.0, color=DARK, labelpad=2.0)

    ann_specs = (
        (2.0, 500000.0, "~500k cells,\n>400 types " + _cite(108), BLUE_DARK),
        (1.0, 116312.0, "116,312 cells\n" + _cite(114), GREEN_TXT),
        (0.0, 2000000.0, "~2M cells,\n56 traj. " + _cite(113), ORANGE_TXT),
    )
    for ay, val, albl, acol in ann_specs:
        ax_b1.text(
            val * 1.32, ay, albl,
            fontsize=6.0, fontweight="bold", color=acol,
            ha="left", va="center", linespacing=1.15, zorder=3,
        )

    # Lower schematic: illustrative single-cell developmental trajectory manifold
    ax_b2 = fig.add_axes((0.514, 0.024, 0.474, 0.375))
    ax_b2.axis("off")
    ax_b2.set_xlim((-0.015, 1.015))
    ax_b2.set_ylim((-0.015, 1.015))

    m_box = mpatches.FancyBboxPatch(
        (0.01, 0.015), 0.98, 0.965,
        boxstyle="round,pad=0.010,rounding_size=0.024",
        facecolor="#FAFAFA", edgecolor=GREY_BAND, linewidth=0.7,
    )
    ax_b2.add_patch(m_box)
    ax_b2.text(
        0.50, 0.918,
        "Developmental trajectory manifold (illustrative)",
        fontsize=6.5, fontweight="bold", color=DARK, ha="center", va="center",
    )

    t = np.linspace(0.0, 1.0, 80)
    tx = 0.08 + 0.22 * t
    ty = 0.54 + 0.008 * np.sin(np.pi * t)
    ax_b2.plot(tx, ty, color=GREY_BAND, lw=1.6, zorder=1)

    br_specs = (
        (0.30, 0.54, 0.72, 0.77, BLUE),
        (0.30, 0.54, 0.72, 0.54, GREEN),
        (0.30, 0.54, 0.72, 0.31, ORANGE),
    )
    for x0, y0, x1, y1, col in br_specs:
        bx = x0 + (x1 - x0) * t
        by = y0 + (y1 - y0) * (1.0 - np.exp(-2.6 * t)) / (1.0 - np.exp(-2.6))
        ax_b2.plot(bx, by, color=col, lw=1.5, alpha=0.88, zorder=2)

        idx_s = np.linspace(4, 76, 13).astype(int)
        sx = bx[idx_s] + rng.normal(0.0, 0.010, size=len(idx_s))
        sy = by[idx_s] + rng.normal(0.0, 0.020, size=len(idx_s))
        ax_b2.scatter(sx, sy, s=9.0, color=col, alpha=0.68, edgecolors="none", zorder=3)

        if abs(y1 - 0.54) > 0.05:
            sign = 1.0 if y1 > 0.54 else -1.0
            tsub = np.linspace(0.0, 1.0, 30)
            sub_x = 0.51 + 0.20 * tsub
            sub_y = (y0 + (y1 - y0) * 0.75) - sign * 0.095 * tsub
            ax_b2.plot(sub_x, sub_y, color=PURPLE, lw=1.0, ls="--", alpha=0.78, zorder=2)

    rx = 0.095 + rng.normal(0.0, 0.020, size=18)
    ry = 0.54 + rng.normal(0.0, 0.036, size=18)
    ax_b2.scatter(rx, ry, s=10.0, color=PURPLE, alpha=0.72, edgecolors="none", zorder=3)

    ax_b2.plot((0.745, 0.760, 0.760, 0.745), (0.78, 0.78, 0.30, 0.30), color=GREY_TXT, lw=0.8)
    ax_b2.text(
        0.868, 0.54,
        "Diverse\ncell types\n(>400 in\nhuman)\n" + _cite(108),
        fontsize=6.0, fontweight="bold", color=BLUE_DARK,
        ha="center", va="center", linespacing=1.22,
    )

    ax_b2.text(
        0.18, 0.215, "Gastrulation " + _cite(114),
        fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center",
    )
    ax_b2.text(
        0.54, 0.215, "Organogenesis (56 traj.) " + _cite(113),
        fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center",
    )
    ax_b2.annotate(
        "", xy=(0.74, 0.135), xytext=(0.06, 0.135),
        arrowprops=dict(arrowstyle="-|>", color=DARK, lw=0.85),
    )
    ax_b2.text(
        0.48, 0.065,
        "Developmental time & branching fate trajectories",
        fontsize=6.0, color=DARK, ha="center", va="center",
    )

    return fig


def main():
    idx = 1
    outdir = sys.argv[idx] if len(sys.argv) > idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(outdir, "fig49_3_reprogramming_cell_atlases")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()