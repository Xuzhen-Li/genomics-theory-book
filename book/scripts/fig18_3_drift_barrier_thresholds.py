"""Figure 18.3: drift-barrier thresholds for mutation-rate modifiers and extra DNA.

Usage: python -B fig18_3_drift_barrier_thresholds.py OUTDIR
No random numbers.

Panel (a) plots the smallest genome-wide reduction in the deleterious mutation
rate, Delta U, that still lies above the drift barrier derived by Lynch (2011).
In an asexual population the barrier is Delta U = 1/Ne. In a freely recombining
sexual population it is Delta U = 1/(2 Ne s), drawn for s = 0.01 and s = 0.001.
Panel (b) is an illustrative mutational-hazard calculation: the selective cost
of L extra base pairs is taken as s = u L with u = 1e-8 per site per generation.
Horizontal lines mark 1/(2 Ne) for three values of Ne. The calculation is not a
fitted dataset.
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
    plt.rcParams["font.family"] = ["Liberation Sans"]

    ne = np.logspace(3, 9, 241)
    asexual = 1.0 / ne
    sexual_s01 = 1.0 / (2.0 * ne * 0.01)
    sexual_s001 = 1.0 / (2.0 * ne * 0.001)

    fig = plt.figure(figsize=(176 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.16, 0.38, 0.72])
    ax_b = fig.add_axes([0.60, 0.16, 0.36, 0.72])

    ax_a.plot(ne, asexual, color=bs.BLUE, lw=1.4, label=r"asexual, $1/N_e$")
    ax_a.plot(ne, sexual_s01, color=bs.ORANGE, lw=1.4, label=r"sexual, $s = 0.01$")
    ax_a.plot(ne, sexual_s001, color=bs.RED, lw=1.4, ls="--", label=r"sexual, $s = 0.001$")
    ax_a.set_xscale("log")
    ax_a.set_yscale("log")
    ax_a.set_xlim(1e3, 1e9)
    ax_a.set_ylim(1e-10, 1.0)
    ax_a.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9])
    ax_a.set_xticklabels(["1e3", "1e4", "1e5", "1e6", "1e7", "1e8", "1e9"])
    ax_a.set_yticks([1e-10, 1e-8, 1e-6, 1e-4, 1e-2, 1])
    ax_a.set_yticklabels(["1e-10", "1e-8", "1e-6", "1e-4", "1e-2", "1"])
    ax_a.minorticks_off()
    ax_a.set_xlabel(r"Effective population size $N_e$")
    ax_a.set_ylabel(r"Barrier value of $\Delta U$")
    ax_a.legend(loc="upper right", frameon=False, fontsize=7, handlelength=2.2)

    print("Figure 18.3a drift-barrier thresholds")
    for n in (1e3, 1e5, 1e7, 1e9):
        print(
            "  Ne=%.0e  asexual %.3e  sexual s=0.01 %.3e  sexual s=0.001 %.3e"
            % (n, 1.0 / n, 1.0 / (2.0 * n * 0.01), 1.0 / (2.0 * n * 0.001))
        )

    length = np.logspace(1, 7, 241)
    u = 1e-8
    cost = u * length
    ax_b.plot(length, cost, color=bs.PURPLE, lw=1.5, label=r"$s = uL$, $u = 10^{-8}$")
    barrier_styles = (
        (1e4, bs.BLUE, "-", r"$N_e = 10^{4}$"),
        (1e6, bs.ORANGE, "--", r"$N_e = 10^{6}$"),
        (1e8, bs.RED, ":", r"$N_e = 10^{8}$"),
    )
    print("Figure 18.3b illustrative extra-DNA cost, u = 1e-8")
    for n, col, ls, lab in barrier_styles:
        barrier = 1.0 / (2.0 * n)
        ax_b.axhline(barrier, color=col, lw=0.9, ls=ls, label=lab)
        lcrit = barrier / u
        print("  Ne=%.0e  1/(2Ne)=%.3e  L at barrier %.3e bp" % (n, barrier, lcrit))

    ax_b.set_xscale("log")
    ax_b.set_yscale("log")
    ax_b.set_xlim(1e1, 1e7)
    ax_b.set_ylim(2e-9, 2e-1)
    ax_b.set_xticks([1e1, 1e2, 1e3, 1e4, 1e5, 1e6, 1e7])
    ax_b.set_xticklabels(["10", "100", "1e3", "1e4", "1e5", "1e6", "1e7"])
    ax_b.set_yticks([1e-8, 1e-6, 1e-4, 1e-2])
    ax_b.set_yticklabels(["1e-8", "1e-6", "1e-4", "1e-2"])
    ax_b.minorticks_off()
    ax_b.set_xlabel("Extra DNA length L (bp)")
    ax_b.set_ylabel(r"Illustrative cost $s = uL$")
    ax_b.legend(loc="upper left", frameon=False, fontsize=7, handlelength=2.2)

    for ax, lab in ((ax_a, "a"), (ax_b, "b")):
        ax.text(-0.18, 1.04, lab, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

    bs.save(fig, os.path.join(out, "fig18_3_drift_barrier_thresholds"))


if __name__ == "__main__":
    main()
