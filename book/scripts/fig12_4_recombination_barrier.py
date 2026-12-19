"""Figure 12.4: recombination and the retention of introgressed ancestry.

Usage: python -B fig12_4_recombination_barrier.py OUTDIR
No random numbers.

Panel (a) is a schematic curve: retained ancestry from the minor parent
rises with local recombination rate. The curve is illustrative, not a fit
to a published table. The direction follows Schumer et al. (2018) and
Edelman et al. (2019).
Panel (b) states the linked-selection interpretation of that pattern.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import bookstyle as bs


def arrow(ax, p, q):
    ax.add_patch(FancyArrowPatch(
        p, q, arrowstyle="-|>", mutation_scale=8, color="#333333",
        lw=0.8, shrinkA=0, shrinkB=0, zorder=4,
        transform=ax.transAxes,
    ))


def box(ax, x, y, w, h, text, fc):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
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

    fig = plt.figure(figsize=(180 * bs.MM, 92 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.56, 0.06, 0.42, 0.86])

    # Smooth schematic rise, held away from the axes so the label clears the curve.
    r = np.linspace(0.0, 1.0, 200)
    ancestry = 0.18 + 0.62 * (1.0 - np.exp(-2.4 * r)) / (1.0 - np.exp(-2.4))
    ax_a.plot(r, ancestry, color=bs.BLUE, lw=1.6, zorder=3)
    ax_a.set_xlim(-0.03, 1.03)
    ax_a.set_ylim(0.0, 1.05)
    ax_a.set_xticks([0.0, 0.5, 1.0])
    ax_a.set_xticklabels(["low", "intermediate", "high"])
    ax_a.set_yticks([0.25, 0.50, 0.75, 1.0])
    ax_a.minorticks_off()
    ax_a.set_xlabel("Local recombination rate")
    ax_a.set_ylabel("Retained minor-parent ancestry")
    ax_a.text(0.04, 0.96, "schematic", transform=ax_a.transAxes,
              ha="left", va="top", fontsize=7, color="#333333")
    print("Figure 12.4a schematic ancestry range %.3f to %.3f" % (ancestry[0], ancestry[-1]))

    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.axis("off")
    box(ax_b, 0.08, 0.74, 0.84, 0.18,
        "Foreign alleles enter a hybrid genome", bs.BLUE_BG)
    box(ax_b, 0.08, 0.46, 0.84, 0.18,
        "Low recombination keeps them linked\nto deleterious alleles", bs.RED_BG)
    box(ax_b, 0.08, 0.18, 0.84, 0.18,
        "High recombination uncouples them,\nso more ancestry is retained", "#DDF2EC")
    arrow(ax_b, (0.50, 0.725), (0.50, 0.655))
    arrow(ax_b, (0.50, 0.445), (0.50, 0.375))
    ax_b.text(
        0.50, 0.07,
        "Introgressed loci are underrepresented\nin low-recombination regions",
        ha="center", va="center", fontsize=7, color="#111111",
        transform=ax_b.transAxes, linespacing=1.25,
    )

    ax_a.text(-0.20, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.02, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    bs.save(fig, os.path.join(out, "fig12_4_recombination_barrier"))


if __name__ == "__main__":
    main()
