# FILE: fig49_4_callus_regeneration.py
"""Figure 49.4: Plant callus regeneration pathways and applications in crops
and grapevine.

Illustrative schematic and summary drawn from Chapter 49 (Section 49.6.2)
concepts and cited literature (Refs. 89, 96, 97, 98, 99, 100, 102, 103, 104,
105, 106, 107); not raw empirical data.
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
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    fig = plt.figure(figsize=(160.0 * MM, 88.0 * MM), facecolor="#FFFFFF")

    # Panel labels & titles
    fig.text(
        0.012, 0.932, "a", fontsize=10.0, fontweight="bold",
        color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.038, 0.934,
        r"Callus regeneration pathway ($\mathit{Arabidopsis}$)",
        fontsize=8.0, fontweight="bold", color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.512, 0.932, "b", fontsize=10.0, fontweight="bold",
        color=DARK, va="bottom", ha="left",
    )
    fig.text(
        0.538, 0.934,
        r"Crop & grapevine ($\mathit{Vitis\ vinifera}$ L.) outcomes",
        fontsize=8.0, fontweight="bold", color=DARK, va="bottom", ha="left",
    )

    # ------------------------------------------------------------------
    # PANEL (a): Arabidopsis somatic reprogramming & callus regeneration
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.014, 0.020, 0.476, 0.892))
    ax_a.axis("off")
    ax_a.set_xlim((-0.015, 1.015))
    ax_a.set_ylim((-0.015, 1.015))

    # Tier 1: Injury & wound cascades (Refs. 89, 98)
    t1 = mpatches.FancyBboxPatch(
        (0.01, 0.832), 0.98, 0.153,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.8,
    )
    ax_a.add_patch(t1)
    ax_a.text(
        0.50, 0.940,
        "Injury & somatic reprogramming " + _cite(89, 98),
        fontsize=6.5, fontweight="bold", color=ORANGE_TXT, ha="center", va="center",
    )
    ax_a.text(
        0.50, 0.870,
        "Wound cascades (WIND1 via B-type ARR) + auxin & cytokinin",
        fontsize=6.0, color=DARK, ha="center", va="center",
    )

    # Arrow Tier 1 -> Tier 2
    ax_a.annotate(
        "", xy=(0.50, 0.770), xytext=(0.50, 0.824),
        arrowprops=dict(arrowstyle="-|>", color=DARK, lw=1.0),
    )

    # Tier 2: Unorganised callus resembling root meristem tip (Refs. 96, 97, 99, 100)
    t2 = mpatches.FancyBboxPatch(
        (0.01, 0.456), 0.98, 0.306,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor="#F7FAFD", edgecolor=BLUE, linewidth=0.8,
    )
    ax_a.add_patch(t2)
    ax_a.text(
        0.50, 0.725,
        "Unorganised callus mass (root-meristem-like) " + _cite(97, 99),
        fontsize=6.45, fontweight="bold", color=BLUE_DARK, ha="center", va="center",
    )

    # Left sub-card: layered callus schematic + root meristem pathways (Refs. 99, 100)
    sub_l = mpatches.FancyBboxPatch(
        (0.035, 0.478), 0.435, 0.210,
        boxstyle="round,pad=0.008,rounding_size=0.016",
        facecolor="#FFFFFF", edgecolor=GREY_BAND, linewidth=0.65,
    )
    ax_a.add_patch(sub_l)
    ax_a.add_patch(mpatches.Rectangle((0.055, 0.630), 0.395, 0.034, facecolor=GREY_BG, edgecolor=GREY_BAND, lw=0.5))
    ax_a.add_patch(mpatches.Rectangle((0.055, 0.590), 0.395, 0.040, facecolor=GREEN_BG, edgecolor=GREEN, lw=0.7))
    ax_a.add_patch(mpatches.Rectangle((0.055, 0.556), 0.395, 0.034, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.5))
    ax_a.text(
        0.252, 0.610, "Middle layer (pluripotent)",
        fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center",
    )
    ax_a.text(
        0.252, 0.512,
        "Lateral root pathways " + _cite(99) + "\nXylem pericycle origin " + _cite(100),
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.18,
    )

    # Right sub-card: Middle layer pluripotency acquisition (Ref. 96)
    sub_r = mpatches.FancyBboxPatch(
        (0.500, 0.478), 0.465, 0.210,
        boxstyle="round,pad=0.008,rounding_size=0.016",
        facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.8,
    )
    ax_a.add_patch(sub_r)
    ax_a.text(
        0.732, 0.646,
        "Middle-layer pluripotency " + _cite(96),
        fontsize=6.15, fontweight="bold", color=GREEN_TXT, ha="center", va="center",
    )
    ax_a.text(
        0.732, 0.550,
        "WOX5, PLT1, PLT2 & ARR12\nmediate auxin production &\ncytokinin sensitivity",
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.22,
    )

    # Cleanly separated bifurcation arrows flanking the center hormone-ratio text
    ax_a.annotate(
        "", xy=(0.165, 0.352), xytext=(0.205, 0.446),
        arrowprops=dict(arrowstyle="-|>", color=ORANGE_TXT, lw=1.05),
    )
    ax_a.text(
        0.470, 0.402,
        "Distinct hormone ratios " + _cite(96),
        fontsize=6.1, fontweight="bold", color=DARK, ha="center", va="center",
    )
    ax_a.annotate(
        "", xy=(0.785, 0.352), xytext=(0.745, 0.446),
        arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=1.05),
    )

    # Tier 3 Left: Root regeneration
    t3_l = mpatches.FancyBboxPatch(
        (0.01, 0.018), 0.310, 0.326,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.8,
    )
    ax_a.add_patch(t3_l)
    ax_a.text(
        0.165, 0.298, "Root\nregeneration",
        fontsize=6.3, fontweight="bold", color=ORANGE_TXT, ha="center", va="center",
        linespacing=1.15,
    )
    ax_a.plot((0.165, 0.165), (0.228, 0.118), color=ORANGE_TXT, lw=1.4)
    ax_a.plot((0.165, 0.115), (0.195, 0.158), color=ORANGE_TXT, lw=1.0)
    ax_a.plot((0.165, 0.215), (0.180, 0.145), color=ORANGE_TXT, lw=1.0)
    ax_a.plot((0.165, 0.125), (0.148, 0.115), color=ORANGE_TXT, lw=0.9)
    ax_a.plot((0.165, 0.205), (0.138, 0.108), color=ORANGE_TXT, lw=0.9)
    ax_a.text(
        0.165, 0.062, "Organogenesis\nfrom callus " + _cite(96),
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.15,
    )

    # Tier 3 Right: Two-step shoot regeneration (Refs. 103, 107)
    t3_r = mpatches.FancyBboxPatch(
        (0.355, 0.018), 0.635, 0.326,
        boxstyle="round,pad=0.010,rounding_size=0.022",
        facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.85,
    )
    ax_a.add_patch(t3_r)
    ax_a.text(
        0.672, 0.304, "De novo shoot regeneration",
        fontsize=6.4, fontweight="bold", color=GREEN_TXT, ha="center", va="center",
    )

    s1_box = mpatches.FancyBboxPatch(
        (0.380, 0.184), 0.585, 0.088,
        boxstyle="round,pad=0.006,rounding_size=0.014",
        facecolor="#FFFFFF", edgecolor=GREEN, linewidth=0.7,
    )
    ax_a.add_patch(s1_box)
    ax_a.text(
        0.672, 0.228,
        "1. PLT3, PLT5 & PLT7 act via\nPLT1, PLT2 & CUC2 " + _cite(107),
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.18,
    )

    ax_a.annotate(
        "", xy=(0.672, 0.146), xytext=(0.672, 0.178),
        arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=0.9),
    )

    s2_box = mpatches.FancyBboxPatch(
        (0.380, 0.036), 0.585, 0.102,
        boxstyle="round,pad=0.006,rounding_size=0.014",
        facecolor="#FFFFFF", edgecolor=GREEN, linewidth=0.7,
    )
    ax_a.add_patch(s2_box)
    ax_a.text(
        0.672, 0.087,
        "2. Cytokinin promotes H3K27me3 removal\n"
        + r"before ARR & HD-ZIP III activate $\mathit{WUS}$ " + _cite(103),
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.20,
    )

    # ------------------------------------------------------------------
    # PANEL (b): Applied regeneration in crops & grapevine (V. vinifera L.)
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.514, 0.020, 0.474, 0.892))
    ax_b.axis("off")
    ax_b.set_xlim((-0.015, 1.015))
    ax_b.set_ylim((-0.015, 1.015))

    # --- Card 1: Monocot morphogenic regulators (Ref. 105) ---
    c1 = mpatches.FancyBboxPatch(
        (0.01, 0.678), 0.98, 0.305,
        boxstyle="round,pad=0.010,rounding_size=0.024",
        facecolor="#F7FAFD", edgecolor=BLUE, linewidth=0.8,
    )
    ax_b.add_patch(c1)
    ax_b.text(
        0.04, 0.942,
        r"Maize $\mathit{Bbm}$ & $\mathit{Wus2}$ in monocots " + _cite(105),
        fontsize=6.65, fontweight="bold", color=BLUE_DARK, ha="left", va="center",
    )

    ax_b.text(
        0.04, 0.870,
        "Callus recovery from recalcitrant PHH5G explants:",
        fontsize=6.05, color=DARK, ha="left", va="center",
    )
    bar_x0 = 0.04
    bar_w = 0.63
    bar_y = 0.790
    bar_h = 0.044
    ax_b.add_patch(mpatches.Rectangle((bar_x0, bar_y), bar_w, bar_h, facecolor=GREY_LIGHT, edgecolor=GREY_BAND, lw=0.6))
    ax_b.add_patch(mpatches.Rectangle((bar_x0, bar_y), 0.40 * bar_w, bar_h, facecolor=BLUE, edgecolor="none"))
    ax_b.annotate(
        "", xy=(bar_x0 + 0.50 * bar_w, bar_y + 0.5 * bar_h),
        xytext=(bar_x0 + 0.40 * bar_w, bar_y + 0.5 * bar_h),
        arrowprops=dict(arrowstyle="-|>", color=BLUE_DARK, lw=1.1, mutation_scale=8.0),
    )
    ax_b.text(
        0.700, bar_y + 0.5 * bar_h, ">40% recovered",
        fontsize=6.25, fontweight="bold", color=BLUE_DARK, ha="left", va="center",
    )
    ax_b.text(
        0.04, 0.724,
        "Stimulated transformation in sorghum, sugarcane & indica rice",
        fontsize=6.05, color=DARK, ha="left", va="center",
    )

    # --- Card 2: Culture-free edited meristems in dicots (Ref. 102) ---
    c2 = mpatches.FancyBboxPatch(
        (0.01, 0.398), 0.98, 0.244,
        boxstyle="round,pad=0.010,rounding_size=0.024",
        facecolor="#F5FBF8", edgecolor=GREEN, linewidth=0.8,
    )
    ax_b.add_patch(c2)
    ax_b.text(
        0.04, 0.602,
        "Culture-free de novo meristem editing " + _cite(102),
        fontsize=6.65, fontweight="bold", color=GREEN_TXT, ha="left", va="center",
    )

    p2a = mpatches.FancyBboxPatch(
        (0.04, 0.432), 0.275, 0.122,
        boxstyle="round,pad=0.006,rounding_size=0.016",
        facecolor="#FFFFFF", edgecolor=GREEN, linewidth=0.7,
    )
    ax_b.add_patch(p2a)
    ax_b.text(
        0.178, 0.493, "Developmental\nregulators + edits",
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.18,
    )

    ax_b.annotate(
        "", xy=(0.378, 0.493), xytext=(0.326, 0.493),
        arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=1.0),
    )

    p2b = mpatches.FancyBboxPatch(
        (0.388, 0.432), 0.340, 0.122,
        boxstyle="round,pad=0.006,rounding_size=0.016",
        facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.8,
    )
    ax_b.add_patch(p2b)
    ax_b.text(
        0.558, 0.493, "Edited meristems\nde novo (dicots)",
        fontsize=6.05, fontweight="bold", color=GREEN_TXT, ha="center", va="center",
        linespacing=1.18,
    )

    p2c = mpatches.FancyBboxPatch(
        (0.760, 0.432), 0.200, 0.122,
        boxstyle="round,pad=0.006,rounding_size=0.016",
        facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.75,
    )
    ax_b.add_patch(p2c)
    ax_b.text(
        0.860, 0.493, "Without\ntissue culture",
        fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center",
        linespacing=1.18,
    )

    # --- Card 3: Grapevine (Vitis vinifera L.) CRISPR/Cas9 (Refs. 104, 106) ---
    c3 = mpatches.FancyBboxPatch(
        (0.01, 0.018), 0.98, 0.344,
        boxstyle="round,pad=0.010,rounding_size=0.024",
        facecolor="#FAF8FD", edgecolor=PURPLE, linewidth=0.8,
    )
    ax_b.add_patch(c3)
    ax_b.text(
        0.04, 0.322,
        r"Grapevine ($\mathit{Vitis\ vinifera}$ L.) CRISPR/Cas9 " + _cite(104, 106),
        fontsize=6.65, fontweight="bold", color=PURPLE, ha="left", va="center",
    )

    # Sub-card 3A: Neo Muscat (Ref. 104)
    g1 = mpatches.FancyBboxPatch(
        (0.04, 0.048), 0.435, 0.232,
        boxstyle="round,pad=0.008,rounding_size=0.016",
        facecolor="#FFFFFF", edgecolor=GREY_BAND, linewidth=0.7,
    )
    ax_b.add_patch(g1)
    ax_b.text(
        0.258, 0.244,
        "Neo Muscat " + _cite(104),
        fontsize=6.2, fontweight="bold", color=PURPLE, ha="center", va="center",
    )
    # Stylized embryonic callus mound + pale albino shootlet icon
    ax_b.add_patch(mpatches.Ellipse((0.165, 0.148), 0.080, 0.028, facecolor=ORANGE_BG, edgecolor=ORANGE, lw=0.7))
    ax_b.plot((0.165, 0.165), (0.158, 0.194), color=PURPLE, lw=1.0)
    ax_b.add_patch(mpatches.Ellipse((0.140, 0.190), 0.045, 0.020, angle=25, facecolor="#FFFFFF", edgecolor=PURPLE, lw=0.85))
    ax_b.add_patch(mpatches.Ellipse((0.190, 0.190), 0.045, 0.020, angle=-25, facecolor="#FFFFFF", edgecolor=PURPLE, lw=0.85))
    ax_b.text(
        0.340, 0.172, "Albino\nshootlet",
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.15,
    )
    ax_b.text(
        0.258, 0.086,
        r"Embryonic calli → albino" + "\n" + r"$\mathit{VvPDS}$ regenerated plants",
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.18,
    )

    # Sub-card 3B: Chardonnay (Ref. 106)
    g2 = mpatches.FancyBboxPatch(
        (0.515, 0.048), 0.445, 0.232,
        boxstyle="round,pad=0.008,rounding_size=0.016",
        facecolor="#FFFFFF", edgecolor=GREY_BAND, linewidth=0.7,
    )
    ax_b.add_patch(g2)
    ax_b.text(
        0.738, 0.244,
        "Chardonnay " + _cite(106),
        fontsize=6.2, fontweight="bold", color=PURPLE, ha="center", va="center",
    )
    gb_x = 0.545
    gb_w = 0.245
    gb_y = 0.154
    gb_h = 0.036
    ax_b.add_patch(mpatches.Rectangle((gb_x, gb_y), gb_w, gb_h, facecolor=PURPLE, edgecolor="none"))
    ax_b.text(
        gb_x + gb_w + 0.024, gb_y + 0.5 * gb_h, "100%",
        fontsize=6.4, fontweight="bold", color=PURPLE, ha="left", va="center",
    )
    ax_b.text(
        0.738, 0.086,
        r"100% $\mathit{IdnDH}$ mutation in" + "\ncell mass & regenerated plants",
        fontsize=6.0, color=DARK, ha="center", va="center", linespacing=1.18,
    )

    return fig


def main():
    idx = 1
    outdir = sys.argv[idx] if len(sys.argv) > idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(outdir, "fig49_4_callus_regeneration")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()