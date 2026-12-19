"""Figure 3.5: deleterious site-frequency spectra and the nearly neutral share.

Usage: python -B fig03_4_dfe_spectrum_nearly_neutral.py OUTDIR
No random numbers.

Panel (a) plots the expected unfolded site-frequency spectrum in a sample of
20 chromosomes. The neutral spectrum uses the infinite-sites weights 1/i.
The selected spectrum integrates the unnormalised Poisson random-field
counts over a gamma distribution of deleterious effects with mean |s| = 0.001
and shape 0.23, at Ne = 10,000, and normalises only after that integral.
The selected spectrum is shifted toward rare alleles. This is a computed
illustration of the contrast used in DFE inference, not a fitted data set.

Panel (b) plots the share of new deleterious mutations with |4 Ne s| < 1
under gamma distributions with shapes 0.23 and 0.40 and the same mean
|s| = 0.001, from the regularised incomplete-gamma CDF. The share falls as
Ne rises, and it falls more slowly for the smaller shape, which places more
mass near neutrality.
"""
import math
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

N_SAMPLE = 20
MEAN_S = 1.0e-3
SHAPE_A = 0.23
SHAPE_B = 0.40
NE_SFS = 1.0e4


def gamma_pdf(s, shape, mean):
    scale = mean / shape
    return (s ** (shape - 1.0) * np.exp(-s / scale)) / (math.gamma(shape) * scale ** shape)


def selection_ratio(x, gamma):
    """(1 - exp(-gamma (1-x))) / (1 - exp(-gamma)), stable for large |gamma|."""
    x = np.asarray(x, dtype=float)
    if abs(gamma) < 1e-12:
        return 1.0 - x
    if gamma < 0.0:
        a = -gamma
        # (e^{-a x} - e^{-a}) / (1 - e^{-a}); exponents are <= 0, so no overflow.
        return (np.exp(-a * x) - np.exp(-a)) / (-np.expm1(-a))
    return np.expm1(-gamma * (1.0 - x)) / np.expm1(-gamma)


def stationary_density(x, scaled_s):
    """Infinite-sites frequency density Phi(x; gamma).

    Phi(x; gamma) = 2 / (x (1-x)) * (1 - exp(-gamma (1-x))) / (1 - exp(-gamma)).
    The neutral limit is 2/x. The factor 2 cancels after the spectrum is
    normalised, but the unnormalised counts must keep the same scale for
    every selection coefficient.
    """
    x = np.asarray(x, dtype=float)
    return 2.0 / (x * (1.0 - x)) * selection_ratio(x, scaled_s)


def frequency_grid():
    """Nodes dense near 0 and 1, where the frequency density is steep."""
    t = np.linspace(0.0, 1.0, 20001)
    # Cosine spacing clusters points at both ends; drop the exact endpoints.
    x = 0.5 * (1.0 - np.cos(np.pi * t))
    return x[1:-1]


def unnormalized_counts(s, ne, n, grid):
    """Expected polymorphic counts E[xi_i | s], not yet normalised."""
    gamma = 4.0 * ne * s
    dens = stationary_density(grid, gamma)
    weights = np.empty(n - 1, dtype=float)
    for i in range(1, n):
        log_binom = math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
        binom = np.exp(log_binom + i * np.log(grid) + (n - i) * np.log(1.0 - grid))
        weights[i - 1] = float(np.trapezoid(binom * dens, grid))
    return weights


def neutral_sfs(n):
    w = np.array([1.0 / i for i in range(1, n)], dtype=float)
    return w / w.sum()


def dfe_log_grid():
    # Log spacing resolves the gamma singularity at s = 0. The lower end is
    # far below the nearly neutral boundary at Ne = 10,000.
    return np.logspace(-16, -1, 481)


def dfe_sfs(shape, mean, ne, n):
    """Mix unnormalised counts over the DFE, then normalise once."""
    grid = frequency_grid()
    s_grid = dfe_log_grid()
    pdf = gamma_pdf(s_grid, shape, mean)
    counts = np.vstack([unnormalized_counts(-s_abs, ne, n, grid) for s_abs in s_grid])
    mixed = np.trapezoid(counts * pdf[:, None], s_grid, axis=0)
    total = float(mixed.sum())
    if not np.isfinite(total) or total <= 0.0:
        raise SystemExit("DFE spectrum integral failed")
    return mixed / total


def gamma_cdf(x, shape, mean):
    """Regularised lower incomplete-gamma CDF of a gamma law with given mean."""
    if x <= 0.0:
        return 0.0
    scale = mean / shape
    z = x / scale
    # Series for the lower incomplete gamma, stable for the small arguments
    # used by the nearly neutral cutoffs in this figure.
    term = 1.0 / shape
    total = term
    for k in range(1, 10000):
        term *= z / (shape + k)
        total += term
        if abs(term) < 1e-18 * abs(total):
            break
    else:
        raise SystemExit("gamma CDF series did not converge")
    return float(math.exp(shape * math.log(z) - z + math.log(total) - math.lgamma(shape)))


def nearly_neutral_share(shape, mean, ne):
    """P(|4 Ne s| < 1) = P(|s| < 1/(4 Ne)) under the deleterious gamma DFE."""
    cutoff = 1.0 / (4.0 * ne)
    return gamma_cdf(cutoff, shape, mean)


def save_deterministic(fig, path_noext):
    probs = bs.check(fig)
    if probs:
        raise SystemExit("figure check failed for %s:\n  %s" % (path_noext, "\n  ".join(probs)))
    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path_noext)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig03_4_dfe_spectrum_nearly_neutral"

    fig = plt.figure(figsize=(176 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.60, 0.16, 0.36, 0.72])

    counts = np.arange(1, N_SAMPLE)
    neu = neutral_sfs(N_SAMPLE)
    sel = dfe_sfs(SHAPE_A, MEAN_S, NE_SFS, N_SAMPLE)
    width = 0.38
    ax_a.bar(counts - width / 2.0, neu, width=width, color=bs.BLUE, label="neutral", zorder=2)
    ax_a.bar(counts + width / 2.0, sel, width=width, color=bs.ORANGE, label="gamma DFE", zorder=2)
    print("Figure 3.5 unfolded SFS, n=20, Ne=10,000, gamma shape 0.23, mean |s|=0.001")
    print("  neutral singleton share %.4f" % float(neu[0]))
    print("  selected singleton share %.4f" % float(sel[0]))
    print("  neutral count-10 share %.4f" % float(neu[9]))
    print("  selected count-10 share %.4f" % float(sel[9]))

    ax_a.set_xlim(0.3, 19.7)
    ax_a.set_ylim(0.0, 0.62)
    ax_a.set_xticks([1, 5, 10, 15, 19])
    ax_a.set_xlabel("Derived allele count in a sample of 20")
    ax_a.set_ylabel("Expected share of polymorphic sites")
    ax_a.legend(loc="upper right", frameon=False, fontsize=7, handlelength=1.4)

    ne = np.logspace(3, 7, 81)
    print("Figure 3.5 nearly neutral share |4 Ne s| < 1, mean |s| = 0.001")
    for shape, col, lab in (
        (SHAPE_A, bs.RED, "shape 0.23"),
        (SHAPE_B, bs.PURPLE, "shape 0.40"),
    ):
        shares = np.array([nearly_neutral_share(shape, MEAN_S, n) for n in ne])
        ax_b.plot(ne, shares, color=col, lw=1.5, label=lab)
        for n in (1e3, 1e4, 1e5, 1e6, 1e7):
            print("  shape %.2f Ne=%.0e  share=%.4f" % (shape, n, nearly_neutral_share(shape, MEAN_S, n)))

    ax_b.set_xscale("log")
    ax_b.set_xlim(7.0e2, 1.4e7)
    ax_b.set_ylim(-0.03, 1.05)
    ax_b.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7])
    ax_b.set_xticklabels(["1,000", "10,000", "100,000", "1e6", "1e7"])
    ax_b.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_b.minorticks_off()
    ax_b.set_xlabel("Effective population size Ne")
    ax_b.set_ylabel("Share of mutations with |4 Ne s| < 1")
    ax_b.legend(loc="upper right", frameon=False, fontsize=7, handlelength=2.2)

    for ax, lab in ((ax_a, "a"), (ax_b, "b")):
        ax.text(-0.18, 1.04, lab, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig03_4_dfe_spectrum_nearly_neutral")
    save_deterministic(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if "<dc:date>" in text:
        raise SystemExit("SVG still contains a date")


if __name__ == "__main__":
    main()
