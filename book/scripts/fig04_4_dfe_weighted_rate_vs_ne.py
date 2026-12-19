"""Figure 4.4: nearly neutral band and DFE-weighted substitution rate against Ne.

Usage: python -B fig04_4_dfe_weighted_rate_vs_ne.py OUTDIR
No random numbers.

Panel (a) draws gamma densities of |s| with shapes 0.2 and 0.4 and mean
|s| = 1e-4. Vertical lines mark |s| = 1/(4 Ne) for Ne = 10^4 and 10^6, the
nearly neutral boundary |4 Ne s| = 1.
Panel (b) integrates Kimura's relative substitution rate over the same
deleterious gamma DFEs and plots the mean rate against Ne. Synonymous
mutations are treated as neutral, so the plotted mean is the predicted
nonsynonymous/synonymous substitution ratio when every amino-acid mutation
is drawn from that DFE.
"""
import math
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs


MEAN_S = 1e-4
SHAPES = ((0.2, bs.RED, "shape 0.2"), (0.4, bs.PURPLE, "shape 0.4"))


def gamma_pdf(s, shape, mean):
    scale = mean / shape
    # pdf of a gamma with given shape and mean, for s > 0
    return (s ** (shape - 1.0) * np.exp(-s / scale)) / (math.gamma(shape) * scale ** shape)


def fixation_prob_del(s_abs, N):
    """Fixation probability of a deleterious mutation with |s| = s_abs."""
    s = -np.asarray(s_abs, dtype=float)
    N = float(N)
    two_s = 2.0 * s
    four_Ns = 4.0 * N * s
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        u = (1.0 - np.exp(-two_s)) / (1.0 - np.exp(-four_Ns))
    u = np.where(np.isfinite(u), u, 0.0)
    return u


def mean_relative_rate(shape, mean, N, s_grid, pdf):
    u = fixation_prob_del(s_grid, N)
    integrand = (2.0 * N * u) * pdf
    return float(np.trapezoid(integrand, s_grid))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    s_grid = np.logspace(-14, -1, 12000)
    fig = plt.figure(figsize=(176 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.16, 0.38, 0.72])
    ax_b = fig.add_axes([0.60, 0.16, 0.36, 0.72])

    print("Figure 4.4 gamma DFE integrals, mean |s| = 1e-4")
    pdfs = {}
    for shape, col, lab in SHAPES:
        pdf = gamma_pdf(s_grid, shape, MEAN_S)
        mass = float(np.trapezoid(pdf, s_grid))
        pdf = pdf / mass
        pdfs[shape] = pdf
        # density of log10(|s|) for a readable x axis: f(s) * s * ln(10)
        dens_log = pdf * s_grid * np.log(10.0)
        ax_a.plot(s_grid, dens_log, color=col, lw=1.4, label=lab)
        print("  shape %.1f raw integrated mass %.4f" % (shape, mass))

    bound_handles = []
    for n, ls, lab in ((1e4, "--", "Ne = 10,000"), (1e6, ":", "Ne = 1e6")):
        boundary = 1.0 / (4.0 * n)
        (h,) = ax_a.plot([], [], color="#333333", lw=0.8, ls=ls, label=lab)
        ax_a.axvline(boundary, color="#333333", lw=0.8, ls=ls)
        bound_handles.append(h)
        print("  nearly neutral boundary |s|=1/(4Ne) at Ne=%.0e: %.3e" % (n, boundary))

    ax_a.set_xscale("log")
    ax_a.set_xlim(1e-8, 1e-2)
    ax_a.set_xticks([1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2])
    ax_a.set_xticklabels(["1e-8", "1e-7", "1e-6", "1e-5", "1e-4", "1e-3", "1e-2"])
    ax_a.set_xlabel("Deleterious effect |s|")
    ax_a.set_ylabel("Density on log10 |s|")
    ax_a.minorticks_off()
    # Leave headroom above the density peak so the legend does not sit on a curve.
    ax_a.set_ylim(0.0, 0.75)
    ax_a.set_yticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7])
    ax_a.legend(loc="upper right", frameon=False, fontsize=7, handlelength=2.4)

    Ne = np.logspace(3, 7, 81)
    print("Figure 4.4 DFE-weighted relative substitution rate")
    for shape, col, lab in SHAPES:
        rates = np.array([mean_relative_rate(shape, MEAN_S, n, s_grid, pdfs[shape]) for n in Ne])
        ax_b.plot(Ne, rates, color=col, lw=1.4, label=lab)
        for n in (1e3, 1e4, 1e5, 1e6, 1e7):
            r = mean_relative_rate(shape, MEAN_S, n, s_grid, pdfs[shape])
            print("  shape %.1f Ne=%.0e  mean k/mu=%.4g" % (shape, n, r))

    ax_b.set_xscale("log")
    ax_b.set_yscale("log")
    ax_b.set_xlim(1e3, 1e7)
    ax_b.set_ylim(0.01, 1.0)
    ax_b.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7])
    ax_b.set_xticklabels(["1,000", "10,000", "100,000", "1e6", "1e7"])
    ax_b.set_yticks([0.01, 0.03, 0.1, 0.3, 1])
    ax_b.set_yticklabels(["0.01", "0.03", "0.1", "0.3", "1"])
    ax_b.minorticks_off()
    ax_b.set_xlabel("Effective population size Ne")
    ax_b.set_ylabel("Mean substitution rate relative to neutral")
    ax_b.legend(loc="lower left", frameon=False, fontsize=7, handlelength=2.2)
    ax_b.minorticks_off()

    for ax, lab in ((ax_a, "a"), (ax_b, "b")):
        ax.text(-0.18, 1.04, lab, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

    bs.save(fig, os.path.join(out, "fig04_4_dfe_weighted_rate_vs_ne"))


if __name__ == "__main__":
    main()
