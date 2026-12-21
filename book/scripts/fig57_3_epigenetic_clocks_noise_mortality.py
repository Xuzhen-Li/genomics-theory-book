# fig57_3_epigenetic_clocks_noise_mortality.py
"""Figure 57.3: Epigenetic clocks across tissues and mammalian species, technical noise, and mortality prediction.

Schematic and illustrative summary drawn from Chapter 57 values and cited
literature (not raw empirical scatter points).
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
FIG_W = 160.0 * MM
FIG_H = 84.0 * MM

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
    return "[" + ", ".join(str(x) for x in nums) + "]"


def _rel_luminance(rgb):
    r, g, b = rgb
    vals = []
    for ch in (r, g, b):
        if ch <= 0.03928:
            vals.append(ch / 12.92)
        else:
            vals.append(((ch + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = vals
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _contrast_ratio(fg_color, bg_color):
    r1, g1, b1, _ = mcolors.to_rgba(fg_color)
    r2, g2, b2, _ = mcolors.to_rgba(bg_color)
    l1 = _rel_luminance((r1, g1, b1))
    l2 = _rel_luminance((r2, g2, b2))
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.get_window_extent(renderer=renderer)
    errors = []

    for txt in fig.findobj(matplotlib.text.Text):
        if not txt.get_visible():
            continue
        content = txt.get_text().strip()
        if not content:
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} pt < 6.0 pt: {content!r}")

        bg = "#FFFFFF"
        bp = txt.get_bbox_patch()
        if bp is not None and bp.get_visible():
            fc = bp.get_facecolor()
            r_fc, g_fc, b_fc, a_fc = mcolors.to_rgba(fc)
            if a_fc > 0.5:
                bg = (r_fc, g_fc, b_fc)
        cr = _contrast_ratio(txt.get_color(), bg)
        if cr < 4.5:
            errors.append(
                f"Contrast {cr:.2f} < 4.5 for {content!r} ({txt.get_color()} on {bg})"
            )

        tb = txt.get_window_extent(renderer=renderer)
        if (
            tb.x0 < fig_bbox.x0 + 2.0
            or tb.x1 > fig_bbox.x1 - 2.0
            or tb.y0 < fig_bbox.y0 + 2.0
            or tb.y1 > fig_bbox.y1 - 2.0
        ):
            errors.append(f"Text outside figure bounds: {content!r}")

    if errors:
        raise RuntimeError("Layout/style gate failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def build_figure():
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

    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor="white")

    # Panel labels
    fig.text(0.012, 0.925, "a", fontsize=10, fontweight="bold", va="bottom", color="#111111")
    fig.text(0.515, 0.925, "b", fontsize=10, fontweight="bold", va="bottom", color="#111111")

    # ------------------------------------------------------------------
    # Panel (a): Predicted DNAm age vs chronological age (illustrative)
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.085, 0.17, 0.39, 0.70))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    x_line = np.linspace(0.0, 1.0, 100)
    # Identity line and illustrative tight confidence band (r > 0.96, ref 63)
    ax_a.fill_between(
        x_line,
        np.clip(x_line - 0.055, 0.0, 1.05),
        np.clip(x_line + 0.055, 0.0, 1.05),
        color=BLUE_BG,
        alpha=0.9,
        zorder=1,
    )
    ax_a.plot(
        x_line,
        x_line,
        color=BLUE,
        linewidth=1.7,
        label="Universal mammalian " + _cite(63, 72),
        zorder=2,
    )
    ax_a.plot(
        x_line,
        0.96 * x_line + 0.015,
        color=GREEN,
        linewidth=1.4,
        linestyle="--",
        label="Horvath 353-CpG human " + _cite(2),
        zorder=3,
    )

    # Embryonic / iPSC near-zero anchor (ref 2)
    ax_a.scatter((0.02,), (0.02,), color=ORANGE, s=26, zorder=5)
    ax_a.text(
        0.15,
        0.075,
        "ESC / iPSC\nnear zero " + _cite(2),
        fontsize=6.0,
        color=ORANGE_TXT,
        ha="left",
        va="center",
    )

    # Summary callout for clock scope
    ax_a.text(
        0.04,
        0.96,
        "Horvath: 353 CpGs, 51 tissues,\n8,000 samples " + _cite(2),
        fontsize=6.0,
        color=GREEN_TXT,
        ha="left",
        va="top",
    )
    ax_a.text(
        0.97,
        0.24,
        "Universal clocks:\n>10,000 arrays, 59 tissues,\n128 species (r > 0.96)\n36,000 conserved CpGs "
        + _cite(63, 72),
        fontsize=6.0,
        color=BLUE,
        ha="right",
        va="bottom",
    )

    ax_a.set_xlim(0.0, 1.03)
    ax_a.set_ylim(0.0, 1.05)
    ax_a.set_xticks((0.0, 0.5, 1.0))
    ax_a.set_xticklabels(("0", "0.5", "1.0"), fontsize=6.5)
    ax_a.set_yticks((0.0, 0.5, 1.0))
    ax_a.set_yticklabels(("0", "0.5", "1.0"), fontsize=6.5)
    ax_a.set_xlabel("Relative chronological age", fontsize=7.5, labelpad=3)
    ax_a.set_ylabel("Predicted DNAm age (rel.)", fontsize=7.5, labelpad=3)
    ax_a.set_title(
        "Cross-tissue & mammalian clocks " + _cite(2, 63, 72),
        fontsize=8.0,
        pad=6,
        color="#111111",
    )
    ax_a.legend(
        loc="lower right",
        bbox_to_anchor=(0.99, 0.01),
        frameon=True,
        facecolor="white",
        edgecolor=GREY_BAND,
        framealpha=0.95,
        fontsize=6.0,
        handlelength=1.4,
        borderpad=0.3,
        labelspacing=0.25,
    )

    # ------------------------------------------------------------------
    # Panel (b): Technical noise & mortality prediction (top bar + bottom card)
    # ------------------------------------------------------------------
    ax_b_top = fig.add_axes((0.615, 0.57, 0.355, 0.30))
    ax_b_top.spines["top"].set_visible(False)
    ax_b_top.spines["right"].set_visible(False)

    y_pos = (1.0, 0.0)
    vals = (9.0, 1.5)
    colors = (RED, GREEN)
    ax_b_top.barh(y_pos, vals, height=0.52, color=colors, edgecolor="none")

    ax_b_top.text(
        9.25,
        1.0,
        "Up to 9 yr",
        fontsize=6.2,
        color=RED_TXT,
        va="center",
        ha="left",
        fontweight="bold",
    )
    ax_b_top.text(
        1.8,
        0.0,
        "≤ 1.5 yr (most replicates)",
        fontsize=6.2,
        color=GREEN_TXT,
        va="center",
        ha="left",
        fontweight="bold",
    )

    ax_b_top.set_xlim(0.0, 12.8)
    ax_b_top.set_ylim(-0.55, 1.55)
    ax_b_top.set_yticks(y_pos)
    ax_b_top.set_yticklabels(("Traditional\nclocks", "PC-retrained\nclocks"), fontsize=6.4)
    ax_b_top.set_xticks((0.0, 3.0, 6.0, 9.0))
    ax_b_top.set_xticklabels(("0", "3", "6", "9"), fontsize=6.3)
    ax_b_top.set_xlabel("Replicate deviation (years) " + _cite(62), fontsize=7.0, labelpad=2)
    ax_b_top.set_title(
        "Technical noise & mortality risk",
        fontsize=8.0,
        pad=6,
        color="#111111",
    )

    # Bottom schematic card inside Panel (b): 1st vs 2nd gen & pace clocks
    ax_b_bot = fig.add_axes((0.53, 0.06, 0.455, 0.38))
    ax_b_bot.set_xlim(0.0, 1.0)
    ax_b_bot.set_ylim(0.0, 1.0)
    ax_b_bot.axis("off")

    box1 = mpatches.FancyBboxPatch(
        (0.02, 0.54),
        0.96,
        0.42,
        boxstyle="round,pad=0.012,rounding_size=0.025",
        facecolor=ORANGE_BG,
        edgecolor=ORANGE_TXT,
        linewidth=0.8,
    )
    ax_b_bot.add_patch(box1)
    ax_b_bot.text(
        0.05,
        0.91,
        "1st-gen clocks (Horvath, Hannum) " + _cite(2, 44),
        fontsize=6.6,
        fontweight="bold",
        color=ORANGE_TXT,
        ha="left",
        va="top",
    )
    ax_b_bot.text(
        0.05,
        0.73,
        "Accurate chronological age; did not predict 10-yr\nmortality in fully adjusted TILDA models "
        + _cite(44),
        fontsize=6.0,
        color="#222222",
        ha="left",
        va="top",
        linespacing=1.22,
    )

    box2 = mpatches.FancyBboxPatch(
        (0.02, 0.03),
        0.96,
        0.46,
        boxstyle="round,pad=0.012,rounding_size=0.025",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=0.8,
    )
    ax_b_bot.add_patch(box2)
    ax_b_bot.text(
        0.05,
        0.44,
        "2nd-gen & pace clocks (PhenoAge, GrimAge, DunedinPACE)",
        fontsize=6.3,
        fontweight="bold",
        color=BLUE,
        ha="left",
        va="top",
    )
    ax_b_bot.text(
        0.05,
        0.28,
        "GrimAge: P = 2.0e-75 time-to-death "
        + _cite(46)
        + "; DunedinPACE adds\nincremental prediction "
        + _cite(42, 48)
        + ". Meta-analysis (23 studies,\n41,607 adults): +8-15% mortality per +5 yr DNAm age "
        + _cite(47),
        fontsize=6.0,
        color="#222222",
        ha="left",
        va="top",
        linespacing=1.18,
    )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 57.3.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    out_noext = os.path.join(
        args.out_dir, "fig57_3_epigenetic_clocks_noise_mortality"
    )
    fig = build_figure()
    check_and_save(fig, out_noext)


if __name__ == "__main__":
    main()