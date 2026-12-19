"""Figure 14.4: PCA of isolation by distance produces sinusoidal axes.

Usage: python -B fig14_4_pca_ibd_sinusoids.py OUTDIR
Random seed 20261126.

A one-dimensional habitat is sampled under isolation by distance.
Allele frequencies vary smoothly with position. PCA of the centred
genotype matrix then recovers sine and cosine functions of position
(Novembre and Stephens 2008), and PC1 against PC2 is an arch rather
than two discrete clouds. Uneven sampling changes the spacing of
points along those axes. A two-population sample is shown as a contrast.

The simulation is schematic: 240 haploid genomes, 800 loci, frequencies
built from a Gaussian random field with length scale 0.35 on the unit
interval. It is not a fit to a published genotype matrix.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

SEED = 20261126
N = 240
L = 800
LENGTH = 0.35


def spatial_frequencies(x, rng):
    """Smooth allele frequencies on the unit interval, clipped to (0.05, 0.95)."""
    # Squared-exponential field via a cosine basis with decaying amplitudes.
    k = np.arange(1, 25)
    amp = np.exp(-0.5 * (k * LENGTH * np.pi) ** 2)
    phase = rng.uniform(0, 2 * np.pi, size=(L, k.size))
    coef = rng.normal(size=(L, k.size)) * amp
    # p_l(x) = 0.5 + sum_k coef * cos(2 pi k x + phase)
    waves = np.cos(2 * np.pi * x[None, :, None] * k[None, None, :] + phase[:, None, :])
    p = 0.5 + 0.28 * np.einsum("lk,lnk->ln", coef, waves)
    return np.clip(p, 0.05, 0.95)


def genotypes(p, rng):
    return (rng.random(p.shape) < p).astype(float)


def pca_scores(g):
    """PCA of loci-by-individuals genotypes after centring each locus."""
    x = g - g.mean(axis=1, keepdims=True)
    # individuals as rows
    m = x.T
    m = m - m.mean(axis=0, keepdims=True)
    u, s, vt = np.linalg.svd(m, full_matrices=False)
    scores = u[:, :2] * s[:2]
    var = (s ** 2) / np.sum(s ** 2)
    return scores, var


def two_population(rng):
    n = N // 2
    p1 = rng.uniform(0.15, 0.85, size=L)
    # Mean FST-like shift: second population frequencies moved toward 0 or 1.
    delta = rng.choice([-1.0, 1.0], size=L) * 0.18
    p2 = np.clip(p1 + delta, 0.05, 0.95)
    g1 = (rng.random((L, n)) < p1[:, None]).astype(float)
    g2 = (rng.random((L, n)) < p2[:, None]).astype(float)
    g = np.concatenate([g1, g2], axis=1)
    labels = np.array([0] * n + [1] * n)
    return g, labels


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    rng = np.random.default_rng(SEED)

    x = np.linspace(0.02, 0.98, N)
    p = spatial_frequencies(x, rng)
    g = genotypes(p, rng)
    scores, var = pca_scores(g)
    # Orient PC1 so that it increases with position on average.
    if np.corrcoef(x, scores[:, 0])[0, 1] < 0:
        scores[:, 0] *= -1
    r1 = np.corrcoef(x, scores[:, 0])[0, 1]
    # PC2 should be closer to a cosine / quadratic of position.
    r2 = np.corrcoef(x, scores[:, 1])[0, 1]
    print("even sampling: var PC1=%.4f PC2=%.4f corr(x,PC1)=%.3f corr(x,PC2)=%.3f" % (
        var[0], var[1], r1, r2))

    # Uneven sampling: 70% of individuals drawn from the left third.
    n_left = int(0.70 * N)
    n_rest = N - n_left
    x_left = rng.uniform(0.02, 0.34, size=n_left)
    x_rest = rng.uniform(0.34, 0.98, size=n_rest)
    x_u = np.concatenate([x_left, x_rest])
    order = np.argsort(x_u)
    x_u = x_u[order]
    p_u = spatial_frequencies(x_u, rng)
    g_u = genotypes(p_u, rng)
    scores_u, var_u = pca_scores(g_u)
    if np.corrcoef(x_u, scores_u[:, 0])[0, 1] < 0:
        scores_u[:, 0] *= -1
    print("uneven sampling: var PC1=%.4f PC2=%.4f corr(x,PC1)=%.3f" % (
        var_u[0], var_u[1], np.corrcoef(x_u, scores_u[:, 0])[0, 1]))

    g2, lab = two_population(rng)
    scores_2, var_2 = pca_scores(g2)
    print("two populations: var PC1=%.4f PC2=%.4f" % (var_2[0], var_2[1]))

    fig = plt.figure(figsize=(180 * bs.MM, 122 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.58, 0.38, 0.34])
    ax_b = fig.add_axes([0.60, 0.58, 0.34, 0.34])
    ax_c = fig.add_axes([0.10, 0.12, 0.38, 0.34])
    ax_d = fig.add_axes([0.60, 0.12, 0.34, 0.34])

    ax_a.plot(x, scores[:, 0], "o", color=bs.BLUE, ms=2.4, label="PC1")
    ax_a.plot(x, scores[:, 1], "o", color=bs.ORANGE, ms=2.4, label="PC2")
    ax_a.set_xlabel("Position on a linear habitat")
    ax_a.set_ylabel("PC score")
    ax_a.set_xlim(-0.02, 1.02)
    ymin = min(scores[:, 0].min(), scores[:, 1].min())
    ymax = max(scores[:, 0].max(), scores[:, 1].max())
    pad = 0.12 * (ymax - ymin)
    # Extra headroom so the legend sits above the left-hand scores.
    ax_a.set_ylim(ymin - pad, ymax + pad + 1.6)
    ax_a.legend(frameon=False, loc="upper left", fontsize=7)

    bins = [
        (x < 0.34, bs.BLUE, "left third"),
        ((x >= 0.34) & (x < 0.67), bs.GREEN, "middle third"),
        (x >= 0.67, bs.ORANGE, "right third"),
    ]
    for mask, col, name in bins:
        ax_b.scatter(scores[mask, 0], scores[mask, 1], s=10, color=col, linewidths=0, label=name)
    ax_b.set_xlabel("PC1")
    ax_b.set_ylabel("PC2")
    ax_b.legend(frameon=False, loc="upper center", fontsize=6.5, bbox_to_anchor=(0.50, 1.02), ncol=3)
    bx = scores[:, 0]
    by = scores[:, 1]
    ax_b.set_xlim(bx.min() - 0.12 * (bx.max() - bx.min()), bx.max() + 0.12 * (bx.max() - bx.min()))
    ax_b.set_ylim(by.min() - 0.12 * (by.max() - by.min()), by.max() + 0.12 * (by.max() - by.min()))

    ax_c.plot(x_u, scores_u[:, 0], "o", color=bs.BLUE, ms=2.4, label="PC1")
    ax_c.plot(x_u, scores_u[:, 1], "o", color=bs.ORANGE, ms=2.4, label="PC2")
    ax_c.axvspan(0.02, 0.34, color=bs.GREY_LIGHT, zorder=0)
    ax_c.set_xlabel("Position, 70% of samples from the left third")
    ax_c.set_ylabel("PC score")
    ax_c.set_xlim(-0.02, 1.02)
    ymin = min(scores_u[:, 0].min(), scores_u[:, 1].min())
    ymax = max(scores_u[:, 0].max(), scores_u[:, 1].max())
    pad = 0.12 * (ymax - ymin)
    ax_c.set_ylim(ymin - pad, ymax + pad)
    ax_c.legend(frameon=False, loc="lower right", fontsize=7)

    ax_d.scatter(scores_2[lab == 0, 0], scores_2[lab == 0, 1], s=10, color=bs.BLUE,
                 linewidths=0, label="population 1")
    ax_d.scatter(scores_2[lab == 1, 0], scores_2[lab == 1, 1], s=10, color=bs.ORANGE,
                 linewidths=0, label="population 2")
    ax_d.set_xlabel("PC1")
    ax_d.set_ylabel("PC2")
    bx = scores_2[:, 0]
    by = scores_2[:, 1]
    ax_d.set_xlim(bx.min() - 0.14 * (bx.max() - bx.min()), bx.max() + 0.14 * (bx.max() - bx.min()))
    # Extra headroom so the legend sits above both clouds, in the empty centre.
    ax_d.set_ylim(by.min() - 0.16 * (by.max() - by.min()), by.max() + 0.16 * (by.max() - by.min()) + 1.8)
    ax_d.legend(frameon=False, loc="upper center", fontsize=7)

    for ax, panel in ((ax_a, "a"), (ax_b, "b"), (ax_c, "c"), (ax_d, "d")):
        ax.text(-0.18, 1.06, panel, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

    bs.save(fig, os.path.join(out, "fig14_4_pca_ibd_sinusoids"))


if __name__ == "__main__":
    main()
