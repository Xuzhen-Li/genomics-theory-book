# FILE: fig56_1_multistage_clonal_evolution_heterogeneity.py
"""Figure 56.1 — Multistage clonal evolution and intratumour heterogeneity.

Schematic and illustrative curves drawn for this book from Chapter 56 concepts
and cited literature (not raw empirical data).
"""

import argparse
import os
import numpy as np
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

    fig = plt.figure(figsize=(160 * MM, 82 * MM), facecolor="white")

    # Panel labels
    fig.text(0.012, 0.935, "a", fontsize=10, fontweight="bold", va="bottom", ha="left", color="black")
    fig.text(0.515, 0.935, "b", fontsize=10, fontweight="bold", va="bottom", ha="left", color="black")

    # ------------------------------------------------------------------
    # Panel (a): Multistage clonal evolution & branching subclones
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.025, 0.06, 0.47, 0.85))
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 10.0)
    ax_a.axis("off")

    ax_a.text(
        5.0, 9.65,
        "Multistage clonal expansion & branching",
        fontsize=8.0, fontweight="bold", ha="center", va="top", color="black",
    )

    # Progression stages (stacked / fishplot-like schematic ribbons)
    # Normal cell -> Trunk clone -> Branching subclones
    x_grid = np.linspace(0.7, 9.4, 200)
    y_mid = 5.3

    # Trunk envelope
    w_trunk = np.where(
        x_grid < 2.2,
        0.18 + 0.45 * np.clip((x_grid - 0.7) / 1.5, 0.0, 1.0),
        0.63 + 1.55 * np.clip((x_grid - 2.2) / 7.2, 0.0, 1.0),
    )
    ax_a.fill_between(
        x_grid, y_mid - w_trunk, y_mid + w_trunk,
        color=BLUE_BG, edgecolor=BLUE, linewidth=0.8, zorder=1,
    )

    # Subclone 1 (upper branch, ORANGE)
    mask1 = x_grid >= 4.2
    x1 = x_grid[mask1]
    u1_top = y_mid + 0.15 + 1.70 * np.clip((x1 - 4.2) / 5.2, 0.0, 1.0)
    u1_bot = y_mid + 0.15 + 0.45 * np.clip((x1 - 4.2) / 5.2, 0.0, 1.0)
    ax_a.fill_between(x1, u1_bot, u1_top, color=ORANGE_BG, edgecolor=ORANGE, linewidth=0.8, zorder=2)

    # Subclone 2 (lower branch, GREEN)
    mask2 = x_grid >= 5.0
    x2 = x_grid[mask2]
    u2_top = y_mid - 0.20 - 0.25 * np.clip((x2 - 5.0) / 4.4, 0.0, 1.0)
    u2_bot = y_mid - 0.20 - 1.55 * np.clip((x2 - 5.0) / 4.4, 0.0, 1.0)
    ax_a.fill_between(x2, u2_bot, u2_top, color=GREEN_BG, edgecolor=GREEN, linewidth=0.8, zorder=2)

    # Nested aggressive subclone (RED, inside upper branch)
    mask3 = x_grid >= 6.8
    x3 = x_grid[mask3]
    u3_top = y_mid + 0.95 + 0.75 * np.clip((x3 - 6.8) / 2.6, 0.0, 1.0)
    u3_bot = y_mid + 0.95 + 0.10 * np.clip((x3 - 6.8) / 2.6, 0.0, 1.0)
    ax_a.fill_between(x3, u3_bot, u3_top, color=RED_BG, edgecolor=RED, linewidth=0.9, zorder=3)

    # Origin cell marker
    ax_a.add_patch(Circle((0.7, y_mid), radius=0.22, facecolor=BLUE, edgecolor="white", linewidth=0.8, zorder=4))

    # Driver event markers along timeline
    ax_a.plot(2.2, y_mid, "o", markersize=4.5, color=BLUE, markeredgecolor="white", markeredgewidth=0.6, zorder=5)
    ax_a.plot(4.2, y_mid + 0.15, "o", markersize=4.5, color=ORANGE, markeredgecolor="white", markeredgewidth=0.6, zorder=5)
    ax_a.plot(5.0, y_mid - 0.20, "o", markersize=4.5, color=GREEN, markeredgecolor="white", markeredgewidth=0.6, zorder=5)
    ax_a.plot(6.8, y_mid + 0.95, "o", markersize=4.5, color=RED, markeredgecolor="white", markeredgewidth=0.6, zorder=5)

    # Labels inside / around Panel (a)
    ax_a.text(
        0.35, 7.65,
        "Single cell\nof origin " + _cite(3),
        fontsize=6.4, ha="left", va="center", color="black",
    )
    ax_a.annotate(
        "", xy=(0.7, 5.60), xytext=(1.05, 6.95),
        arrowprops=dict(arrowstyle="->", color=GREY_TXT, lw=0.7),
    )

    ax_a.text(
        3.2, 8.35,
        "Sequential drivers\n(2-8 / tumour " + _cite(29) + ")",
        fontsize=6.4, ha="center", va="center", color=BLUE, fontweight="bold",
    )
    ax_a.annotate(
        "", xy=(2.25, 5.65), xytext=(2.85, 7.60),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.7),
    )

    ax_a.text(9.3, 7.95, "Subclone A", fontsize=6.3, ha="center", va="center", color=RED_TXT, fontweight="bold")
    ax_a.text(7.0, 5.95, "Branch 1", fontsize=6.3, ha="center", va="center", color=ORANGE_TXT)
    ax_a.text(7.5, 4.25, "Branch 2", fontsize=6.3, ha="center", va="center", color=GREEN_TXT)
    ax_a.text(3.3, 5.30, "Clonal\ntrunk", fontsize=6.3, ha="center", va="center", color=BLUE)

    # Bottom summary boxes (grounded in chapter text)
    box_col = FancyBboxPatch(
        (0.25, 0.35), 4.45, 1.95,
        boxstyle="round,pad=0.15,rounding_size=0.2",
        facecolor=GREY_LIGHT, edgecolor=GREY_BAND, linewidth=0.6,
    )
    ax_a.add_patch(box_col)
    ax_a.text(
        2.47, 1.32,
        "Colorectal progression " + _cite(14) + ":\n"
        r"$\mathit{ras}$ mut; chr 5, 17p, 18 del",
        fontsize=6.2, ha="center", va="center", color="black",
    )

    box_pan = FancyBboxPatch(
        (5.05, 0.35), 4.70, 1.95,
        boxstyle="round,pad=0.15,rounding_size=0.2",
        facecolor=GREY_LIGHT, edgecolor=GREY_BAND, linewidth=0.6,
    )
    ax_a.add_patch(box_pan)
    ax_a.text(
        7.40, 1.32,
        "95.1% pan-cancer genomes\nshow subclonal branching " + _cite(83) + "\n(up to 30 drivers in ccRCC " + _cite(86) + ")",
        fontsize=6.1, ha="center", va="center", color="black",
    )

    # Time arrow
    ax_a.add_patch(
        FancyArrowPatch(
            (0.6, 3.05), (9.4, 3.05),
            arrowstyle="-|>,head_length=4,head_width=2.2",
            color=GREY_TXT, linewidth=0.8,
        )
    )
    ax_a.text(5.0, 2.97, "Time / tumour progression", fontsize=6.3, ha="center", va="top", color=GREY_TXT)

    # ------------------------------------------------------------------
    # Panel (b): Neutral power-law vs selected subclonal VAF distribution
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.585, 0.18, 0.365, 0.70))
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)

    f = np.linspace(0.06, 0.56, 300)

    # Illustrative neutral power-law tail (~ 1/f^2) + clonal peak at f = 0.50
    clonal_peak = 0.58 * np.exp(-0.5 * ((f - 0.50) / 0.025) ** 2)
    neutral_tail = 0.0038 / (f ** 2)
    neutral_curve = neutral_tail + clonal_peak

    # Selected subclonal peak around f = 0.25 (>20% fitness advantage)
    subclone_peak = 0.42 * np.exp(-0.5 * ((f - 0.25) / 0.032) ** 2)
    selected_curve = 0.55 * neutral_tail + subclone_peak + clonal_peak

    ax_b.plot(f, neutral_curve, color=BLUE, linewidth=1.3, label="Neutral power law " + _cite(74))
    ax_b.fill_between(f, 0.0, neutral_curve, color=BLUE_BG, alpha=0.35)

    ax_b.plot(f, selected_curve, color=RED, linewidth=1.3, linestyle="--", label="Selected subclone " + _cite(75))

    ax_b.set_xlim(0.05, 0.57)
    ax_b.set_ylim(0.0, 1.32)
    ax_b.set_xlabel("Mutant allele frequency ($f$)", fontsize=7.5, color="black")
    ax_b.set_ylabel("Relative mutation density (illustrative)", fontsize=7.2, color="black")
    ax_b.set_title("Neutral vs selected VAF spectra", fontsize=8.0, fontweight="bold", pad=6, color="black")
    ax_b.tick_params(labelsize=6.8, colors="black")

    # Annotations well inside axes frame
    ax_b.annotate(
        "Neutral $1/f^2$ tail\n(323/904 cancers " + _cite(74) + ")",
        xy=(0.105, 0.36), xytext=(0.19, 0.98),
        fontsize=6.1, color=BLUE, ha="left", va="center",
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=0.7),
    )

    ax_b.annotate(
        "Selected subclone\n(>20% fitness " + _cite(75) + ")",
        xy=(0.265, 0.44), xytext=(0.335, 0.80),
        fontsize=6.1, color=RED_TXT, ha="center", va="center",
        arrowprops=dict(arrowstyle="->", color=RED, lw=0.7),
    )

    ax_b.annotate(
        "Clonal\ntrunk",
        xy=(0.50, 0.60), xytext=(0.47, 0.90),
        fontsize=6.1, color="black", ha="center", va="center",
        arrowprops=dict(arrowstyle="->", color=GREY_TXT, lw=0.7),
    )

    ax_b.legend(
        loc="upper right", frameon=False, fontsize=6.1,
        handlelength=1.6, borderaxespad=0.2,
    )

    # Bottom note under Panel (b) on multi-region sampling
    fig.text(
        0.775, 0.02,
        "Multi-region sampling exposes cryptic subclones\nmissed by one biopsy " + _cite(120),
        fontsize=6.1, ha="center", va="bottom", color=GREY_TXT,
    )

    os.makedirs(outdir, exist_ok=True)
    out_stem = os.path.join(outdir, "fig56_1_multistage_clonal_evolution_heterogeneity")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 56.1.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()