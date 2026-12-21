#!/usr/bin/env python3
"""
Figure 59.2 (v2): Decomposition of single-cell gene expression noise into intrinsic
and extrinsic components.

Schematic and illustrative diagrams grounded in Chapter 59 (refs 4, 56, 58, 59):
  - Panel (a): Illustrative dual-reporter scatter in Escherichia coli separating
    correlated cell-to-cell fluctuations (extrinsic noise) along the diagonal from
    uncorrelated fluctuations (intrinsic noise) perpendicular to the diagonal.
  - Panel (b): Illustrative log-log scaling of protein expression variance vs. mean
    abundance across Saccharomyces cerevisiae proteins under multiple growth conditions
    (proportional scaling in 43 proteins across 11 conditions, ref 59; stochastic mRNA
    production/destruction across >2,500 GFP-tagged proteins, ref 58; extrinsic floor
    at high abundance, ref 56).
Revision v2: Explicit log-scale tick positions and generous outer margins so all
tick labels sit comfortably inside figure bounds with zero clipping.
Note: Data clouds and curves are synthetic/illustrative schematics, not raw empirical data.
"""

import argparse
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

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

    rng = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160 * MM, 82 * MM), facecolor="white")

    # Panel labels
    fig.text(0.015, 0.93, "a", fontsize=10, fontweight="bold", va="bottom", color="#111111")
    fig.text(0.505, 0.93, "b", fontsize=10, fontweight="bold", va="bottom", color="#111111")

    # -------------------------------------------------------------------------
    # Panel (a): Dual-reporter noise decomposition (illustrative E. coli schematic)
    # -------------------------------------------------------------------------
    ax_a = fig.add_axes((0.08, 0.17, 0.37, 0.70))

    n_cells = 140
    ext_comp = rng.normal(0.52, 0.16, n_cells)
    int_1 = rng.normal(0.0, 0.055, n_cells)
    int_2 = rng.normal(0.0, 0.055, n_cells)
    rep1 = np.clip(ext_comp + int_1, 0.06, 0.94)
    rep2 = np.clip(ext_comp + int_2, 0.06, 0.94)

    ax_a.plot((0.05, 0.95), (0.05, 0.95), color=GREY_BAND, linestyle="--", linewidth=0.9, zorder=1)
    ax_a.scatter(rep1, rep2, s=11, color=BLUE, alpha=0.55, edgecolors="none", zorder=2)

    ax_a.annotate("", xy=(0.82, 0.82), xytext=(0.24, 0.24),
                  arrowprops=dict(arrowstyle="<->", color=ORANGE_TXT, lw=1.3), zorder=3)
    ax_a.text(0.72, 0.89, "Extrinsic noise\n(correlated)", fontsize=6.3,
              fontweight="bold", color=ORANGE_TXT, ha="center", va="center")

    ax_a.annotate("", xy=(0.39, 0.65), xytext=(0.65, 0.39),
                  arrowprops=dict(arrowstyle="<->", color=RED_TXT, lw=1.3), zorder=3)
    ax_a.text(0.75, 0.24, "Intrinsic noise\n(uncorrelated)", fontsize=6.3,
              fontweight="bold", color=RED_TXT, ha="center", va="center")

    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 1.0)
    ax_a.set_xticks((0.0, 0.25, 0.5, 0.75, 1.0))
    ax_a.set_yticks((0.0, 0.25, 0.5, 0.75, 1.0))
    ax_a.set_xlabel("Reporter 1 fluorescence (a.u.)", fontsize=7.5)
    ax_a.set_ylabel("Reporter 2 fluorescence (a.u.)", fontsize=7.5)
    ax_a.set_title(r"Dual-reporter $\it{E. coli}$ schematic " + _cite(4, 56),
                   fontsize=7.8, fontweight="bold", pad=6)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.tick_params(labelsize=6.8)

    # -------------------------------------------------------------------------
    # Panel (b): Illustrative variance vs. mean scaling in S. cerevisiae
    # -------------------------------------------------------------------------
    ax_b = fig.add_axes((0.58, 0.17, 0.38, 0.70))

    mu = np.logspace(1.0, 4.3, 200)
    var_prop = 8.0 * mu
    var_total = 8.0 * mu + 0.0025 * (mu ** 2)

    mu_pts = 10.0 ** rng.uniform(1.15, 4.15, 43)
    var_pts = (8.0 * mu_pts + 0.0025 * (mu_pts ** 2)) * (10.0 ** rng.normal(0.0, 0.15, 43))

    ax_b.scatter(mu_pts, var_pts, s=12, color=GREEN, alpha=0.65, edgecolors="none",
                 label=f"Illustrative proteins {_cite(58, 59)}", zorder=2)
    ax_b.plot(mu, var_prop, color=BLUE, linestyle="--", linewidth=1.2,
              label=r"$\sigma^2 \propto \mu$ (slope = 1)", zorder=3)
    ax_b.plot(mu, var_total, color=PURPLE, linewidth=1.5,
              label=f"With extrinsic floor {_cite(56, 59)}", zorder=4)

    ax_b.annotate("mRNA stochasticity\n" + _cite(58, 59),
                  xy=(70.0, 560.0), xytext=(15.0, 1.5e4),
                  fontsize=6.1, color=BLUE, ha="left", va="center",
                  arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.7))
    ax_b.annotate("Extrinsic noise\nat high abundance",
                  xy=(1.2e4, 4.6e5), xytext=(3.5e3, 1.0e6),
                  fontsize=6.1, color=PURPLE, ha="right", va="center",
                  arrowprops=dict(arrowstyle="->", color=PURPLE, lw=0.7))

    ax_b.set_xscale("log")
    ax_b.set_yscale("log")
    ax_b.set_xlim(10.0, 2.5e4)
    ax_b.set_ylim(50.0, 3.0e6)
    ax_b.set_xticks((1e1, 1e2, 1e3, 1e4))
    ax_b.set_yticks((1e2, 1e3, 1e4, 1e5, 1e6))
    ax_b.minorticks_off()
    ax_b.set_xlabel(r"Mean protein abundance, $\mu$ (a.u.)", fontsize=7.5)
    ax_b.set_ylabel(r"Expression variance, $\sigma^2$ (a.u.$^2$)", fontsize=7.5)
    ax_b.set_title(r"Illustrative $\it{S. cerevisiae}$ scaling " + _cite(58, 59),
                   fontsize=7.8, fontweight="bold", pad=6)
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)
    ax_b.tick_params(labelsize=6.8)
    ax_b.legend(loc="lower right", frameon=True, facecolor="white",
                edgecolor=GREY_BAND, fontsize=6.0)

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig59_2_expression_noise_decomposition")
    check_and_save(fig, out_stem)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 59.2 (v2)")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory for PNG and SVG")
    args = parser.parse_args()
    build_figure(args.outdir)


if __name__ == "__main__":
    main()