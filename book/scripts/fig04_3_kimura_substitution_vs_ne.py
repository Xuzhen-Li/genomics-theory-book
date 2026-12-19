"""Figure 4.3: Kimura substitution rates of mutations with fixed s, against Ne.

Usage: python -B fig04_3_kimura_substitution_vs_ne.py OUTDIR
No random numbers.

Diploid genic selection, new mutation at frequency 1/(2N):
    u = (1 - exp(-2s)) / (1 - exp(-4 N s))
Relative substitution rate k/mu = 2 N u, which equals 1 for a neutral mutation.
Panel (a) plots k/mu against Ne for five fixed selection coefficients.
Panel (b) plots the same rates against the scaled coefficient 4 Ne s, which
collapses the curves onto Kimura's function S / (1 - exp(-S)) for small s.
The nearly neutral band |4 Ne s| < 1 is shaded.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs


def fixation_prob(s, N):
    """Kimura fixation probability of a new diploid mutation."""
    s = np.asarray(s, dtype=float)
    N = np.asarray(N, dtype=float)
    # Neutral limit 1/(2N); use the series expansion when |2s| is tiny.
    small = np.abs(s) < 1e-12
    two_s = 2.0 * s
    four_Ns = 4.0 * N * s
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        u = (1.0 - np.exp(-two_s)) / (1.0 - np.exp(-four_Ns))
    u = np.where(small, 1.0 / (2.0 * N), u)
    # When 4Ns is huge and negative, u underflows to 0; when huge and positive,
    # u approaches 2s for small s. Clip only non-finite values from overflow.
    u = np.where(np.isfinite(u), u, np.where(s > 0, np.maximum(2.0 * s, 0.0), 0.0))
    return u


def relative_rate(s, N):
    return 2.0 * N * fixation_prob(s, N)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    Ne = np.logspace(3, 7, 241)
    series = [
        (-1e-4, bs.RED, "-", "s = -10^-4"),
        (-1e-5, bs.ORANGE, "--", "s = -10^-5"),
        (0.0, "#333333", ":", "s = 0"),
        (1e-5, bs.GREEN, "--", "s = +10^-5"),
        (1e-4, bs.BLUE, "-", "s = +10^-4"),
    ]

    fig = plt.figure(figsize=(176 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.58, 0.16, 0.38, 0.72])

    print("Figure 4.3 relative substitution rates")
    for s, col, ls, lab in series:
        rate = relative_rate(s, Ne)
        ax_a.plot(Ne, rate, color=col, ls=ls, lw=1.4, label=lab)
        for n in (1e3, 1e4, 1e5, 1e6, 1e7):
            print("  s=%+.0e Ne=%.0e  k/mu=%.4g" % (s, n, float(relative_rate(s, n))))

    ax_a.set_xscale("log")
    ax_a.set_yscale("log")
    ax_a.set_xlim(1e3, 1e7)
    ax_a.set_ylim(3e-4, 8e3)
    ax_a.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7])
    ax_a.set_xticklabels(["1,000", "10,000", "100,000", "1e6", "1e7"])
    ax_a.set_yticks([0.001, 0.01, 0.1, 1, 10, 100, 1000])
    ax_a.set_yticklabels(["0.001", "0.01", "0.1", "1", "10", "100", "1,000"])
    ax_a.minorticks_off()
    ax_a.set_xlabel("Effective population size Ne")
    ax_a.set_ylabel("Substitution rate relative to neutral")
    ax_a.legend(
        loc="lower right",
        frameon=False,
        fontsize=7,
        handlelength=2.2,
        borderaxespad=0.5,
    )

    # Panel (b): collapse onto 4 Ne s. Neutral point is omitted from the x axis.
    S = np.linspace(-12, 12, 801)
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        kimura = np.where(np.abs(S) < 1e-9, 1.0, S / (1.0 - np.exp(-S)))
    ax_b.axvspan(-1, 1, color=bs.GREY_LIGHT, zorder=0)
    ax_b.plot(S, kimura, color="#333333", lw=1.5, zorder=2)
    markers = [
        (-1e-4, 1e4, bs.RED, "o", 7.0),
        (-1e-5, 1e5, bs.ORANGE, "s", 4.6),
        (1e-5, 1e5, bs.GREEN, "s", 4.6),
        (1e-4, 1e4, bs.BLUE, "o", 7.0),
    ]
    for s, n, col, mk, ms in markers:
        sval = 4.0 * n * s
        rval = float(relative_rate(s, n))
        ax_b.plot(
            sval, rval, marker=mk, color=col, ms=ms, ls="none",
            markerfacecolor="none", markeredgewidth=1.1, zorder=3,
        )
        print("  marker s=%+.0e Ne=%.0e  4Ns=%.3g  k/mu=%.4g" % (s, n, sval, rval))

    ax_b.set_yscale("log")
    ax_b.set_xlim(-12, 12)
    ax_b.set_ylim(3e-4, 40)
    ax_b.set_xticks([-10, -5, 0, 5, 10])
    ax_b.set_yticks([0.001, 0.01, 0.1, 1, 10])
    ax_b.set_yticklabels(["0.001", "0.01", "0.1", "1", "10"])
    ax_b.minorticks_off()
    ax_b.set_xlabel("Scaled selection coefficient 4 Ne s")
    ax_b.set_ylabel("Substitution rate relative to neutral")
    ax_b.text(0.0, 6e-4, "nearly\nneutral", ha="center", va="bottom", fontsize=7, color="#000000")
    ax_b.text(-11.4, 18, "Kimura curve", fontsize=7, color="#333333", ha="left")

    for ax, lab in ((ax_a, "a"), (ax_b, "b")):
        ax.text(-0.18, 1.04, lab, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

    bs.save(fig, os.path.join(out, "fig04_3_kimura_substitution_vs_ne"))


if __name__ == "__main__":
    main()
