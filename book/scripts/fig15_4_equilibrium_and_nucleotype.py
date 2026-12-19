"""Figure 15.4: mutational equilibrium and the nucleotype constraint.

Usage: python -B fig15_4_equilibrium_and_nucleotype.py OUTDIR
No random numbers.

Panel (a) is a schematic of Petrov's mutational-equilibrium argument.
Total DNA gain from large insertions is drawn as a quarter-power of
genome size, and total DNA loss from small deletions is drawn as a
linear function of genome size. The axes are arbitrary; the curves are
not fitted to a species.
Panel (b) is a schematic of the nucleotype path from genome size to a
lower bound on cell size and an upper bound on area-based photosynthesis.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import bookstyle as bs


def arrow(ax, p, q):
    ax.add_patch(FancyArrowPatch(
        p, q, arrowstyle="-|>", mutation_scale=9, color="#333333",
        lw=0.9, shrinkA=0, shrinkB=0, zorder=4,
    ))


def box(ax, x, y, w, h, text, fc):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.02",
        fc=fc, ec="#333333", lw=0.6, transform=ax.transAxes, zorder=3,
    ))
    ax.text(
        x + w / 2, y + h / 2, text, ha="center", va="center",
        fontsize=7, color="#111111", transform=ax.transAxes, zorder=5,
        linespacing=1.25,
    )


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    fig = plt.figure(figsize=(176 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.56, 0.08, 0.42, 0.84])

    g = np.linspace(0.15, 1.0, 300)
    # Scale both curves so they cross at G = 0.55, inside the drawn range.
    g_star = 0.55
    gain = (g / g_star) ** 0.25
    loss = g / g_star
    ax_a.plot(g, gain, color=bs.ORANGE, lw=1.5, label="DNA gain, insertions")
    ax_a.plot(g, loss, color=bs.BLUE, lw=1.5, label="DNA loss, small deletions")
    # Stop the reference line below the legend so it does not cross the legend text.
    ax_a.plot([g_star, g_star], [0.0, 1.08], color="#333333", lw=0.8, ls="--", zorder=1)
    ax_a.plot([g_star], [1.0], "o", color="#333333", ms=5.0, zorder=4)
    ax_a.set_xlim(0.12, 1.05)
    ax_a.set_ylim(0.0, 2.05)
    ax_a.set_xticks([0.2, 0.4, 0.6, 0.8, 1.0])
    ax_a.set_yticks([0.0, 0.5, 1.0, 1.5, 2.0])
    ax_a.minorticks_off()
    ax_a.set_xlabel("Genome size (arbitrary units)")
    ax_a.set_ylabel("Rate of DNA gain or loss")
    ax_a.legend(frameon=False, loc="upper left", fontsize=7, handlelength=2.2, borderaxespad=0.35)
    ax_a.text(g_star + 0.03, 0.12, "equilibrium", fontsize=7, color="#333333", ha="left")
    print("Figure 15.4a equilibrium at G=%.2f, gain=loss=1" % g_star)

    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)
    ax_b.axis("off")
    box(ax_b, 0.18, 0.78, 0.64, 0.14, "Genome size\nsets a lower bound on cell size", bs.BLUE_BG)
    box(ax_b, 0.18, 0.52, 0.64, 0.14, "Smaller genomes allow\nsmaller guard cells", bs.GREY_LIGHT)
    box(ax_b, 0.18, 0.26, 0.64, 0.14, "Denser stomata and veins\nraise gas-exchange capacity", "#DDF2EC")
    box(ax_b, 0.18, 0.02, 0.64, 0.14, "Upper limit of area-based\nphotosynthesis can rise", bs.RED_BG)
    # FancyBboxPatch pad=0.012 expands each box outward. Start each arrow just
    # below the padded bottom of the upper box and end at the padded top of the lower box.
    arrow(ax_b, (0.50, 0.765), (0.50, 0.672))
    arrow(ax_b, (0.50, 0.505), (0.50, 0.412))
    arrow(ax_b, (0.50, 0.245), (0.50, 0.172))
    print("Figure 15.4b nucleotype path drawn")

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.04, 1.02, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    bs.save(fig, os.path.join(out, "fig15_4_equilibrium_and_nucleotype"))


if __name__ == "__main__":
    main()
