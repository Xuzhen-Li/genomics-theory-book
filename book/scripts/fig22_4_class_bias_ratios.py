"""Figure 22.4: published fractionation bias ratios and later homeologous exchange.

Usage: python -B fig22_4_class_bias_ratios.py OUTDIR
No random numbers.

Panel (a) plots the median bias ratios reported by Garsmeur et al. (2014),
Table 2: longer-to-shorter gene counts of duplicate syntenic segments after
the most recent whole-genome duplication. Class I events are biased; Class II
events are near 1. A vertical line marks a ratio of 1.
Panel (b) is a schematic of later homeologous exchange, which can replace
segments between subgenomes after fractionation has begun (Gaeta et al. 2007;
Lloyd et al. 2018).
"""
import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import bookstyle as bs

# Garsmeur, Schnable, Almeida et al. (2014) Mol Biol Evol 31:448-454, Table 2.
ROWS = [
    ("Banana", 1.06, "II"),
    ("Soybean", 1.03, "II"),
    ("Poplar", 1.05, "II"),
    ("Arabidopsis", 1.17, "I"),
    ("Medicago", 1.23, "I"),
    ("Sorghum", 1.24, "I"),
    ("Maize", 1.46, "I"),
    ("Brassica", 1.47, "I"),
]


def segment(ax, x, y, w, h, color):
    ax.add_patch(Rectangle(
        (x, y), w, h, fc=color, ec="#333333", lw=0.6,
        transform=ax.transAxes, zorder=2,
    ))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    fig = plt.figure(figsize=(176 * bs.MM, 88 * bs.MM))
    ax_a = fig.add_axes([0.18, 0.16, 0.36, 0.74])
    ax_b = fig.add_axes([0.60, 0.10, 0.37, 0.80])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    labels = [r[0] for r in ROWS]
    values = [r[1] for r in ROWS]
    colors = [bs.GREY_TXT if r[2] == "II" else bs.BLUE for r in ROWS]
    y = list(range(len(ROWS)))
    ax_a.barh(y, values, color=colors, height=0.68, zorder=2)
    ax_a.axvline(1.0, color="#333333", lw=0.8, ls="--", zorder=3)
    ax_a.set_yticks(y)
    ax_a.set_yticklabels(labels)
    ax_a.set_xlim(0.95, 1.68)
    ax_a.set_xlabel("Bias ratio of duplicate segments")
    ax_a.set_xticks([1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6])
    for yi, val in zip(y, values):
        ax_a.text(val + 0.012, yi, "%.2f" % val, va="center", ha="left",
                  fontsize=7, color="#000000")
    ax_a.plot([], [], color=bs.BLUE, lw=6, label="Class I, biased")
    ax_a.plot([], [], color=bs.GREY_TXT, lw=6, label="Class II, unbiased")
    ax_a.legend(frameon=False, loc="lower right", fontsize=7, handlelength=1.4)
    print("Figure 22.4 bias ratios")
    for name, val, cls in ROWS:
        print("  %s class %s ratio %.2f" % (name, cls, val))

    ax_b.text(0.00, 0.98, "After biased fractionation", fontsize=8,
              fontweight="bold", va="top", transform=ax_b.transAxes)
    ax_b.text(0.00, 0.84, "Dom", fontsize=7, va="center", transform=ax_b.transAxes)
    ax_b.text(0.00, 0.72, "Rec", fontsize=7, va="center", transform=ax_b.transAxes)
    segment(ax_b, 0.14, 0.80, 0.24, 0.08, bs.BLUE_BG)
    segment(ax_b, 0.38, 0.80, 0.24, 0.08, bs.BLUE_BG)
    segment(ax_b, 0.62, 0.80, 0.24, 0.08, bs.BLUE_BG)
    segment(ax_b, 0.14, 0.68, 0.24, 0.08, bs.RED_BG)
    segment(ax_b, 0.38, 0.68, 0.24, 0.08, "#FFFFFF")
    segment(ax_b, 0.62, 0.68, 0.24, 0.08, bs.RED_BG)
    ax_b.text(0.50, 0.72, "lost", ha="center", va="center", fontsize=7,
              transform=ax_b.transAxes, zorder=3)

    ax_b.annotate("", xy=(0.50, 0.60), xytext=(0.50, 0.66),
                  xycoords=ax_b.transAxes, textcoords=ax_b.transAxes,
                  arrowprops=dict(arrowstyle="-|>", lw=0.9, color="#333333"))
    ax_b.text(0.00, 0.56, "Homeologous exchange", fontsize=8,
              fontweight="bold", va="top", transform=ax_b.transAxes)
    ax_b.text(0.00, 0.42, "Dom", fontsize=7, va="center", transform=ax_b.transAxes)
    ax_b.text(0.00, 0.30, "Rec", fontsize=7, va="center", transform=ax_b.transAxes)
    segment(ax_b, 0.14, 0.38, 0.24, 0.08, bs.BLUE_BG)
    segment(ax_b, 0.38, 0.38, 0.24, 0.08, bs.RED_BG)
    segment(ax_b, 0.62, 0.38, 0.24, 0.08, bs.BLUE_BG)
    segment(ax_b, 0.14, 0.26, 0.24, 0.08, bs.RED_BG)
    segment(ax_b, 0.38, 0.26, 0.24, 0.08, bs.BLUE_BG)
    segment(ax_b, 0.62, 0.26, 0.24, 0.08, bs.RED_BG)
    ax_b.text(0.50, 0.16, "A swapped block keeps its genes\nand changes subgenome assignment",
              ha="center", va="center", fontsize=7, transform=ax_b.transAxes)

    ax_a.text(-0.28, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.08, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    bs.save(fig, os.path.join(out, "fig22_4_class_bias_ratios"))


if __name__ == "__main__":
    main()
