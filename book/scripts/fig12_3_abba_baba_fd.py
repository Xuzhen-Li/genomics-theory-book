"""Figure 12.3: ABBA-BABA site patterns, Patterson's D, and the fd statistic.

Usage: python -B fig12_3_abba_baba_fd.py OUTDIR
No random numbers.

Panel (a) draws the four-taxon tree ((P1, P2), P3), O and the two
discordant site patterns. Panel (b) states why windowed D is a poor
locator of introgressed loci and how fd changes the denominator
(Martin, Davey and Jiggins 2015).
"""
import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle
import bookstyle as bs


def arrow(ax, p, q):
    ax.add_patch(FancyArrowPatch(
        p, q, arrowstyle="-|>", mutation_scale=8, color="#333333",
        lw=0.8, shrinkA=0, shrinkB=0, zorder=4,
        transform=ax.transAxes,
    ))


def box(ax, x, y, w, h, text, fc, size=7):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
        fc=fc, ec="#333333", lw=0.6, transform=ax.transAxes, zorder=3,
    ))
    ax.text(
        x + w / 2, y + h / 2, text, ha="center", va="center",
        fontsize=size, color="#111111", transform=ax.transAxes, zorder=5,
        linespacing=1.25,
    )


def allele(ax, x, y, letter, derived):
    fc = bs.ORANGE if derived else "#FFFFFF"
    tc = "#111111"
    ax.add_patch(Circle(
        (x, y), 0.028, fc=fc, ec="#333333", lw=0.6,
        transform=ax.transAxes, zorder=4,
    ))
    ax.text(x, y, letter, ha="center", va="center", fontsize=7,
            color=tc, transform=ax.transAxes, zorder=5)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    fig = plt.figure(figsize=(180 * bs.MM, 108 * bs.MM))
    ax_a = fig.add_axes([0.02, 0.04, 0.48, 0.90])
    ax_b = fig.add_axes([0.52, 0.04, 0.46, 0.90])
    for ax in (ax_a, ax_b):
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.axis("off")

    # Panel a: tree and site patterns.
    # Tip labels sit above the tree; branches do not enter the allele rows.
    tips = [("P1", 0.16), ("P2", 0.36), ("P3", 0.58), ("O", 0.80)]
    y_tip, y_p12, y_123, y_root = 0.80, 0.71, 0.62, 0.545
    for name, x in tips:
        ax_a.text(x, y_tip + 0.012, name, ha="center", va="bottom", fontsize=8,
                  color="#111111", transform=ax_a.transAxes)
    ax_a.plot([0.16, 0.16], [y_tip - 0.01, y_p12], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)
    ax_a.plot([0.36, 0.36], [y_tip - 0.01, y_p12], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)
    ax_a.plot([0.16, 0.36], [y_p12, y_p12], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)
    ax_a.plot([0.26, 0.26], [y_p12, y_123], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)
    ax_a.plot([0.58, 0.58], [y_tip - 0.01, y_123], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)
    ax_a.plot([0.26, 0.58], [y_123, y_123], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)
    ax_a.plot([0.42, 0.42], [y_123, y_root], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)
    ax_a.plot([0.80, 0.80], [y_tip - 0.01, y_root], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)
    ax_a.plot([0.42, 0.80], [y_root, y_root], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)
    ax_a.plot([0.61, 0.61], [y_root, y_root - 0.028], color="#333333", lw=0.8,
              transform=ax_a.transAxes, zorder=2)

    ax_a.text(0.50, 0.455, "ABBA: derived allele shared by P2 and P3",
              ha="center", va="center", fontsize=7, color="#111111",
              transform=ax_a.transAxes)
    for x, letter, der in ((0.16, "A", False), (0.36, "B", True),
                           (0.58, "B", True), (0.80, "A", False)):
        allele(ax_a, x, 0.385, letter, der)

    ax_a.text(0.50, 0.325, "BABA: derived allele shared by P1 and P3",
              ha="center", va="center", fontsize=7, color="#111111",
              transform=ax_a.transAxes)
    for x, letter, der in ((0.16, "B", True), (0.36, "A", False),
                           (0.58, "B", True), (0.80, "A", False)):
        allele(ax_a, x, 0.265, letter, der)

    box(ax_a, 0.06, 0.04, 0.88, 0.16,
        "D = (nABBA − nBABA) / (nABBA + nBABA)\n"
        "Without gene flow the two patterns are\n"
        "equally common, so D is near zero",
        bs.BLUE_BG, size=7)

    # Panel b: D versus fd. Boxes use pad=0; arrows stop outside the boxes.
    box(ax_b, 0.08, 0.74, 0.84, 0.18,
        "Genome-wide D tests an excess\nof shared derived alleles",
        bs.BLUE_BG)
    box(ax_b, 0.08, 0.46, 0.84, 0.18,
        "In small windows, D variance rises\nwhere diversity is low",
        bs.RED_BG)
    box(ax_b, 0.08, 0.18, 0.84, 0.18,
        "fd divides S by a denominator that\ntracks the same diversity",
        "#DDF2EC")
    # Gap between boxes is 0.10. Arrow length 0.06 leaves clearance.
    arrow(ax_b, (0.50, 0.725), (0.50, 0.655))
    arrow(ax_b, (0.50, 0.445), (0.50, 0.375))
    ax_b.text(
        0.50, 0.08,
        "fd = S(P1, P2, P3, O) / S(P1, PD, PD, O)",
        ha="center", va="center", fontsize=7, color="#111111",
        transform=ax_b.transAxes,
    )
    ax_b.text(
        0.50, 0.025,
        "PD is P2 or P3, whichever has the higher derived-allele frequency",
        ha="center", va="center", fontsize=7, color="#333333",
        transform=ax_b.transAxes,
    )

    ax_a.text(0.00, 0.98, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="top", ha="left")
    ax_b.text(0.00, 0.98, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="top", ha="left")

    print("Figure 12.3 ABBA-BABA and fd schematic drawn")
    bs.save(fig, os.path.join(out, "fig12_3_abba_baba_fd"))


if __name__ == "__main__":
    main()
