"""Figure 62.2 (v2): Dynamics of a CRISPR-Cas9 gene drive in caged Anopheles gambiae populations.

Schematic and illustrative curves drawn for this book from chapter concepts and
cited literature (refs 4, 41, 42); not raw empirical time-series data.
"""

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


MM = 1.0 / 25.4
BLUE = "#1F72AE"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
GREY_TXT = "#555555"
GREY_BAND = "#BFBFBF"
GREY_DARK = "#222222"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return chr(91) + ", ".join(str(n) for n in nums) + chr(93)


def _rel_lum(hex_or_rgb):
    r, g, b = to_rgb(hex_or_rgb)
    vals = []
    for c in (r, g, b):
        if c <= 0.03928:
            vals.append(c / 12.92)
        else:
            vals.append(((c + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = vals
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _contrast_ratio(fg, bg):
    l1 = _rel_lum(fg)
    l2 = _rel_lum(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()

    for txt in fig.findobj(match=matplotlib.text.Text):
        if not txt.get_visible():
            continue
        s = txt.get_text().strip()
        if not s:
            continue
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            raise ValueError(f"Font size {fs:.2f} < 6.0 for text: {s!r}")

        fg = txt.get_color()
        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            if fc is not None:
                r, g, b, a = fc
                if a > 0.5:
                    bg = (r, g, b)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            raise ValueError(f"Low contrast {cr:.2f} for text {s!r} ({fg} on {bg})")

        bb = txt.get_window_extent(renderer=renderer)
        if bb.x0 < 2 or bb.y0 < 2 or bb.x1 > fig_w - 2 or bb.y1 > fig_h - 2:
            raise ValueError(
                f"Text out of figure bounds ({bb.x0:.1f},{bb.y0:.1f},{bb.x1:.1f},{bb.y1:.1f}) "
                f"in ({fig_w:.1f},{fig_h:.1f}): {s!r}"
            )

    fig.savefig(path_noext + ".png", dpi=300, bbox_inches="tight", pad_inches=0.15)
    fig.savefig(path_noext + ".svg", bbox_inches="tight", pad_inches=0.15)


def build_figure():
    plt.rcParams.update(
        {
            "font.family": ("Liberation Sans", "DejaVu Sans"),
            "font.size": 7.0,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
            "axes.linewidth": 0.5,
            "axes.grid": False,
        }
    )

    fig = plt.figure(figsize=(160 * MM, 86 * MM), facecolor="white")

    fig.text(0.015, 0.93, "a", fontsize=10, fontweight="bold", va="bottom", color=GREY_DARK)
    fig.text(0.495, 0.93, "b", fontsize=10, fontweight="bold", va="bottom", color=GREY_DARK)

    # Panel (a): Germline homing conversion schematic
    ax_a = fig.add_axes((0.025, 0.05, 0.445, 0.86))
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 10.0)
    ax_a.axis("off")

    ax_a.text(
        5.0,
        9.65,
        f"Germline homing conversion {_cite(4)}",
        ha="center",
        va="top",
        fontsize=8.0,
        fontweight="bold",
        color=GREY_DARK,
    )

    # Heterozygote box
    ax_a.text(5.0, 8.75, "Heterozygous germline cell", ha="center", va="center", fontsize=6.8, fontweight="bold", color=GREY_DARK)
    # Drive chromosome
    ax_a.plot((1.0, 9.0), (8.05, 8.05), color=GREY_DARK, lw=2.0, zorder=1)
    drv1 = FancyBboxPatch((3.0, 7.72), 4.0, 0.66, boxstyle="round,pad=0.05,rounding_size=0.15", facecolor=BLUE_BG, edgecolor=BLUE, linewidth=1.1, zorder=2)
    ax_a.add_patch(drv1)
    ax_a.text(5.0, 8.05, "Drive (Cas9 + gRNA)", ha="center", va="center", fontsize=6.2, fontweight="bold", color=BLUE, zorder=3)

    # Wild-type chromosome
    ax_a.plot((1.0, 9.0), (6.95, 6.95), color=GREY_DARK, lw=2.0, zorder=1)
    wt1 = FancyBboxPatch((3.5, 6.62), 3.0, 0.66, boxstyle="round,pad=0.05,rounding_size=0.15", facecolor=GREY_BG, edgecolor=GREY_TXT, linewidth=0.8, zorder=2)
    ax_a.add_patch(wt1)
    ax_a.text(5.0, 6.95, "Wild-type target", ha="center", va="center", fontsize=6.2, color=GREY_DARK, zorder=3)

    # Arrow for cleavage & HDR copying
    arrow = FancyArrowPatch((5.0, 6.45), (5.0, 5.15), arrowstyle="-|>", mutation_scale=11, color=RED, lw=1.3, zorder=3)
    ax_a.add_patch(arrow)
    ax_a.text(5.35, 5.80, "Cas9 cleaves WT;\nHDR copies drive", ha="left", va="center", fontsize=6.2, color=RED_TXT, linespacing=1.25)

    # Converted homozygote
    ax_a.text(5.0, 4.70, "Converted homozygote", ha="center", va="center", fontsize=6.8, fontweight="bold", color=BLUE)
    for y_chr in (4.00, 3.05):
        ax_a.plot((1.0, 9.0), (y_chr, y_chr), color=GREY_DARK, lw=2.0, zorder=1)
        drv_c = FancyBboxPatch((3.0, y_chr - 0.33), 4.0, 0.66, boxstyle="round,pad=0.05,rounding_size=0.15", facecolor=BLUE_BG, edgecolor=BLUE, linewidth=1.1, zorder=2)
        ax_a.add_patch(drv_c)
        ax_a.text(5.0, y_chr, "Drive (Cas9 + gRNA)", ha="center", va="center", fontsize=6.2, fontweight="bold", color=BLUE, zorder=3)

    # Transmission rate summary box
    rate_box = FancyBboxPatch(
        (0.4, 0.35),
        9.2,
        2.05,
        boxstyle="round,pad=0.14,rounding_size=0.25",
        facecolor=BLUE_BG,
        edgecolor=BLUE,
        linewidth=0.8,
        zorder=2,
    )
    ax_a.add_patch(rate_box)
    ax_a.text(
        5.0,
        1.78,
        "Super-Mendelian transmission (vs. 50% Mendelian)",
        ha="center",
        va="center",
        fontsize=6.4,
        fontweight="bold",
        color=BLUE,
    )
    ax_a.text(
        5.0,
        0.95,
        f"91.4–99.6% at 3 female-sterility loci\nin $\\it{{Anopheles\\ gambiae}}$ {_cite(4)}",
        ha="center",
        va="center",
        fontsize=6.2,
        color=GREY_DARK,
        linespacing=1.3,
    )

    # Panel (b): Illustrative cage dynamics of doublesex drive
    # Lowered top edge to leave generous room for separated title + legend
    ax_b = fig.add_axes((0.565, 0.15, 0.405, 0.58))
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)

    gens = np.linspace(0.0, 12.0, 240)
    # Illustrative logistic spread reaching ~100% in generations 7-11
    prevalence = 100.0 / (1.0 + np.exp(-0.95 * (gens - 4.5)))
    # Illustrative population collapse following high prevalence
    rel_pop = 100.0 / (1.0 + np.exp(1.15 * (gens - 8.2)))

    # Shaded 7-11 generation window
    ax_b.axvspan(7.0, 11.0, color=BLUE_BG, alpha=0.65, zorder=0)
    ax_b.text(
        9.0,
        103.0,
        f"7–11 gen. {_cite(42)}",
        ha="center",
        va="bottom",
        fontsize=6.2,
        fontweight="bold",
        color=BLUE,
    )

    ax_b.plot(gens, prevalence, color=BLUE, lw=1.8, label="Drive prevalence (illustrative)", zorder=3)
    ax_b.plot(gens, rel_pop, color=RED, lw=1.8, ls="--", label="Relative pop. size (illustrative)", zorder=3)

    ax_b.set_xlim(0.0, 12.0)
    ax_b.set_ylim(0.0, 114.0)
    ax_b.set_xticks((0, 2, 4, 6, 8, 10, 12))
    ax_b.set_yticks((0, 25, 50, 75, 100))
    ax_b.set_xlabel("Generation (small cages)", fontsize=7.5, color=GREY_DARK)
    ax_b.set_ylabel("Prevalence / pop. (%)", fontsize=7.5, color=GREY_DARK)
    ax_b.tick_params(labelsize=6.8, colors=GREY_DARK)

    # Title with generous pad above legend
    ax_b.set_title(
        f"$\\it{{doublesex}}$ drive dynamics (illustrative) {_cite(41, 42)}",
        fontsize=7.8,
        fontweight="bold",
        color=GREY_DARK,
        pad=28,
    )

    # Legend cleanly below the title with ample vertical gap
    ax_b.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        ncol=2,
        frameon=False,
        fontsize=6.0,
        handlelength=1.5,
        columnspacing=0.8,
        borderaxespad=0.0,
    )

    # Concise annotation inside empty lower-left space
    ax_b.text(
        0.4,
        62.0,
        f"Large indoor cages:\nfull suppression <1 yr,\nno resistance {_cite(41)}",
        ha="left",
        va="bottom",
        fontsize=6.0,
        color=GREY_DARK,
        linespacing=1.25,
        bbox=dict(boxstyle="round,pad=0.25", facecolor=GREY_BG, edgecolor="#CCCCCC", lw=0.6),
    )

    return fig


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 62.2 (v2).")
    parser.add_argument("outdir", nargs="?", default=".", help="Output directory.")
    args = parser.parse_args()
    os.makedirs(args.outdir, exist_ok=True)
    fig = build_figure()
    out_stem = os.path.join(args.outdir, "fig62_2_anopheles_gene_drive_dynamics")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()