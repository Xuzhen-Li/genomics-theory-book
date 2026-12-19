"""Figure 22.3: TE methylation spillover and dosage-balance retention.

Usage: python -B fig22_3_te_methylation_dosage.py OUTDIR
No random numbers.

Panel (a) is a schematic of the TE-methylation model of subgenome dominance.
A recessive homeolog with a nearby methylated TE is drawn with lower
expression than the dominant homeolog, following Hollister and Gaut (2009),
Freeling et al. (2012) and Woodhouse et al. (2014).
Panel (b) is a schematic of dosage-balance retention: connected,
dose-sensitive pairs stay on both subgenomes, while many other pairs lose
the recessive copy (Thomas et al. 2006; Freeling 2009).
"""
import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
import bookstyle as bs


def gene_box(ax, x, y, w, h, fc, label):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.012",
        fc=fc, ec="#333333", lw=0.7, transform=ax.transAxes, zorder=2,
    ))
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center",
            fontsize=7.5, color="#000000", transform=ax.transAxes, zorder=3)


def te_box(ax, x, y, w, h, methylated):
    fc = "#F6DEDE" if methylated else "#F0F0F0"
    ax.add_patch(Rectangle(
        (x, y), w, h, fc=fc, ec="#333333", lw=0.6,
        transform=ax.transAxes, zorder=2,
    ))
    ax.text(x + w / 2, y + h / 2, "TE", ha="center", va="center",
            fontsize=7, color="#000000", transform=ax.transAxes, zorder=3)
    if methylated:
        ax.plot([x + 0.012, x + w - 0.012], [y - 0.018, y - 0.018],
                color=bs.RED, lw=1.4, transform=ax.transAxes, solid_capstyle="butt",
                zorder=3)
        ax.text(x + w / 2, y - 0.028, "CHH", ha="center", va="top",
                fontsize=7, color=bs.RED, transform=ax.transAxes, zorder=3)


def expr_bar(ax, x, y, w, h, frac, color):
    ax.add_patch(Rectangle((x, y), w, h, fc="#FFFFFF", ec="#333333", lw=0.6,
                           transform=ax.transAxes, zorder=2))
    ax.add_patch(Rectangle((x, y), w * frac, h, fc=color, ec="none",
                           transform=ax.transAxes, zorder=3))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    fig = plt.figure(figsize=(176 * bs.MM, 92 * bs.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.text(0.02, 0.96, "a", fontsize=10, fontweight="bold", va="top")
    ax.text(0.52, 0.96, "b", fontsize=10, fontweight="bold", va="top")

    # Panel a backgrounds
    ax.add_patch(FancyBboxPatch(
        (0.04, 0.52), 0.44, 0.38, boxstyle="round,pad=0.006,rounding_size=0.012",
        fc=bs.BLUE_BG, ec="#333333", lw=0.6, transform=ax.transAxes, zorder=1,
    ))
    ax.add_patch(FancyBboxPatch(
        (0.04, 0.08), 0.44, 0.38, boxstyle="round,pad=0.006,rounding_size=0.012",
        fc=bs.RED_BG, ec="#333333", lw=0.6, transform=ax.transAxes, zorder=1,
    ))
    ax.text(0.06, 0.86, "Dominant homeolog", fontsize=8, fontweight="bold",
            va="top", transform=ax.transAxes)
    ax.text(0.06, 0.42, "Recessive homeolog", fontsize=8, fontweight="bold",
            va="top", transform=ax.transAxes)

    gene_box(ax, 0.22, 0.70, 0.12, 0.08, "#FFFFFF", "gene")
    te_box(ax, 0.08, 0.70, 0.08, 0.08, methylated=False)
    ax.text(0.36, 0.74, "few nearby TEs", fontsize=7, va="center",
            transform=ax.transAxes)
    ax.text(0.06, 0.62, "Expression", fontsize=7, va="center",
            transform=ax.transAxes)
    expr_bar(ax, 0.18, 0.60, 0.24, 0.035, 0.92, bs.BLUE)
    ax.text(0.43, 0.617, "high", fontsize=7, va="center", transform=ax.transAxes)

    gene_box(ax, 0.22, 0.26, 0.12, 0.08, "#FFFFFF", "gene")
    te_box(ax, 0.08, 0.26, 0.08, 0.08, methylated=True)
    ax.add_patch(FancyArrowPatch(
        (0.16, 0.30), (0.22, 0.30), arrowstyle="-|>", mutation_scale=8,
        lw=0.8, color="#333333", transform=ax.transAxes, zorder=3,
    ))
    ax.text(0.36, 0.30, "RdDM spillover", fontsize=7, va="center",
            transform=ax.transAxes)
    ax.text(0.06, 0.18, "Expression", fontsize=7, va="center",
            transform=ax.transAxes)
    expr_bar(ax, 0.18, 0.16, 0.24, 0.035, 0.38, bs.ORANGE)
    ax.text(0.43, 0.177, "low", fontsize=7, va="center", transform=ax.transAxes)

    # Panel b
    ax.add_patch(FancyBboxPatch(
        (0.52, 0.52), 0.44, 0.38, boxstyle="round,pad=0.006,rounding_size=0.012",
        fc="#FFFFFF", ec="#333333", lw=0.6, transform=ax.transAxes, zorder=1,
    ))
    ax.add_patch(FancyBboxPatch(
        (0.52, 0.08), 0.44, 0.38, boxstyle="round,pad=0.006,rounding_size=0.012",
        fc="#FFFFFF", ec="#333333", lw=0.6, transform=ax.transAxes, zorder=1,
    ))
    ax.text(0.54, 0.86, "Dose-sensitive pair", fontsize=8, fontweight="bold",
            va="top", transform=ax.transAxes)
    ax.text(0.54, 0.42, "Other pair after biased loss", fontsize=8,
            fontweight="bold", va="top", transform=ax.transAxes)

    gene_box(ax, 0.58, 0.68, 0.14, 0.08, bs.BLUE_BG, "dominant")
    gene_box(ax, 0.76, 0.68, 0.14, 0.08, bs.RED_BG, "recessive")
    ax.annotate("", xy=(0.76, 0.72), xytext=(0.72, 0.72),
                xycoords=ax.transAxes, textcoords=ax.transAxes,
                arrowprops=dict(arrowstyle="-", lw=0.8, color="#333333"))
    ax.text(0.74, 0.60, "both copies kept", fontsize=7, ha="center",
            transform=ax.transAxes)

    gene_box(ax, 0.58, 0.24, 0.14, 0.08, bs.BLUE_BG, "dominant")
    ax.add_patch(FancyBboxPatch(
        (0.76, 0.24), 0.14, 0.08, boxstyle="round,pad=0.004,rounding_size=0.012",
        fc="#FFFFFF", ec="#999999", lw=0.7, ls="--",
        transform=ax.transAxes, zorder=2,
    ))
    ax.text(0.83, 0.28, "lost", ha="center", va="center", fontsize=7.5,
            color="#6B6B6B", transform=ax.transAxes, zorder=3)
    ax.text(0.74, 0.16, "recessive copy removed", fontsize=7, ha="center",
            transform=ax.transAxes)

    print("Figure 22.3 schematic: TE methylation and dosage-balance retention")
    bs.save(fig, os.path.join(out, "fig22_3_te_methylation_dosage"))


if __name__ == "__main__":
    main()
