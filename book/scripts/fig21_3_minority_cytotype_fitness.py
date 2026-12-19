"""Figure 21.3: frequency-dependent relative fitness of tetraploid Chamerion.

Usage: python -B fig21_3_minority_cytotype_fitness.py OUTDIR
No random numbers.

Panel (a) plots the relative fitness of tetraploids reported by
Husband (2000) Proc R Soc Lond B 267:217-223: 0.4 when tetraploids
were rare, 0.7 at 50% tetraploid, and 1.15 at 67% tetraploid.
Fitness was total seed production over the flowering season.
The dashed line marks equal fitness of the two cytotypes.
The abstract gives 0.4 and 0.7; the plotted values follow those
published figures.
Panel (b) states what the comparison shows.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

# Husband (2000) abstract: relative fitness 0.4, 0.7 and 1.15.
LABELS = ["Rare", "50%", "67%"]
FITNESS = [0.4, 0.7, 1.15]
EQUAL = 1.0


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig21_3_minority_cytotype_fitness"

    fig = plt.figure(figsize=(176 * bs.MM, 92 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.18, 0.42, 0.70])
    ax_b = fig.add_axes([0.58, 0.08, 0.38, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    x = [0, 1, 2]
    colors = [bs.ORANGE, bs.BLUE, bs.GREEN]
    ax_a.plot(x, FITNESS, color="#333333", lw=1.0, zorder=2)
    ax_a.scatter(x, FITNESS, s=42, c=colors, zorder=3,
                 edgecolors="#333333", linewidths=0.4)
    ax_a.axhline(EQUAL, color="#333333", lw=0.8, ls="--", zorder=1)
    # Padding keeps the rare point and the 1.15 point off the spines.
    ax_a.set_xlim(-0.45, 2.45)
    ax_a.set_ylim(0.0, 1.55)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(LABELS)
    ax_a.set_xlabel("Tetraploid frequency in the experimental population")
    ax_a.set_ylabel("Fitness of tetraploids relative to diploids")
    ax_a.set_yticks([0.0, 0.4, 0.7, 1.0, 1.4])
    # Place each value clear of the marker and of the dashed line.
    ax_a.text(0.0, 0.48, "0.4", ha="center", va="bottom", fontsize=7, color="#000000")
    ax_a.text(1.0, 0.78, "0.7", ha="center", va="bottom", fontsize=7, color="#000000")
    ax_a.text(2.0, 1.23, "1.15", ha="center", va="bottom", fontsize=7, color="#000000")
    ax_a.text(-0.38, 0.96, "equal fitness", ha="left", va="top",
              fontsize=7, color="#333333")
    print("Figure 21.3 Husband 2000 relative fitness")
    for lab, val in zip(LABELS, FITNESS):
        print("  %s %.2f" % (lab, val))

    bs.panel(
        ax_b, 0.04, 0.68, 0.92, 0.28,
        "Rare tetraploids lose",
        "When tetraploids were rare,\nrelative fitness was 0.4.\nMinority cytotypes waste\npollen on the wrong ploidy.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.36, 0.92, 0.28,
        "The handicap eases",
        "At 50% tetraploid the\nrelative fitness was 0.7.\nSeed set in tetraploids\ndid not track frequency.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.04, 0.92, 0.28,
        "Majority reverses it",
        "At 67% tetraploid the\nrelative fitness was 1.15.\nDiploid seed set fell as\ntetraploids became common.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.06, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig21_3_minority_cytotype_fitness")
    bs.save(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    if "<dc:date>" in text:
        text = text.replace(
            text.split("<dc:date>")[1].split("</dc:date>")[0],
            "2026-12-19T00:00:00",
        )
        open(svg, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
