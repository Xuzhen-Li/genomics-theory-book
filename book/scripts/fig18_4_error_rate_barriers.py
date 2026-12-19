"""Figure 18.4: transcription and translation error rates compiled by Lynch (2010).

Usage: python -B fig18_4_error_rate_barriers.py OUTDIR
No random numbers.

Panel (a) plots transcription error-rate estimates per base incorporation
reported by Lynch (2010): Escherichia coli 1e-5, Saccharomyces cerevisiae
2e-6 to 3e-4, and wheat 1e-3. The yeast value is drawn as a range because
Lynch reported a range rather than a single mean.
Panel (b) plots translation error-rate estimates per codon reported in the
same review: E. coli 6e-4, yeast 2e-3, rabbit reticulocytes 3e-4, and mouse
liver 1e-3. The estimates come from different methods and are not a fitted
scaling with Ne.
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

    fig = plt.figure(figsize=(176 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.18, 0.36, 0.70])
    ax_b = fig.add_axes([0.60, 0.18, 0.36, 0.70])

    # Transcription: point estimates, plus the yeast range as an interval.
    tx_x = np.array([0.0, 1.0, 2.0])
    ax_a.plot(tx_x[0], 1e-5, marker="o", color=bs.BLUE, ms=6.5, ls="none", zorder=3)
    ax_a.plot(
        [tx_x[1], tx_x[1]],
        [2e-6, 3e-4],
        color=bs.ORANGE,
        lw=1.3,
        zorder=2,
    )
    ax_a.plot(tx_x[1], 2e-6, marker="_", color=bs.ORANGE, ms=10, mew=1.4, ls="none", zorder=3)
    ax_a.plot(tx_x[1], 3e-4, marker="_", color=bs.ORANGE, ms=10, mew=1.4, ls="none", zorder=3)
    ax_a.plot(tx_x[2], 1e-3, marker="o", color=bs.RED, ms=6.5, ls="none", zorder=3)
    ax_a.set_yscale("log")
    ax_a.set_xlim(-0.55, 2.55)
    ax_a.set_ylim(5e-7, 5e-3)
    ax_a.set_xticks(tx_x)
    ax_a.set_xticklabels(["E. coli", "S. cerevisiae", "wheat"])
    ax_a.set_yticks([1e-6, 1e-5, 1e-4, 1e-3])
    ax_a.set_yticklabels(["1e-6", "1e-5", "1e-4", "1e-3"])
    ax_a.minorticks_off()
    ax_a.set_ylabel("Transcription error rate per base")
    ax_a.text(1.0, 6.5e-4, "reported range", ha="center", va="bottom", fontsize=7, color="#000000")

    print("Figure 18.4a transcription error rates from Lynch 2010")
    print("  E. coli 1e-5; yeast 2e-6 to 3e-4; wheat 1e-3")

    tl_labels = ["E. coli", "yeast", "rabbit", "mouse"]
    tl_y = np.array([6e-4, 2e-3, 3e-4, 1e-3])
    tl_c = [bs.BLUE, bs.ORANGE, bs.GREEN, bs.RED]
    tl_x = np.arange(len(tl_y), dtype=float)
    for x, y, c in zip(tl_x, tl_y, tl_c):
        ax_b.plot(x, y, marker="o", color=c, ms=6.5, ls="none", zorder=3)
    ax_b.set_yscale("log")
    ax_b.set_xlim(-0.55, 3.55)
    ax_b.set_ylim(1e-4, 5e-3)
    ax_b.set_xticks(tl_x)
    ax_b.set_xticklabels(tl_labels)
    ax_b.set_yticks([1e-4, 3e-4, 1e-3, 3e-3])
    ax_b.set_yticklabels(["1e-4", "3e-4", "1e-3", "3e-3"])
    ax_b.minorticks_off()
    ax_b.set_ylabel("Translation error rate per codon")

    print("Figure 18.4b translation error rates from Lynch 2010")
    for lab, y in zip(tl_labels, tl_y):
        print("  %s %.3e" % (lab, y))

    for ax, lab in ((ax_a, "a"), (ax_b, "b")):
        ax.text(-0.20, 1.04, lab, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

    bs.save(fig, os.path.join(out, "fig18_4_error_rate_barriers"))


if __name__ == "__main__":
    main()
