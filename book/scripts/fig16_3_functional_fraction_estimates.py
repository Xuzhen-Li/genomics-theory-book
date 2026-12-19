"""Figure 16.3: published estimates of the functional fraction of the human genome.

Usage: python -B fig16_3_functional_fraction_estimates.py OUTDIR
No random numbers.

Each row is a published estimate or bound, drawn from the paper cited in the
chapter. The x axis is broken: 0-28% on the left, where every constraint and
load estimate falls, and 74-86% on the right for ENCODE's 2012 biochemical
figure of 80%. The break expands the constraint intervals so the Rands et al.
7.1-9.2% interval and the ExtRaINSIGHT 0.4-0.7% range remain visible beside
their markers.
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

LEFT_XLIM = (-1.2, 28.0)
RIGHT_XLIM = (74.0, 86.0)


def axis_for(x, ax_left, ax_right):
    return ax_left if x <= LEFT_XLIM[1] else ax_right


def draw_break(ax_left, ax_right):
    """Hide the facing spines and mark the axis break."""
    ax_left.spines["right"].set_visible(False)
    ax_right.spines["left"].set_visible(False)
    ax_right.tick_params(axis="y", left=False, labelleft=False)
    d = 0.018
    kw = dict(color="#333333", clip_on=False, lw=0.7)
    ax_left.plot((1 - d, 1 + d), (-d, +d), transform=ax_left.transAxes, **kw)
    ax_left.plot((1 - d, 1 + d), (1 - d, 1 + d), transform=ax_left.transAxes, **kw)
    ax_right.plot((-d * 3.2, d * 3.2), (-d, +d), transform=ax_right.transAxes, **kw)
    ax_right.plot((-d * 3.2, d * 3.2), (1 - d, 1 + d), transform=ax_right.transAxes, **kw)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    plt.rcParams["svg.hashsalt"] = "fig16_3_functional_fraction_estimates"

    fig = plt.figure(figsize=(183 * bs.MM, 118 * bs.MM))
    ax_l = fig.add_axes([0.445, 0.16, 0.395, 0.74])
    ax_r = fig.add_axes([0.875, 0.16, 0.095, 0.74])

    y_positions = list(range(len(ROWS) - 1, -1, -1))
    print("Figure 16.3 functional-fraction rows")
    for y, (label, kind, values, colour) in zip(y_positions, ROWS):
        if kind == "point":
            ax = axis_for(values[0], ax_l, ax_r)
            ax.plot(values[0], y, marker="o", color=colour, ms=5.0, ls="none", zorder=3)
            print("  point  %5.1f  %s" % (values[0], label))
        elif kind == "lower":
            ax = axis_for(values[0], ax_l, ax_r)
            ax.plot(
                values[0], y, marker="o", color=colour, ms=5.0, ls="none",
                markerfacecolor="white", markeredgewidth=1.1, zorder=3,
            )
            tip = values[0] + 3.2
            ax.annotate(
                "",
                xy=(tip, y),
                xytext=(values[0], y),
                arrowprops=dict(arrowstyle="-|>", color=colour, lw=0.9),
                zorder=2,
            )
            print("  lower  %5.1f  %s" % (values[0], label))
        elif kind == "ci":
            lo, mid, hi = values
            ax = axis_for(mid, ax_l, ax_r)
            ax.plot([lo, hi], [y, y], color=colour, lw=1.2, zorder=2, solid_capstyle="butt")
            ax.plot([lo, lo], [y - 0.22, y + 0.22], color=colour, lw=1.1, zorder=2)
            ax.plot([hi, hi], [y - 0.22, y + 0.22], color=colour, lw=1.1, zorder=2)
            ax.plot(mid, y, marker="D", color=colour, ms=3.0, ls="none", zorder=3)
            print("  ci     %5.1f-%5.1f (est %.2f)  %s" % (lo, hi, mid, label))
        else:
            lo, hi = values
            ax = axis_for(0.5 * (lo + hi), ax_l, ax_r)
            ax.plot([lo, hi], [y, y], color=colour, lw=1.4, zorder=2, solid_capstyle="butt")
            ax.plot([lo, lo], [y - 0.22, y + 0.22], color=colour, lw=1.1, zorder=3)
            ax.plot([hi, hi], [y - 0.22, y + 0.22], color=colour, lw=1.1, zorder=3)
            print("  span   %5.1f-%5.1f  %s" % (lo, hi, label))

    ax_r.axvline(80.0, color=bs.GREY_TXT, lw=0.8, ls="--", zorder=1)

    for ax in (ax_l, ax_r):
        ax.set_ylim(-0.7, len(ROWS) - 0.3)
        ax.minorticks_off()
        ax.tick_params(axis="y", length=0)

    ax_l.set_xlim(*LEFT_XLIM)
    ax_l.set_xticks([0, 5, 10, 15, 20, 25])
    ax_l.set_yticks(y_positions)
    ax_l.set_yticklabels([row[0] for row in ROWS], fontsize=7)
    ax_r.set_xlim(*RIGHT_XLIM)
    ax_r.set_xticks([80])
    ax_r.set_yticks(y_positions)

    draw_break(ax_l, ax_r)

    fig.text(
        0.68, 0.045, "Share of the human genome (%)",
        ha="center", va="center", fontsize=8,
    )

    handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=bs.BLUE,
               markeredgecolor=bs.BLUE, markersize=5.0, label="Point estimate"),
        Line2D([0], [0], marker="D", color=bs.GREEN_TXT, markersize=3.0,
               lw=1.2, label="Estimate with interval"),
        Line2D([0], [0], color=bs.GREEN_TXT, lw=1.4, marker="|",
               markersize=7, label="Published range"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
               markeredgecolor=bs.BLUE, markeredgewidth=1.1, markersize=5.0,
               label="Lower bound"),
    ]
    ax_l.legend(
        handles=handles,
        loc="center right",
        bbox_to_anchor=(0.98, 0.48),
        frameon=False,
        fontsize=7,
        handlelength=1.8,
        borderaxespad=0.2,
    )

    bs.save(fig, os.path.join(out, "fig16_3_functional_fraction_estimates"))


if __name__ == "__main__":
    main()
