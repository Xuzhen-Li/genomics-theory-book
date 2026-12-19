"""Figure 14.3: FST depends on within-population diversity; Jost's D need not.

Usage: python -B fig14_3_fst_heterozygosity_jost_d.py OUTDIR
No random numbers.

Panel (a) uses two equal populations that share no alleles. Each
population carries m equally frequent alleles, so HS = 1 - 1/m.
Nei's GST = (HT - HS) / HT then falls as HS rises, while Jost's
D = [n / (n - 1)] (HT - HS) / (1 - HS) stays at 1 (Jost 2008).
The dashed curve is Hedrick's maximum GST for k = 2 populations,
GST(max) = (1 - HS) / (1 + HS) (Hedrick 2005; Meirmans and Hedrick 2011).

Panel (b) uses biallelic loci. For two populations the mean frequency
of the more frequent allele is M. Jakobsson, Edge and Rosenberg (2013)
give the attainable range of FST as a function of M. The plotted
upper bound is that constraint: FST cannot reach 1 once M is away
from 0.5 in the direction that raises the frequency of the common allele
when populations are polymorphic. Values below are computed in this script.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs


def gst_d_private(m):
    """Two populations, m private alleles each, equal frequency 1/m."""
    hs = 1.0 - 1.0 / m
    # 2m alleles in the total population, each at frequency 1/(2m)
    ht = 1.0 - 2.0 * m * (1.0 / (2.0 * m)) ** 2
    gst = (ht - hs) / ht
    # Jost 2008, n = 2: D = 2 (HT - HS) / (1 - HS)
    d = 2.0 * (ht - hs) / (1.0 - hs)
    return hs, ht, gst, d


def hedrick_gst_max(hs, k=2):
    return (k - 1) * (1.0 - hs) / ((k - 1) + hs)


def biallelic_stats(p1, p2):
    h1 = 2.0 * p1 * (1.0 - p1)
    h2 = 2.0 * p2 * (1.0 - p2)
    hs = 0.5 * (h1 + h2)
    p = 0.5 * (p1 + p2)
    ht = 2.0 * p * (1.0 - p)
    gst = 0.0 if ht == 0 else (ht - hs) / ht
    d = 0.0 if hs == 1 else 2.0 * (ht - hs) / (1.0 - hs)
    return hs, gst, d


def max_gst_given_m(m_freq):
    """Maximum Nei GST for two equal biallelic populations with mean
    frequency M of the globally more frequent allele.

    Allele frequencies p1, p2 in [0, 1] with (p1 + p2) / 2 = M or 1 - M
    after relabelling. Search the feasible segment.
    """
    best = 0.0
    for target in (m_freq, 1.0 - m_freq):
        # p2 = 2*target - p1, both in [0, 1]
        lo = max(0.0, 2.0 * target - 1.0)
        hi = min(1.0, 2.0 * target)
        for p1 in np.linspace(lo, hi, 401):
            p2 = 2.0 * target - p1
            _, gst, _ = biallelic_stats(p1, p2)
            if gst > best:
                best = gst
    return best


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    ms = [1, 2, 4, 8, 16]
    rows = []
    print("Figure 14.3a private-allele series")
    for m in ms:
        hs, ht, gst, d = gst_d_private(m)
        gmax = hedrick_gst_max(hs)
        rows.append((m, hs, ht, gst, d, gmax))
        print("  m=%d HS=%.4f HT=%.4f GST=%.4f D=%.4f GST_max=%.4f" % (m, hs, ht, gst, d, gmax))

    print("Figure 14.3b biallelic examples")
    examples = [(0.50, 0.50), (0.60, 0.40), (0.90, 0.10), (0.99, 0.01), (1.00, 0.00)]
    for p1, p2 in examples:
        hs, gst, d = biallelic_stats(p1, p2)
        print("  p=(%.2f, %.2f) HS=%.4f GST=%.4f D=%.4f" % (p1, p2, hs, gst, d))

    m_grid = np.linspace(0.50, 0.99, 50)
    gst_cap = np.array([max_gst_given_m(m) for m in m_grid])
    print("Figure 14.3b GST cap at M=0.50, 0.75, 0.90, 0.95:")
    for m in (0.50, 0.75, 0.90, 0.95):
        print("  M=%.2f max GST=%.4f" % (m, max_gst_given_m(m)))

    fig = plt.figure(figsize=(178 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.40, 0.74])
    ax_b = fig.add_axes([0.58, 0.16, 0.38, 0.74])

    hs_curve = np.linspace(0.0, 0.96, 200)
    ax_a.plot(hs_curve, hedrick_gst_max(hs_curve), color=bs.GREY_TXT, lw=0.9, ls="--",
              label=r"max $G_{ST}=(1-H_S)/(1+H_S)$", zorder=2)
    ax_a.plot([r[1] for r in rows], [r[3] for r in rows], "o", color=bs.BLUE, ms=5.4,
              label=r"$G_{ST}$, no shared alleles", zorder=3)
    ax_a.plot([r[1] for r in rows], [r[4] for r in rows], "s-", color=bs.ORANGE, ms=4.6,
              lw=1.1, label=r"Jost's $D$, no shared alleles", zorder=3)
    ax_a.set_xlim(-0.04, 1.02)
    ax_a.set_ylim(-0.05, 1.08)
    ax_a.set_xticks([0.0, 0.25, 0.50, 0.75, 1.00])
    ax_a.set_yticks([0.0, 0.25, 0.50, 0.75, 1.00])
    ax_a.set_xlabel(r"Within-population diversity $H_S$")
    ax_a.set_ylabel("Differentiation")
    ax_a.legend(frameon=False, loc="center right", fontsize=6.5, borderaxespad=0.2)

    # Panel b: attainable GST versus M, plus three example loci.
    ax_b.plot(m_grid, gst_cap, color=bs.GREY_TXT, lw=1.0, label=r"maximum $G_{ST}$ given $M$")
    drawn = [
        ((0.50, 0.50), bs.GREEN, "identical, p=0.50"),
        ((0.90, 0.10), bs.BLUE, "p=0.90 and 0.10"),
        ((0.95, 0.55), bs.ORANGE, "p=0.95 and 0.55"),
        ((0.99, 0.81), bs.RED, "p=0.99 and 0.81"),
    ]
    print("Figure 14.3b plotted points")
    for (p1, p2), col, lab in drawn:
        hs, gst, d = biallelic_stats(p1, p2)
        m_obs = max(0.5 * (p1 + p2), 1.0 - 0.5 * (p1 + p2))
        ax_b.plot(m_obs, gst, "o", color=col, ms=5.5, label=lab, zorder=3)
        print("  %s M=%.3f GST=%.4f D=%.4f" % (lab, m_obs, gst, d))

    ax_b.set_xlim(0.47, 1.02)
    ax_b.set_ylim(-0.05, 1.08)
    ax_b.set_xticks([0.50, 0.60, 0.70, 0.80, 0.90, 1.00])
    ax_b.set_yticks([0.0, 0.25, 0.50, 0.75, 1.00])
    ax_b.set_xlabel(r"Frequency $M$ of the more frequent allele")
    ax_b.set_ylabel(r"$G_{ST}$")
    ax_b.legend(frameon=False, loc="upper right", fontsize=6.5, borderaxespad=0.2)

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.18, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    bs.save(fig, os.path.join(out, "fig14_3_fst_heterozygosity_jost_d"))


if __name__ == "__main__":
    main()
