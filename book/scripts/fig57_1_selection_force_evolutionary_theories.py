# fig57_1_selection_force_evolutionary_theories.py
"""Figure 57.1: The declining force of selection and evolutionary theories of ageing.

Schematic and illustrative theoretical curves drawn from Chapter 57 concepts and
cited literature (not raw empirical data).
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
FIG_H = 82.0 * MM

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
    fig.text(0.505, 0.925, "b", fontsize=10, fontweight="bold", va="bottom", color="#111111")

    # ------------------------------------------------------------------
    # Panel (a): Force of selection vs age (illustrative theoretical curves)
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.085, 0.17, 0.39, 0.71))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    age = np.linspace(0.0, 1.0, 250)
    mat_age = 0.25

    # Hamilton's force of selection on survival: constant before maturity, declining after
    s_force = np.where(
        age <= mat_age,
        1.0,
        np.exp(-3.4 * (age - mat_age)),
    )
    # Hamilton's force of selection on fertility: peaks near maturity, then declines
    f_force = np.where(
        age <= mat_age,
        0.72 + 0.16 * (age / mat_age),
        0.88 * np.exp(-4.0 * (age - mat_age)),
    )
    # Alternative mutational parameterisation: indicator increasing with age ref 14
    alt_force = 0.22 + 0.52 * (age ** 1.35)

    ax_a.axvspan(0.0, mat_age, color=GREY_LIGHT, alpha=0.85, zorder=0)
    ax_a.axvline(mat_age, color=GREY_TXT, linestyle="--", linewidth=0.7, zorder=1)

    ax_a.plot(age, s_force, color=BLUE, linewidth=1.7, label="Survival force (Hamilton)")
    ax_a.plot(
        age,
        f_force,
        color=GREEN,
        linewidth=1.5,
        linestyle="-.",
        label="Fertility force (Hamilton)",
    )
    ax_a.plot(
        age,
        alt_force,
        color=ORANGE,
        linewidth=1.5,
        linestyle=":",
        label="Alt. mutational effect " + _cite(14),
    )

    ax_a.text(
        0.125,
        0.08,
        "Pre-\nmaturity",
        fontsize=6.2,
        color=GREY_TXT,
        ha="center",
        va="bottom",
    )
    ax_a.text(
        0.235,
        0.50,
        "Maturity",
        fontsize=6.3,
        color="#222222",
        ha="right",
        va="center",
    )
    ax_a.text(
        0.66,
        0.72,
        "Alt. parameterisation\ncan rise with age " + _cite(14),
        fontsize=6.1,
        color=ORANGE_TXT,
        ha="center",
        va="bottom",
    )
    ax_a.text(
        0.47,
        0.03,
        "Weak selection\nlate in life",
        fontsize=6.1,
        color=BLUE,
        ha="center",
        va="bottom",
    )

    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 1.08)
    ax_a.set_xticks((0.0, 0.25, 0.62, 1.0))
    ax_a.set_xticklabels(("Birth", "Maturity", "Mid-adult", "Old age"), fontsize=6.5)
    ax_a.set_yticks((0.0, 0.5, 1.0))
    ax_a.set_yticklabels(("0", "0.5", "1.0"), fontsize=6.5)
    ax_a.set_xlabel("Relative age (illustrative)", fontsize=7.5, labelpad=3)
    ax_a.set_ylabel("Force of selection (scaled)", fontsize=7.5, labelpad=3)
    ax_a.set_title(
        "Declining selection force " + _cite(14),
        fontsize=8.0,
        pad=6,
        color="#111111",
    )
    ax_a.legend(
        loc="upper right",
        frameon=True,
        facecolor="white",
        edgecolor=GREY_BAND,
        framealpha=0.95,
        fontsize=6.0,
        handlelength=1.6,
        borderpad=0.35,
        labelspacing=0.28,
    )

    # ------------------------------------------------------------------
    # Panel (b): Three evolutionary theories of ageing (schematic)
    # ------------------------------------------------------------------
    ax_b = fig.add_axes((0.525, 0.06, 0.46, 0.84))
    ax_b.set_xlim(0.0, 1.0)
    ax_b.set_ylim(0.0, 1.0)
    ax_b.axis("off")

    ax_b.text(
        0.50,
        1.0,
        "Three evolutionary theories of ageing",
        fontsize=8.0,
        color="#111111",
        ha="center",
        va="top",
    )

    cards = (
        (
            0.66,
            0.24,
            BLUE_BG,
            BLUE,
            "1. Mutation accumulation " + _cite(14),
            "Late-acting deleterious alleles face weak selection\nand persist at mutation-selection balance.",
            "Lower extrinsic mortality -> slower senescence",
        ),
        (
            0.355,
            0.255,
            RED_BG,
            RED_TXT,
            "2. Antagonistic pleiotropy " + _cite(18, 20),
            "Single alleles boost early reproduction or survival\nat the cost of late-life survival or fertility.",
            "Trade-off can uncouple across environments",
        ),
        (
            0.04,
            0.265,
            GREEN_BG,
            GREEN_TXT,
            "3. Disposable soma " + _cite(4, 6, 23),
            "Limited physiological energy splits between\ngrowth/reproduction and somatic repair.",
            "Hazard rates & food supply set optimal repair",
        ),
    )

    for y0, h, bg, accent, title, body, foot in cards:
        box = mpatches.FancyBboxPatch(
            (0.02, y0),
            0.96,
            h,
            boxstyle="round,pad=0.012,rounding_size=0.025",
            facecolor=bg,
            edgecolor=accent,
            linewidth=0.9,
        )
        ax_b.add_patch(box)
        ax_b.text(
            0.05,
            y0 + h - 0.032,
            title,
            fontsize=7.0,
            fontweight="bold",
            color=accent,
            ha="left",
            va="top",
        )
        ax_b.text(
            0.05,
            y0 + h - 0.105,
            body,
            fontsize=6.2,
            color="#222222",
            ha="left",
            va="top",
            linespacing=1.25,
        )
        ax_b.text(
            0.05,
            y0 + 0.022,
            foot,
            fontsize=6.0,
            fontstyle="italic",
            color="#333333",
            ha="left",
            va="bottom",
        )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 57.1.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    out_noext = os.path.join(
        args.out_dir, "fig57_1_selection_force_evolutionary_theories"
    )
    fig = build_figure()
    check_and_save(fig, out_noext)


if __name__ == "__main__":
    main()
