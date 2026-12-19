"""Figure 11.4: Hill-Robertson interference and the cost of sex.

Usage: python -B fig11_4_hill_robertson_cost_of_sex.py OUTDIR

Panel (a) plots Barton's (1995) approximation for the reduction in fixation
probability of a weakly favoured allele caused by linked deleterious mutations,
P/P0 = exp(-2U/R), against map length R for three genomic deleterious rates U.
Panel (b) is a schematic of the twofold cost of sex against mutational and
ecological benefits. The schematic uses published qualitative predictions,
not a fitted empirical dataset.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()

    R = np.linspace(0.05, 2.0, 200)
    fig = plt.figure(figsize=(176 * bs.MM, 80 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.40, 0.70])
    ax_b = fig.add_axes([0.52, 0.08, 0.46, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])

    for U, col, ls in [(0.1, bs.BLUE, "-"), (0.5, bs.ORANGE, "--"), (1.0, bs.RED, "-")]:
        rel = np.exp(-2.0 * U / R)
        ax_a.plot(R, rel, color=col, ls=ls, lw=1.3, label="U = %.1f" % U)
        print("U=%.1f relative fixation at R=0.1: %.3f; at R=1.0: %.3f" % (
            U, float(np.exp(-2.0 * U / 0.1)), float(np.exp(-2.0 * U / 1.0))))
    ax_a.set_xlabel("Map length R (morgans)")
    ax_a.set_ylabel("Relative fixation probability")
    ax_a.set_title("Linked deleterious mutations, exp(-2U/R)")
    ax_a.set_xlim(0.05, 2.0)
    ax_a.set_ylim(0, 1.05)
    ax_a.legend(frameon=False, loc="lower right")

    bs.panel(
        ax_b, 0.04, 0.68, 0.92, 0.28,
        "Twofold cost of sex",
        "An asexual female that skips sons can\ndouble if all else is equal.",
        fc=bs.RED_BG,
    )
    bs.panel(
        ax_b, 0.04, 0.36, 0.92, 0.28,
        "Mutational benefits",
        "Synergistic epistasis with U > 1, and\nHill-Robertson interference that grows with N.",
        fc=bs.BLUE_BG,
    )
    bs.panel(
        ax_b, 0.04, 0.04, 0.92, 0.28,
        "Ecological benefits",
        "Red Queen: parasites favour rare genotypes.\nTangled Bank: sibs compete in one niche.",
        fc="#EDF8F4",
    )
    ax_a.text(-0.18, 1.05, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(0.00, 0.98, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    bs.save(fig, os.path.join(out, "fig11_4_hill_robertson_cost_of_sex"))


if __name__ == "__main__":
    main()
