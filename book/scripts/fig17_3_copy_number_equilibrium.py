"""Figure 17.3: copy-number equilibrium under transposition, excision and cost.

Usage: python -B fig17_3_copy_number_equilibrium.py OUTDIR
No random numbers.

The equilibrium drawn here is the synergistic-cost approximation used in
Figure 17.2 and in the chapter:
    n* = (u - v - a) / b    when u > v + a, otherwise n* = 0
where u is the transposition rate, v the excision rate, a the linear fitness
cost per copy, and b the extra cost that rises with copy number, including
ectopic recombination (Charlesworth and Charlesworth 1983; Charlesworth and
Langley 1989).

Panel (a) plots n* against u for three values of b, with v = 0.002 and
a = 0.003. The middle curve uses b = 0.0005, the value in Figure 17.2.
At u = 0.02 that curve gives n* = 30.
Panel (b) plots n* against v for u = 0.02, a = 0.003 and b = 0.0005.
At v = 0.002 the equilibrium is again n* = 30. At v = 0.017, n* = 0.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

A = 0.003
V_FIXED = 0.002
U_FIXED = 0.02
B_VALUES = (0.00025, 0.0005, 0.001)
B_FIXED = 0.0005
U_MARK = 0.02
V_MARK = 0.002
NSTAR_MARK = (U_MARK - V_MARK - A) / B_FIXED


def nstar(u, v, a, b):
    raw = (u - v - a) / b
    return np.maximum(raw, 0.0)


def strip_svg_date(path):
    text = open(path, encoding="utf-8").read()
    while "<dc:date>" in text:
        start = text.index("<dc:date>")
        end = text.index("</dc:date>") + len("</dc:date>")
        text = text[:start] + text[end:]
    open(path, "w", encoding="utf-8").write(text)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig17_3_copy_number_equilibrium"

    fig = plt.figure(figsize=(168 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.58, 0.16, 0.38, 0.72])

    u = np.linspace(0.004, 0.032, 400)
    colours = (bs.ORANGE, bs.BLUE, bs.GREEN)
    labels = (
        "b = 0.00025",
        "b = 0.0005",
        "b = 0.001",
    )
    print("Figure 17.3 copy-number equilibrium")
    print("  a = %.4f, v = %.4f" % (A, V_FIXED))
    for b, colour, label in zip(B_VALUES, colours, labels):
        y = nstar(u, V_FIXED, A, b)
        ax_a.plot(u, y, color=colour, lw=1.5, label=label)
        n_at_mark = float(nstar(U_MARK, V_FIXED, A, b))
        print("  panel a  b=%.5f  n*(u=0.02)=%.1f" % (b, n_at_mark))

    ax_a.plot([U_MARK], [NSTAR_MARK], "o", color="#222222", ms=4.5, zorder=4)
    ax_a.axvline(U_MARK, color=bs.GREY_TXT, lw=0.7, ls=":", zorder=1)
    ax_a.set_xlim(0.003, 0.034)
    ax_a.set_ylim(-4.0, 118.0)
    ax_a.set_xticks([0.005, 0.010, 0.015, 0.020, 0.025, 0.030])
    ax_a.set_yticks([0, 20, 40, 60, 80, 100])
    ax_a.minorticks_off()
    ax_a.set_xlabel("Transposition rate u")
    ax_a.set_ylabel("Equilibrium copies n*")
    ax_a.legend(frameon=False, loc="upper left", fontsize=7, handlelength=2.0, borderaxespad=0.3)
    # Place the label above-right of the marker, in the gap between the
    # blue b = 0.0005 curve and the orange b = 0.00025 curve. The previous
    # offset put the text on the green b = 0.001 curve.
    ax_a.annotate(
        "n* = 30",
        xy=(U_MARK, NSTAR_MARK),
        xytext=(18, 28),
        textcoords="offset points",
        fontsize=7,
        color="#111111",
        ha="left",
        va="bottom",
        arrowprops=dict(arrowstyle="-", color="#333333", lw=0.6, shrinkA=0, shrinkB=3),
        zorder=5,
    )

    v = np.linspace(0.0, 0.018, 400)
    yb = nstar(U_FIXED, v, A, B_FIXED)
    ax_b.plot(v, yb, color=bs.BLUE, lw=1.6, label="u = 0.02, b = 0.0005")
    ax_b.plot([V_MARK], [NSTAR_MARK], "o", color="#222222", ms=4.5, zorder=4)
    ax_b.axvline(V_MARK, color=bs.GREY_TXT, lw=0.7, ls=":", zorder=1)
    ax_b.set_xlim(-0.0006, 0.0192)
    ax_b.set_ylim(-2.0, 42.0)
    ax_b.set_xticks([0.000, 0.004, 0.008, 0.012, 0.016])
    ax_b.set_xticklabels(["0", "0.004", "0.008", "0.012", "0.016"])
    ax_b.set_yticks([0, 10, 20, 30, 40])
    ax_b.minorticks_off()
    ax_b.set_xlabel("Excision rate v")
    ax_b.set_ylabel("Equilibrium copies n*")
    ax_b.legend(frameon=False, loc="upper right", fontsize=7, handlelength=2.0, borderaxespad=0.3)
    ax_b.annotate(
        "n* = 30",
        xy=(V_MARK, NSTAR_MARK),
        xytext=(8, 8),
        textcoords="offset points",
        fontsize=7,
        color="#111111",
        ha="left",
        va="bottom",
    )
    print("  panel b  n*(v=0.002)=%.1f  n*(v=0.017)=%.1f" % (
        float(nstar(U_FIXED, 0.002, A, B_FIXED)),
        float(nstar(U_FIXED, 0.017, A, B_FIXED)),
    ))

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.18, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig17_3_copy_number_equilibrium")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")


if __name__ == "__main__":
    main()
