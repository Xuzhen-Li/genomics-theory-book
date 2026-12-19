"""Figure 3.5: deleterious site-frequency spectra and the nearly neutral share.

Usage: python -B fig03_4_dfe_spectrum_nearly_neutral.py OUTDIR
No random numbers.

Panel (a) plots the expected unfolded site-frequency spectrum in a sample of
20 chromosomes. The neutral spectrum uses the infinite-sites weights 1/i.
The selected spectra mix those weights with the diffusion density of a
derived allele under genic selection, averaged over a gamma distribution of
deleterious effects with mean |s| = 0.001 and shape 0.23, at Ne = 10,000.
The selected spectrum is shifted toward rare alleles. This is a computed
illustration of the contrast used in DFE inference, not a fitted data set.

Panel (b) plots the share of new deleterious mutations with |4 Ne s| < 1
under gamma distributions with shapes 0.23 and 0.40 and the same mean
|s| = 0.001. The share falls as Ne rises, and it falls more slowly for the
smaller shape, which places more mass near neutrality.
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


def stationary_density(x, scaled_s):
    """Unnormalised density of derived-allele frequency under genic selection.

    scaled_s is 4 Ne s. The neutral limit is proportional to 1/x for the
    infinite-sites sojourn, which is the form used for the neutral spectrum.
    """
    x = np.asarray(x, dtype=float)
    if abs(scaled_s) < 1e-10:
        return 1.0 / x
    # Wright density for genic selection, written to stay finite near 0 and 1.
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        num = 1.0 - np.exp(-scaled_s * (1.0 - x))
        den = x * (1.0 - x) * (1.0 - np.exp(-scaled_s))
        dens = num / den
    dens = np.where(np.isfinite(dens), dens, 0.0)
    return dens


def sample_sfs_for_s(s, ne, n):
    """Expected unfolded sample counts, normalised to sum to 1 over 1..n-1."""
    scaled = 4.0 * ne * s
    # Integrate the frequency density against binomial sampling.
    grid = np.linspace(1.0e-6, 1.0 - 1.0e-6, 4000)
    dens = stationary_density(grid, scaled)
    weights = []
    for i in range(1, n):
        # Binomial probability of i derived alleles, times the frequency density.
        log_binom = (
            math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
        )
        binom = np.exp(log_binom + i * np.log(grid) + (n - i) * np.log(1.0 - grid))
        weights.append(float(np.trapezoid(binom * dens, grid)))
    weights = np.asarray(weights, dtype=float)
    total = weights.sum()
    if total <= 0.0:
        weights = np.array([1.0 / i for i in range(1, n)], dtype=float)
        total = weights.sum()
    return weights / total


def neutral_sfs(n):
    w = np.array([1.0 / i for i in range(1, n)], dtype=float)
    return w / w.sum()


def dfe_sfs_trapz(shape, mean, ne, n):
    s_grid = np.logspace(-8, -1, 80)
    pdf = gamma_pdf(s_grid, shape, mean)
    mass = float(np.trapezoid(pdf, s_grid))
    pdf = pdf / mass
    spectra = np.vstack([sample_sfs_for_s(-s_abs, ne, n) for s_abs in s_grid])
    mixed = np.trapezoid(spectra * pdf[:, None], s_grid, axis=0)
    mixed = mixed / mixed.sum()
    return mixed


def nearly_neutral_share(shape, mean, ne):
    cutoff = 1.0 / (4.0 * ne)
    s_grid = np.logspace(-12, -1, 20000)
    pdf = gamma_pdf(s_grid, shape, mean)
    mass = float(np.trapezoid(pdf, s_grid))
    inside = s_grid <= cutoff
    if not np.any(inside):
        return 0.0
    return float(np.trapezoid(pdf[inside], s_grid[inside]) / mass)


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
    sel = dfe_sfs_trapz(SHAPE_A, MEAN_S, NE_SFS, N_SAMPLE)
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
    bs.save(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    if n_img:
        raise SystemExit("SVG is not pure vector")


if __name__ == "__main__":
    main()
