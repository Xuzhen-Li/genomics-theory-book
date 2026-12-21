# fig57_2_mortality_diversity_extrinsic_scaling.py
"""Figure 57.2: Diversity of age-specific mortality trajectories and extrinsic mortality scaling.

Stylized mortality trajectories across 46 species and the published power-law
scaling equation omega = 0.294 * m0^0.367 (not raw empirical scatter points).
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
    # Panel (a): Five standardised mortality trajectory shapes (46 species)
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.085, 0.17, 0.39, 0.70))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    x = np.linspace(0.0, 1.0, 200)

    y_inc = 0.25 + 1.55 * (x ** 2.1)
    y_const = np.full_like(x, 0.95)
    y_dec = 1.60 * np.exp(-2.3 * x) + 0.18
    y_hump = 0.40 + 1.20 * np.exp(-((x - 0.45) ** 2) / 0.06)
    y_bow = 1.45 - 1.05 * np.sin(np.pi * x)

    ax_a.plot(x, y_inc, color=RED, linewidth=1.6, label="Increasing")
    ax_a.plot(x, y_const, color=GREY_TXT, linewidth=1.4, linestyle="--", label="Constant")
    ax_a.plot(x, y_dec, color=GREEN, linewidth=1.6, label="Decreasing " + _cite(52))
    ax_a.plot(x, y_hump, color=ORANGE, linewidth=1.5, linestyle="-.", label="Humped")
    ax_a.plot(x, y_bow, color=PURPLE, linewidth=1.5, linestyle=":", label="Bowed")

    ax_a.text(
        0.03,
        0.08,
        "46 species: 11 mammals, 12 other vertebrates,\n10 invertebrates, 12 plants, 1 green alga "
        + _cite(24),
        fontsize=6.0,
        color="#333333",
        ha="left",
        va="bottom",
    )

    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 2.05)
    ax_a.set_xticks((0.0, 0.5, 1.0))
    ax_a.set_xticklabels(("Maturity", "Mid", "Terminal"), fontsize=6.5)
    ax_a.set_yticks((0.5, 1.0, 1.5))
    ax_a.set_yticklabels(("0.5", "1.0", "1.5"), fontsize=6.5)
    ax_a.set_xlabel("Relative adult age (stylised)", fontsize=7.5, labelpad=3)
    ax_a.set_ylabel("Standardised mortality (rel.)", fontsize=7.5, labelpad=3)
    ax_a.set_title(
        "Mortality trajectory shapes " + _cite(24, 52),
        fontsize=8.0,
        pad=6,
        color="#111111",
    )
    ax_a.legend(
        loc="upper center",
        ncol=2,
        frameon=True,
        facecolor="white",
        edgecolor=GREY_BAND,
        framealpha=0.95,
        fontsize=6.0,
        handlelength=1.5,
        columnspacing=0.8,
        borderpad=0.3,
        labelspacing=0.25,
    )

    # ------------------------------------------------------------------
    # Panel (b): Weibull ageing rate omega = 0.294 * m0^0.367 ref 16
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.605, 0.17, 0.37, 0.70))
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)

    m0 = np.logspace(-2.0, 0.0, 200)
    omega = 0.294 * (m0 ** 0.367)

    ax_b.loglog(m0, omega, color=BLUE, linewidth=1.9, label="Birds & mammals " + _cite(16))

    # Reference points along the published power law (illustrative anchors)
    m0_low = 0.02
    w_low = 0.294 * (m0_low ** 0.367)
    m0_high = 0.50
    w_high = 0.294 * (m0_high ** 0.367)
    ax_b.scatter((m0_low, m0_high), (w_low, w_high), color=BLUE, s=16, zorder=4)

    ax_b.text(
        0.013,
        0.265,
        r"$\omega = 0.294\,m_0^{0.367}$ (yr) " + _cite(16),
        fontsize=6.6,
        color=BLUE,
        ha="left",
        va="top",
    )

    # Callout box for vertebrate regression + databases
    callout = mpatches.FancyBboxPatch(
        (0.03, 0.03),
        0.94,
        0.315,
        transform=ax_b.transAxes,
        boxstyle="round,pad=0.015,rounding_size=0.02",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=0.6,
        zorder=3,
    )
    ax_b.add_patch(callout)
    ax_b.text(
        0.06,
        0.315,
        "Mammalian families (124 vert. families) " + _cite(28) + ":\n"
        "Ext. mortality +0.215 | Gestation -0.217\n"
        "Age at maturity -0.553; primates " + _cite(53) + "\n"
        "COMPADRE 5,621 " + _cite(69) + " | COMADRE 1,625 " + _cite(73),
        transform=ax_b.transAxes,
        fontsize=6.0,
        color="#1A1A1A",
        ha="left",
        va="top",
        linespacing=1.22,
        zorder=4,
    )

    ax_b.set_xlim(0.01, 1.0)
    ax_b.set_ylim(0.015, 0.40)
    ax_b.set_xticks((0.01, 0.1, 1.0))
    ax_b.set_xticklabels(("0.01", "0.1", "1.0"), fontsize=6.5)
    ax_b.set_yticks((0.02, 0.05, 0.1, 0.2, 0.4))
    ax_b.set_yticklabels(("0.02", "0.05", "0.1", "0.2", "0.4"), fontsize=6.5)
    ax_b.set_xlabel(r"Initial extrinsic mortality $m_0$ (yr$^{-1}$)", fontsize=7.5, labelpad=3)
    ax_b.set_ylabel(r"Weibull ageing rate $\omega$ (yr$^{-1}$)", fontsize=7.5, labelpad=3)
    ax_b.set_title(
        "Extrinsic mortality scaling " + _cite(16, 28),
        fontsize=8.0,
        pad=6,
        color="#111111",
    )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 57.2.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    out_noext = os.path.join(
        args.out_dir, "fig57_2_mortality_diversity_extrinsic_scaling"
    )
    fig = build_figure()
    check_and_save(fig, out_noext)


if __name__ == "__main__":
    main()
