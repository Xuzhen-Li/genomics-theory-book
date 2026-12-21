# FILE: fig56_3_petos_paradox_scaling_defences.py
"""Figure 56.3 — Peto's paradox, within-species scaling and evolved cancer-resistance mechanisms.

Schematic and cited summary drawn for this book from Chapter 56 concepts
and cited literature (not raw empirical data).
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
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
    fig.text(0.515, 0.94, "b", fontsize=10, fontweight="bold", va="bottom", ha="left", color="black")

    # ------------------------------------------------------------------
    # Panel (a): Peto's paradox conceptual scaling & cited benchmarks
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.085, 0.19, 0.40, 0.70))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    # Conceptual x-axis: log10 relative cell-years (Mouse=0, Human=3, Elephant=5, Whale=6)
    x = np.linspace(0.0, 6.2, 200)
    naive_y = 2.0 + 36.0 * (1.0 / (1.0 + np.exp(-1.05 * (x - 2.6))))
    obs_y = np.full_like(x, 8.5)

    ax_a.plot(x, naive_y, color=RED, linestyle="--", linewidth=1.3, label="Naive cell-number expectation " + _cite(1, 41))
    ax_a.fill_between(x, 4.0, 14.0, color=BLUE_BG, alpha=0.55)
    ax_a.plot(x, obs_y, color=BLUE, linewidth=1.3, label="Observed flat mammalian trend " + _cite(35, 36))

    # Cited benchmark: Human 11-25%
    ax_a.vlines(3.0, 11.0, 25.0, color=ORANGE, linewidth=2.6, zorder=4)
    ax_a.plot(3.0, 18.0, "o", color=ORANGE, markersize=4.5, markeredgecolor="white", markeredgewidth=0.6, zorder=5)
    ax_a.text(
        3.15, 22.0,
        "Human:\n11-25% " + _cite(34),
        fontsize=6.2, color=ORANGE_TXT, ha="left", va="center", fontweight="bold",
    )

    # Cited benchmark: Elephant 4.81% (95% CI 3.14-6.49%)
    ax_a.vlines(5.0, 3.14, 6.49, color=GREEN, linewidth=2.2, zorder=4)
    ax_a.plot(5.0, 4.81, "o", color=GREEN, markersize=4.8, markeredgecolor="white", markeredgewidth=0.6, zorder=5)
    ax_a.text(
        4.85, 1.5,
        "Elephant: 4.81%\n(CI 3.14-6.49%) " + _cite(34),
        fontsize=6.1, color=GREEN_TXT, ha="center", va="bottom", fontweight="bold",
    )

    ax_a.set_xlim(-0.2, 6.3)
    ax_a.set_ylim(0.0, 43.0)
    ax_a.set_xticks((0.2, 3.0, 5.0, 6.0))
    ax_a.set_xticklabels(("Mouse", "Human", "Elephant", "Whale"), fontsize=6.5, color="black")
    ax_a.set_xlabel("Body size x lifespan (schematic log scale)", fontsize=7.2, color="black")
    ax_a.set_ylabel("Cancer mortality (%)", fontsize=7.2, color="black")
    ax_a.set_title("Peto's paradox across mammals", fontsize=8.0, fontweight="bold", pad=6, color="black")
    ax_a.tick_params(axis="y", labelsize=6.6, colors="black")

    ax_a.legend(loc="upper left", frameon=False, fontsize=6.0, handlelength=1.6, borderaxespad=0.2)

    fig.text(
        0.285, 0.035,
        "191 zoo species (carnivore peak " + _cite(35) + "); 37 necropsy species (litter size P = 0.005 " + _cite(36) + ")",
        fontsize=6.0, ha="center", va="bottom", color=GREY_TXT,
    )

    # ------------------------------------------------------------------
    # Panel (b) Top: Within-species human height scaling (HR per 10 cm)
    # ------------------------------------------------------------------
    ax_bt = fig.add_axes((0.615, 0.61, 0.320, 0.27))
    ax_bt.spines["top"].set_visible(False)
    ax_bt.spines["right"].set_visible(False)

    ax_bt.axvline(1.00, color=GREY_BAND, linestyle=":", linewidth=0.8)

    y_men = 0.25
    y_wom = 1.05
    bar_h = 0.28

    # Predicted vs Observed HR per +10 cm height
    ax_bt.barh(y_wom + 0.16, 1.13 - 1.0, left=1.0, height=bar_h, color=BLUE_BG, edgecolor=BLUE, linewidth=0.7, label="Predicted")
    ax_bt.barh(y_wom - 0.16, 1.12 - 1.0, left=1.0, height=bar_h, color=BLUE, edgecolor="none", label="Observed")

    ax_bt.barh(y_men + 0.16, 1.11 - 1.0, left=1.0, height=bar_h, color=ORANGE_BG, edgecolor=ORANGE, linewidth=0.7)
    ax_bt.barh(y_men - 0.16, 1.09 - 1.0, left=1.0, height=bar_h, color=ORANGE, edgecolor="none")

    ax_bt.text(1.135, y_wom + 0.16, "1.13 pred", fontsize=6.0, va="center", ha="left", color=BLUE)
    ax_bt.text(1.125, y_wom - 0.16, "1.12 obs", fontsize=6.0, va="center", ha="left", color="black")
    ax_bt.text(1.115, y_men + 0.16, "1.11 pred", fontsize=6.0, va="center", ha="left", color=ORANGE_TXT)
    ax_bt.text(1.095, y_men - 0.16, "1.09 obs", fontsize=6.0, va="center", ha="left", color="black")

    ax_bt.set_yticks((y_men, y_wom))
    ax_bt.set_yticklabels(("Men", "Women"), fontsize=6.6, color="black")
    ax_bt.set_xlim(0.99, 1.22)
    ax_bt.set_ylim(-0.2, 1.55)
    ax_bt.set_xlabel("Human cancer HR per +10 cm height " + _cite(38), fontsize=6.8, color="black")
    ax_bt.set_title("Within-species scaling & evolved defences", fontsize=8.0, fontweight="bold", pad=5, color="black")
    ax_bt.tick_params(axis="x", labelsize=6.4, colors="black")

    # ------------------------------------------------------------------
    # Panel (b) Bottom: Tested cancer-resistance mechanisms (3 cards)
    # ------------------------------------------------------------------
    ax_bb = fig.add_axes((0.525, 0.04, 0.455, 0.45))
    ax_bb.set_xlim(0.0, 10.0)
    ax_bb.set_ylim(0.0, 10.0)
    ax_bb.axis("off")

    cards = (
        (
            6.9, BLUE_BG, BLUE,
            "African elephant " + _cite(34, 37),
            r">=20 $\mathit{TP53}$ copies (19 retrogenes); 14.64% vs 7.17% apoptosis",
        ),
        (
            3.65, GREEN_BG, GREEN,
            "Naked mole-rat " + _cite(67, 70, 73),
            r"Early contact inhibition & high-MM hyaluronan ($\mathit{nmrHas2}$ mice)",
        ),
        (
            0.4, PURPLE, PURPLE,
            "Blind mole-rat " + _cite(71),
            r"IFN-$\beta$-mediated necrotic cell death in fibroblasts",
        ),
    )

    for y0, bg_col, edge_col, title_txt, body_txt in cards:
        fill_col = GREY_LIGHT if bg_col == PURPLE else bg_col
        ax_bb.add_patch(
            FancyBboxPatch(
                (0.15, y0), 9.7, 2.75,
                boxstyle="round,pad=0.12,rounding_size=0.3",
                facecolor=fill_col, edgecolor=edge_col, linewidth=0.75,
            )
        )
        ax_bb.text(
            0.45, y0 + 2.05, title_txt,
            fontsize=6.4, fontweight="bold", ha="left", va="center", color="black",
        )
        ax_bb.text(
            0.45, y0 + 0.85, body_txt,
            fontsize=6.0, ha="left", va="center", color="black",
        )

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig56_3_petos_paradox_scaling_defences")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 56.3.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()