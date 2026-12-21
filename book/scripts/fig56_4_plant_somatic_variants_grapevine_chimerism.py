# FILE: fig56_4_plant_somatic_variants_grapevine_chimerism.py
"""Figure 56.4 — Somatic mutation buffering in long-lived trees and clonal variants in grapevine.

Schematic drawn for this book from Chapter 56 concepts and cited literature
(not raw empirical data).
"""

import argparse
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
from matplotlib.colors import to_rgb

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


def _cite(*nums):
    return chr(91) + ", ".join(str(n) for n in nums) + chr(93)


def _rel_lum(hex_or_rgba):
    r, g, b = to_rgb(hex_or_rgba)
    vals = []
    for c in (r, g, b):
        vals.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    rl, gl, bl = vals
    return 0.2126 * rl + 0.7152 * gl + 0.0722 * bl


def _contrast_ratio(fg, bg):
    l1 = _rel_lum(fg)
    l2 = _rel_lum(bg)
    hi, lo = (l1, l2) if l1 >= l2 else (l2, l1)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()
    errors = []

    for txt in fig.findobj(match=matplotlib.text.Text):
        s = txt.get_text().strip()
        if not s or not txt.get_visible():
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0 for text: {s!r}")

        fg = txt.get_color()
        bbox_patch = txt.get_bbox_patch()
        bg = bbox_patch.get_facecolor() if bbox_patch is not None else "white"
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5 - 1e-3:
            errors.append(f"Low contrast {cr:.2f} for text {s!r} ({fg} on {bg})")

        bb = txt.get_window_extent(renderer=renderer)
        if bb.x0 < 2 or bb.y0 < 2 or bb.x1 > fig_w - 2 or bb.y1 > fig_h - 2:
            errors.append(
                f"Text out of figure bounds: {s!r} "
                f"({bb.x0:.1f},{bb.y0:.1f},{bb.x1:.1f},{bb.y1:.1f}) vs ({fig_w},{fig_h})"
            )

    if errors:
        raise RuntimeError("Layout/style gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def build_figure(outdir):
    plt.rcParams.update({
        "font.family": ("Liberation Sans", "DejaVu Sans"),
        "font.size": 7.0,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    fig = plt.figure(figsize=(160 * MM, 86 * MM), facecolor="white")

    fig.text(0.012, 0.94, "a", fontsize=10, fontweight="bold", va="bottom", ha="left", color="black")
    fig.text(0.51, 0.94, "b", fontsize=10, fontweight="bold", va="bottom", ha="left", color="black")

    # ------------------------------------------------------------------
    # Panel (a): Somatic mutation buffering in long-lived trees
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.025, 0.04, 0.465, 0.88))
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 10.0)
    ax_a.axis("off")

    ax_a.text(
        5.0, 9.75,
        "Somatic mutation buffering in long-lived trees",
        fontsize=8.0, fontweight="bold", ha="center", va="top", color="black",
    )

    # Top schematic box: Apical & quiescent axillary meristems
    ax_a.add_patch(
        FancyBboxPatch(
            (0.2, 5.55), 9.6, 3.55,
            boxstyle="round,pad=0.15,rounding_size=0.3",
            facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.75,
        )
    )

    # Stylized branching tree schematic on left side of top box
    ax_a.plot((1.8, 1.8), (5.85, 7.2), color=GREEN_TXT, linewidth=2.0)
    ax_a.plot((1.8, 0.9), (7.2, 8.4), color=GREEN_TXT, linewidth=1.4)
    ax_a.plot((1.8, 2.7), (7.2, 8.4), color=GREEN_TXT, linewidth=1.4)
    ax_a.plot((0.9, 0.55), (8.4, 8.85), color=GREEN, linewidth=1.0)
    ax_a.plot((0.9, 1.3), (8.4, 8.85), color=GREEN, linewidth=1.0)
    ax_a.plot((2.7, 2.3), (8.4, 8.85), color=GREEN, linewidth=1.0)
    ax_a.plot((2.7, 3.05), (8.4, 8.85), color=GREEN, linewidth=1.0)

    # Quiescent axillary meristem nodes
    for nx, ny in ((1.8, 7.2), (0.9, 8.4), (2.7, 8.4)):
        ax_a.add_patch(Circle((nx, ny), radius=0.16, facecolor=ORANGE, edgecolor="white", linewidth=0.6, zorder=4))

    ax_a.text(
        6.55, 8.45,
        "Early-set-aside quiescent\naxillary meristems " + _cite(103),
        fontsize=6.4, fontweight="bold", ha="center", va="center", color=GREEN_TXT,
    )
    ax_a.text(
        6.55, 6.75,
        "7-9 divisions from apical meristem;\n"
        "branches grow exponentially while\n"
        "cell divisions rise linearly (slows\n"
        "Muller's ratchet " + _cite(103) + ")",
        fontsize=6.1, ha="center", va="center", color="black",
    )

    # Middle box: 234-year-old oak
    ax_a.add_patch(
        FancyBboxPatch(
            (0.2, 3.25), 9.6, 1.95,
            boxstyle="round,pad=0.15,rounding_size=0.3",
            facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.7,
        )
    )
    ax_a.text(
        5.0, 4.22,
        "234-year-old oak " + _cite(101) + ": only a few fixed somatic SNVs\n"
        "traceable across nested younger sectors (protected stem cells)",
        fontsize=6.2, ha="center", va="center", color="black",
    )

    # Bottom box: Tropical Shorea time-based clock
    ax_a.add_patch(
        FancyBboxPatch(
            (0.2, 0.45), 9.6, 2.45,
            boxstyle="round,pad=0.15,rounding_size=0.3",
            facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.7,
        )
    )
    ax_a.text(
        5.0, 1.68,
        r"Tropical $\mathit{Shorea\ laevis}$ & $\mathit{S.\ leprosula}$ " + _cite(99) + ":\n"
        r"3.7x higher per-metre rate in slow-growing $\mathit{S.\ laevis}$" + "\n"
        "-> constant annual clock; neutral in trees, purged in offspring",
        fontsize=6.1, ha="center", va="center", color="black",
    )

    # ------------------------------------------------------------------
    # Panel (b): Clonal propagation & somatic variants in grapevine
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.52, 0.04, 0.465, 0.88))
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 10.0)
    ax_b.axis("off")

    ax_b.text(
        5.0, 9.75,
        r"Clonal variants in grapevine ($\mathit{Vitis\ vinifera}$)",
        fontsize=8.0, fontweight="bold", ha="center", va="top", color="black",
    )

    ax_b.text(
        5.0, 9.05,
        "Vegetative propagation: ~95% of French nursery vines from clonal selection " + _cite(106),
        fontsize=6.0, ha="center", va="center", color=GREY_TXT,
    )

    # Card 1: Pinot noir mobile elements
    ax_b.add_patch(
        FancyBboxPatch(
            (0.2, 6.65), 9.6, 1.95,
            boxstyle="round,pad=0.15,rounding_size=0.3",
            facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.7,
        )
    )
    ax_b.text(
        0.5, 8.05,
        "Pinot noir clones vs PN40024 " + _cite(106),
        fontsize=6.4, fontweight="bold", ha="left", va="center", color=BLUE,
    )
    ax_b.text(
        0.5, 7.20,
        "Mobile-element insertion polymorphism highest for clonal variation\n"
        "(4 highly polymorphic elements confirmed across French Pinot clones)",
        fontsize=6.0, ha="left", va="center", color="black",
    )

    # Card 2: Tempranillo Blanco bud sport
    ax_b.add_patch(
        FancyBboxPatch(
            (0.2, 3.85), 9.6, 2.40,
            boxstyle="round,pad=0.15,rounding_size=0.3",
            facecolor=RED_BG, edgecolor=RED, linewidth=0.75,
        )
    )
    ax_b.text(
        0.5, 5.72,
        "Tempranillo Tinto (black) -> Tempranillo Blanco (white) " + _cite(105),
        fontsize=6.3, fontweight="bold", ha="left", va="center", color=RED_TXT,
    )
    ax_b.text(
        0.5, 4.65,
        "Chromothripsis-like rearrangement (>=11 clustered breakpoints across\n"
        r"3 linkage groups): 313 genes hemizygous incl. $\mathit{MYB}$ anthocyanin" + "\n"
        "regulators; low gamete viability & compromised fruit set",
        fontsize=6.0, ha="left", va="center", color="black",
    )

    # Card 3: Chardonnay & Cabernet Sauvignon SVs
    ax_b.add_patch(
        FancyBboxPatch(
            (0.2, 1.45), 9.6, 2.00,
            boxstyle="round,pad=0.15,rounding_size=0.3",
            facecolor=GREY_LIGHT, edgecolor=PURPLE, linewidth=0.7,
        )
    )
    ax_b.text(
        0.5, 2.95,
        "Chardonnay & Cabernet Sauvignon structural variants " + _cite(104),
        fontsize=6.3, fontweight="bold", ha="left", va="center", color=PURPLE,
    )
    ax_b.text(
        0.5, 2.05,
        "1 in 7 Chardonnay genes hemizygous via SVs; purifying selection against\n"
        "inversions/translocations, yet recessive accrual in clonal lineages",
        fontsize=6.0, ha="left", va="center", color="black",
    )

    # Bottom open-gap note (preserving NEEDS SOURCE without fabricating)
    ax_b.text(
        5.0, 0.55,
        "Meristematic cell-layer chimerism in grapevine bud sports remains\n"
        "unaddressed in current chapter citations (primary histology/genetics needed)",
        fontsize=6.0, ha="center", va="center", color=GREY_TXT,
    )

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig56_4_plant_somatic_variants_grapevine_chimerism")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 56.4.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()