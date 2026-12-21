#!/usr/bin/env python3
"""
Figure 59.3: Constraint-based metabolic predictions of growth and gene essentiality
in Escherichia coli.

Schematic and illustrative diagrams grounded in Chapter 59 (refs 64, 71, 73, 107):
  - Panel (a): Comparison of in silico metabolic + transcriptional-regulatory model
    predictions against the Keio single-gene deletion screen on glycerol minimal
    medium (3,888 mutants tested, 119 unable to grow, ~91% prediction accuracy;
    refs 64, 71, 107).
  - Panel (b): Illustrative adaptive evolution trajectory of E. coli K-12 MG1655
    on glycerol over 40 days (~700 generations) from sub-optimal growth toward
    the in silico FBA predicted optimal growth rate (ref 73).
Note: Panel (b) shows an illustrative trajectory grounded in chapter values, not
raw empirical time-series measurements.
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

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
BLUE_BG = "#DEE4F0"


def _cite(*nums):
    return chr(91) + ", ".join(str(n) for n in nums) + chr(93)


def _rel_lum(rgba):
    r, g, b, _ = rgba
    def _lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _contrast_ratio(fg, bg):
    l1 = _rel_lum(to_rgba(fg))
    l2 = _rel_lum(to_rgba(bg))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w_px = fig.get_figwidth() * fig.dpi
    fig_h_px = fig.get_figheight() * fig.dpi
    issues = []

    for txt in fig.findobj(matplotlib.text.Text):
        if not txt.get_visible() or not txt.get_text().strip():
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            issues.append(f"Font too small ({fs:.2f}pt): {txt.get_text()!r}")
        bg = "white"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            _, _, _, alpha = to_rgba(fc)
            if alpha > 0.5:
                bg = fc
        cr = _contrast_ratio(txt.get_color(), bg)
        if cr < 4.5:
            issues.append(f"Low contrast ({cr:.2f}): {txt.get_text()!r}")
        bb = txt.get_window_extent(renderer=renderer)
        if bb.x0 < 2 or bb.y0 < 2 or bb.x1 > fig_w_px - 2 or bb.y1 > fig_h_px - 2:
            issues.append(f"Out of bounds: {txt.get_text()!r}")

    if issues:
        raise RuntimeError("Layout gate failed:\n" + "\n".join(issues))

    fig.savefig(path_noext + ".png", dpi=300, bbox_inches="tight", pad_inches=0.15)
    fig.savefig(path_noext + ".svg", bbox_inches="tight", pad_inches=0.15)


def build_figure(outdir):
    plt.rcParams.update({
        "font.family": ("Liberation Sans", "DejaVu Sans"),
        "font.size": 7.0,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    fig = plt.figure(figsize=(160 * MM, 82 * MM), facecolor="white")

    # Panel labels
    fig.text(0.015, 0.93, "a", fontsize=10, fontweight="bold", va="bottom", color="#111111")
    fig.text(0.505, 0.93, "b", fontsize=10, fontweight="bold", va="bottom", color="#111111")

    # -------------------------------------------------------------------------
    # Panel (a): Keio glycerol deletion screen vs. FBA + regulatory prediction
    # -------------------------------------------------------------------------
    ax_a = fig.add_axes((0.09, 0.19, 0.37, 0.67))

    categories = ("Correctly\npredicted", "Discrepancy")
    values = (91.0, 9.0)
    x_pos = (0.0, 1.0)
    colors = (BLUE, GREY_BAND)

    bars = ax_a.bar(x_pos, values, width=0.52, color=colors, edgecolor="#333333", linewidth=0.5, zorder=2)

    for bar, val in zip(bars, values):
        ax_a.text(bar.get_x() + bar.get_width() / 2.0, val + 2.5, f"~{int(val)}%",
                  fontsize=7.2, fontweight="bold", color="#111111", ha="center", va="bottom")

    # Summary callout box with exact chapter figures (refs 64, 71, 107)
    summary_txt = (
        f"Keio screen on glycerol {_cite(64, 71)}:\n"
        "3,888 single-gene mutants\n"
        "119 unable to grow\n"
        f"Curated models: BiGG {_cite(107)}"
    )
    ax_a.text(0.98, 0.96, summary_txt, transform=ax_a.transAxes,
              fontsize=6.1, color="#222222", ha="right", va="top",
              linespacing=1.35,
              bbox=dict(boxstyle="round,pad=0.35", facecolor=BLUE_BG,
                        edgecolor=BLUE, linewidth=0.6))

    ax_a.set_xticks(x_pos)
    ax_a.set_xticklabels(categories, fontsize=6.8)
    ax_a.set_yticks((0, 25, 50, 75, 100))
    ax_a.set_xlim(-0.55, 1.55)
    ax_a.set_ylim(0.0, 114.0)
    ax_a.set_ylabel("Share of mutants (%)", fontsize=7.5)
    ax_a.set_title(r"$\it{E. coli}$ essentiality prediction " + _cite(64, 71),
                   fontsize=7.8, fontweight="bold", pad=6)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.tick_params(labelsize=6.8)

    # -------------------------------------------------------------------------
    # Panel (b): Illustrative adaptive evolution on glycerol (40 days, ~700 gen)
    # -------------------------------------------------------------------------
    ax_b = fig.add_axes((0.58, 0.19, 0.38, 0.67))

    days = np.linspace(0.0, 40.0, 200)
    # Illustrative saturating trajectory from sub-optimal (~0.45) to predicted optimum (1.0)
    rel_growth = 0.45 + 0.54 * (1.0 - np.exp(-days / 13.0))

    ax_b.axhline(1.0, color=RED, linestyle="--", linewidth=1.1, zorder=2,
                 label=r"$\it{In\ silico}$ FBA optimum " + _cite(73))
    ax_b.plot(days, rel_growth, color=GREEN, linewidth=1.8, zorder=3,
              label="Illustrative evolved trajectory")

    # Start and end markers
    ax_b.scatter((0.0, 40.0), (0.45, 0.45 + 0.54 * (1.0 - np.exp(-40.0 / 13.0))),
                 s=24, color=GREEN_TXT, zorder=4)

    ax_b.annotate("Sub-optimal\nancestor", xy=(0.8, 0.47), xytext=(5.5, 0.36),
                  fontsize=6.2, color="#222222", ha="left", va="center",
                  arrowprops=dict(arrowstyle="->", color="#444444", lw=0.7))
    ax_b.annotate("40 days\n(~700 gen.)", xy=(39.2, 0.96), xytext=(25.5, 0.72),
                  fontsize=6.2, color=GREEN_TXT, fontweight="bold", ha="left", va="center",
                  arrowprops=dict(arrowstyle="->", color=GREEN_TXT, lw=0.7))

    ax_b.set_xlim(-1.5, 42.0)
    ax_b.set_ylim(0.25, 1.24)
    ax_b.set_xticks((0, 10, 20, 30, 40))
    ax_b.set_yticks((0.4, 0.6, 0.8, 1.0, 1.2))
    ax_b.set_xlabel("Evolution time on glycerol (days)", fontsize=7.5)
    ax_b.set_ylabel("Relative growth rate\n(fraction of optimum)", fontsize=7.5)
    ax_b.set_title(r"Adaptive evolution ($\it{E. coli}$ MG1655) " + _cite(73),
                   fontsize=7.8, fontweight="bold", pad=6)
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)
    ax_b.tick_params(labelsize=6.8)
    ax_b.legend(loc="lower right", frameon=True, facecolor="white",
                edgecolor=GREY_BAND, fontsize=6.0)

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig59_3_fba_essentiality_evolution")
    check_and_save(fig, out_stem)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 59.3")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory for PNG and SVG")
    args = parser.parse_args()
    build_figure(args.outdir)


if __name__ == "__main__":
    main()