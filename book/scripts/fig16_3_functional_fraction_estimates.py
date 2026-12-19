"""Figure 16.3: published estimates of the functional fraction of the human genome.

Usage: python -B fig16_3_functional_fraction_estimates.py OUTDIR
No random numbers.

Each row is a published estimate or bound, drawn from the paper cited in the
chapter. Point estimates are markers; intervals are horizontal ranges; lower
bounds are open markers with a short rightward tick. The vertical dashed line
marks ENCODE's 2012 biochemical-activity figure of 80%.
"""
import os
import sys

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import bookstyle as bs


# (label, kind, values, colour)
# kind: "point", "ci", "span", "lower"
ROWS = [
    ("ENCODE 2012 biochemical activity", "point", (80.0,), bs.GREY_TXT),
    ("Graur load bound, corrected (2017/2019)", "point", (15.0,), bs.RED),
    ("Zoonomia 240 mammals, constrained bases", "lower", (10.7,), bs.BLUE),
    ("Rands et al. indel constraint, with turnover", "ci", (7.1, 8.2, 9.2), bs.GREEN_TXT),
    ("ENCODE 2020 candidate cis-regulatory elements", "point", (7.9,), bs.ORANGE_TXT),
    ("Mammal phyloP, Kuderna et al. threshold", "point", (7.1,), bs.BLUE),
    ("29-mammal constraint, Lindblad-Toh et al.", "lower", (5.5,), bs.BLUE),
    ("Primate phastCons elements", "point", (5.1,), bs.PURPLE),
    ("fitCons, human-chimpanzee divergence", "span", (4.2, 7.5), bs.GREEN_TXT),
    ("Mammal phyloP single bases, Sullivan et al.", "point", (3.3,), bs.BLUE),
    ("Primate phyloP single bases, Kuderna et al.", "point", (3.1,), bs.PURPLE),
    ("Siepel et al. phastCons conserved elements", "span", (3.0, 8.0), bs.GREEN_TXT),
    ("ExtRaINSIGHT ultraselected fraction", "span", (0.4, 0.7), bs.RED),
]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    plt.rcParams["svg.hashsalt"] = "fig16_3_functional_fraction_estimates"

    fig = plt.figure(figsize=(178 * bs.MM, 118 * bs.MM))
    ax = fig.add_axes([0.46, 0.16, 0.50, 0.74])

    y_positions = list(range(len(ROWS) - 1, -1, -1))
    print("Figure 16.3 functional-fraction rows")
    for y, (label, kind, values, colour) in zip(y_positions, ROWS):
        if kind == "point":
            ax.plot(values[0], y, marker="o", color=colour, ms=5.2, ls="none", zorder=3)
            print("  point  %5.1f  %s" % (values[0], label))
        elif kind == "lower":
            ax.plot(values[0], y, marker="o", color=colour, ms=5.2, ls="none",
                    markerfacecolor="white", markeredgewidth=1.1, zorder=3)
            ax.annotate(
                "",
                xy=(min(values[0] + 4.0, 88.0), y),
                xytext=(values[0], y),
                arrowprops=dict(arrowstyle="-|>", color=colour, lw=0.9),
                zorder=2,
            )
            print("  lower  %5.1f  %s" % (values[0], label))
        elif kind == "ci":
            lo, mid, hi = values
            ax.plot([lo, hi], [y, y], color=colour, lw=1.3, zorder=2)
            ax.plot(mid, y, marker="D", color=colour, ms=4.4, ls="none", zorder=3)
            print("  ci     %5.1f-%5.1f (est %.2f)  %s" % (lo, hi, mid, label))
        else:
            lo, hi = values
            ax.plot([lo, hi], [y, y], color=colour, lw=1.6, zorder=2)
            ax.plot([lo, hi], [y, y], marker="|", color=colour, ms=7, ls="none", zorder=3)
            print("  span   %5.1f-%5.1f  %s" % (lo, hi, label))

    ax.axvline(80.0, color=bs.GREY_TXT, lw=0.8, ls="--", zorder=1)
    ax.set_xlim(0, 92)
    ax.set_ylim(-0.7, len(ROWS) - 0.3)
    ax.set_yticks(y_positions)
    ax.set_yticklabels([row[0] for row in ROWS], fontsize=7)
    ax.set_xlabel("Share of the human genome (%)")
    ax.set_xticks([0, 10, 20, 30, 40, 50, 60, 70, 80, 90])
    ax.minorticks_off()
    ax.tick_params(axis="y", length=0)

    handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=bs.BLUE,
               markeredgecolor=bs.BLUE, markersize=5.2, label="Point estimate"),
        Line2D([0], [0], marker="D", color=bs.GREEN_TXT, markersize=4.4,
               lw=1.3, label="Estimate with interval"),
        Line2D([0], [0], color=bs.GREEN_TXT, lw=1.6, marker="|",
               markersize=7, label="Published range"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
               markeredgecolor=bs.BLUE, markeredgewidth=1.1, markersize=5.2,
               label="Lower bound"),
    ]
    ax.legend(
        handles=handles,
        loc="center",
        bbox_to_anchor=(0.62, 0.48),
        frameon=False,
        fontsize=7,
        handlelength=1.8,
        borderaxespad=0.2,
    )

    bs.save(fig, os.path.join(out, "fig16_3_functional_fraction_estimates"))


if __name__ == "__main__":
    main()
