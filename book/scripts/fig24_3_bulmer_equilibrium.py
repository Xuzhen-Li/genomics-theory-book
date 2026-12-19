"""Figure 24.3: Bulmer equilibrium frequency of a preferred synonymous codon.

Usage: python -B fig24_3_bulmer_equilibrium.py OUTDIR
No random numbers.

Panel (a) plots the haploid equilibrium given by Bulmer (1991) for the
low-mutation limit, P = v exp(2 Ne s) / (v exp(2 Ne s) + u), against the
scaled selection coefficient 2 Ne s. Curves are drawn for mutation bias
u/v = 1, 2 and 4, where u is the mutation rate from the preferred codon
to the unpreferred codon and v is the reverse rate. At 2 Ne s = 0 the
curves meet the mutational expectation v / (u + v).
Panel (b) records the haploid scaling 2 Ne s and the diploid
semi-dominant replacement of that product by 4 Ne s.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import bookstyle as bs


def note_box(ax, x, y, w, h, title, body, fc):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
        fc=fc, ec="#333333", lw=0.6, transform=ax.transAxes, zorder=2,
    ))
    ax.text(x + 0.018, y + h - 0.028, title, ha="left", va="top",
            fontsize=8, fontweight="bold", color="#000000",
            transform=ax.transAxes, zorder=3)
    ax.text(x + 0.018, y + h - 0.078, body, ha="left", va="top",
            fontsize=7, color="#000000", transform=ax.transAxes,
            linespacing=1.35, zorder=3)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    s2 = np.linspace(-2.0, 8.0, 501)
    ratios = (
        (1.0, bs.BLUE, "-", r"$u/v = 1$"),
        (2.0, bs.ORANGE, "--", r"$u/v = 2$"),
        (4.0, bs.RED, ":", r"$u/v = 4$"),
    )

    fig = plt.figure(figsize=(176 * bs.MM, 82 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.16, 0.46, 0.72])
    ax_b = fig.add_axes([0.60, 0.08, 0.37, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    print("Figure 24.3a Bulmer equilibrium")
    for ratio, col, ls, lab in ratios:
        # P = 1 / (1 + (u/v) exp(-2 Ne s))
        pref = 1.0 / (1.0 + ratio * np.exp(-s2))
        ax_a.plot(s2, pref, color=col, lw=1.5, ls=ls, label=lab)
        floor = 1.0 / (1.0 + ratio)
        print("  u/v=%.0f  P(2Ne s=0)=%.3f  P(2Ne s=4)=%.3f  P(2Ne s=8)=%.3f"
              % (ratio, floor, 1.0 / (1.0 + ratio * np.exp(-4.0)),
                 1.0 / (1.0 + ratio * np.exp(-8.0))))

    ax_a.axvline(0.0, color="#333333", lw=0.7, ls="--", zorder=1)
    ax_a.set_xlim(-2.0, 8.0)
    ax_a.set_ylim(0.0, 1.02)
    ax_a.set_xticks([-2, 0, 2, 4, 6, 8])
    ax_a.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_a.set_xlabel(r"Scaled selection $2 N_e s$")
    ax_a.set_ylabel("Frequency of preferred codon")
    ax_a.legend(frameon=False, loc="lower right", fontsize=7, handlelength=2.4)
    ax_a.text(0.35, 0.10, r"$2 N_e s = 0$", fontsize=7, color="#333333",
              ha="left", va="bottom")

    note_box(
        ax_b, 0.02, 0.68, 0.96, 0.30,
        "Haploid equilibrium",
        r"$P = v\,e^{2 N_e s}/(v\,e^{2 N_e s}+u)$" + "\n"
        "u: preferred to unpreferred\n"
        "v: reverse mutation rate",
        bs.BLUE_BG,
    )
    note_box(
        ax_b, 0.02, 0.35, 0.96, 0.28,
        "Diploid replacement",
        "Semi-dominant selection uses\n"
        r"$4 N_e s$ in place of $2 N_e s$",
        bs.RED_BG,
    )
    note_box(
        ax_b, 0.02, 0.02, 0.96, 0.28,
        "What sets the floor",
        "When selection is absent,\n"
        r"$P = v/(u+v)$, set by mutation",
        bs.GREY_LIGHT,
    )

    ax_a.text(-0.16, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.06, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    bs.save(fig, os.path.join(out, "fig24_3_bulmer_equilibrium"))


if __name__ == "__main__":
    main()
