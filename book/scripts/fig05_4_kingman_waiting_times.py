"""Figure 5.4: Kingman waiting times, T_MRCA and total branch length.

Usage: python -B fig05_4_kingman_waiting_times.py OUTDIR
No random numbers.

Time is in units of 2N generations for a diploid population of size N.
With k lineages the coalescence rate is k(k-1)/2, so
  E[T_k] = 2 / (k(k-1)).
For a sample of n lineages,
  E[T_MRCA] = 2 (1 - 1/n),
  E[T_total] = 2 * sum_{i=1}^{n-1} 1/i.
Panel (a) draws E[T_k] for n = 10. Panel (b) draws both expectations
against sample size. The site-frequency expectation E[xi_i] = theta/i
is stated in the chapter; it is not plotted here.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

N_WAIT = 10
N_MAX = 40


def expected_wait(k):
    return 2.0 / (k * (k - 1))


def expected_tmrca(n):
    return 2.0 * (1.0 - 1.0 / n)


def expected_ttotal(n):
    return 2.0 * sum(1.0 / i for i in range(1, n))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig05_4_kingman_waiting_times"

    ks = np.arange(N_WAIT, 1, -1)
    waits = np.array([expected_wait(int(k)) for k in ks])
    wait_sum = float(waits.sum())
    last_share = float(waits[-1] / wait_sum)

    ns = np.arange(2, N_MAX + 1)
    tmrca = np.array([expected_tmrca(int(n)) for n in ns])
    ttotal = np.array([expected_ttotal(int(n)) for n in ns])

    print("Figure 5.4 Kingman expectations, time in 2N generations")
    for k, w in zip(ks, waits):
        print("  E[T_%d] = %.6f" % (k, w))
    print("  sum of waiting times n=10: %.6f" % wait_sum)
    print("  E[T_MRCA] n=10: %.6f" % expected_tmrca(10))
    print("  last-wait share n=10: %.6f" % last_share)
    for n in (2, 5, 10, 20, 40):
        print("  n=%d  E[T_MRCA]=%.6f  E[T_total]=%.6f" % (
            n, expected_tmrca(n), expected_ttotal(n)))

    fig = plt.figure(figsize=(180 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.18, 0.40, 0.70])
    ax_b = fig.add_axes([0.58, 0.18, 0.38, 0.70])

    x = np.arange(len(ks))
    ax_a.bar(x, waits, color=bs.BLUE, width=0.72, zorder=2)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels([str(int(k)) for k in ks])
    ax_a.set_xlabel("Lineages remaining, k")
    ax_a.set_ylabel("Expected waiting time, E[T_k]")
    ax_a.set_xlim(-0.6, len(ks) - 0.4)
    ax_a.set_ylim(0, 1.42)
    ax_a.set_yticks([0, 0.25, 0.5, 0.75, 1.0, 1.25])
    # Label only the long waits, placed above the bars and clear of the spine.
    for i, (k, w) in enumerate(zip(ks, waits)):
        if k <= 4:
            ax_a.text(i, w + 0.04, "%.2f" % w, ha="center", va="bottom",
                      fontsize=7, color="#000000")
    ax_a.text(0.15, 1.32, "sum = 1.80; last wait = 1.00",
              fontsize=7, color="#333333", ha="left", va="center")

    ax_b.plot(ns, ttotal, color=bs.ORANGE, lw=1.4, label="E[T_total]", zorder=3)
    ax_b.plot(ns, tmrca, color=bs.BLUE, lw=1.4, label="E[T_MRCA]", zorder=3)
    ax_b.axhline(2.0, color="#333333", lw=0.8, ls="--", zorder=2)
    ax_b.set_xlim(2, 40)
    ax_b.set_ylim(0, 9.4)
    ax_b.set_xticks([2, 10, 20, 30, 40])
    ax_b.set_yticks([0, 2, 4, 6, 8])
    ax_b.set_xlabel("Sample size n")
    ax_b.set_ylabel("Expected time (2N generations)")
    # Right-middle sits in the open band between the two curves.
    ax_b.legend(frameon=False, loc="center right", fontsize=7,
                handlelength=1.6, borderaxespad=0.4)
    ax_b.text(39.2, 2.18, "2", ha="right", va="bottom", fontsize=7, color="#333333")
    # Mark the n = 10 values used in the chapter.
    ax_b.plot([10], [expected_tmrca(10)], "o", ms=3.5, color=bs.BLUE, zorder=4)
    ax_b.plot([10], [expected_ttotal(10)], "o", ms=3.5, color=bs.ORANGE, zorder=4)
    ax_b.text(11.2, expected_tmrca(10) - 0.55, "1.80", fontsize=7,
              color="#000000", ha="left", va="top")
    # Place 5.66 above-left of the point, clear of the curve and the legend.
    ax_b.text(6.8, 7.55, "5.66", fontsize=7, color="#000000",
              ha="right", va="center", zorder=5)
    ax_b.annotate(
        "",
        xy=(10, expected_ttotal(10)),
        xytext=(7.05, 7.35),
        arrowprops=dict(arrowstyle="-", color="#333333", lw=0.6,
                        shrinkA=0, shrinkB=3),
        zorder=4,
    )

    ax_a.text(-0.16, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.16, 1.04, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig05_4_kingman_waiting_times")
    probs = bs.check(fig)
    if probs:
        raise SystemExit("figure check failed for %s:\n  %s" % (path, "\n  ".join(probs)))
    fig.savefig(path + ".png", dpi=300)
    fig.savefig(path + ".svg", metadata={"Date": None})
    print("saved", path)


if __name__ == "__main__":
    main()
