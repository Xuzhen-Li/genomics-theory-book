"""Figure 27.4: pairwise and higher-order snowball of incompatibilities.

Usage: python -B fig27_4_higher_order_snowball.py OUTDIR
No random numbers.

After K substitutions have separated two lineages, the number of distinct
n-locus sets among those substitutions is the binomial coefficient
    C(K, n) = K! / (n! (K - n)!)
Orr 1995, Genetics 139:1805-1813, DOI 10.1093/genetics/139.4.1805, argued that
pairwise incompatibilities can grow with the square of divergence, and that
complex incompatibilities among three or more loci are easier to evolve than
a purely pairwise count suggests, because more combinations become available.

Panel (a). C(K, 2), C(K, 3) and C(K, 4) for K from 0 to 40. The vertical
scale is logarithmic so that the three orders can be read on one axis.
Printed values are given at K = 10, 20, 30 and 40.

Panel (b). Expected number of incompatibilities if each n-locus set is
incompatible with a small probability p_n:
    E[I_n] = p_n * C(K, n)
The plotted probabilities are illustrative and much larger than the per-pair
probability of order 10^-6 estimated by Orr and Turelli 2001, so that the
curvature is visible:
    p2 = 1.0e-3
    p3 = 2.0e-5
    p4 = 4.0e-7
A linear reference is scaled to match E[I_2] at K = 40.
"""
import math
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

K_MAX = 40
K_PRINT = (10, 20, 30, 40)
P2 = 1.0e-3
P3 = 2.0e-5
P4 = 4.0e-7


def comb(k, n):
    if k < n:
        return 0
    return math.comb(int(k), int(n))


def assert_svg(path):
    text = open(path, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if "dc:date" in text:
        raise SystemExit("SVG still contains dc:date")
    print("svg dc:date absent")


def save_figure(fig, path):
    probs = bs.check(fig)
    print("bookstyle.check", probs)
    if probs:
        raise SystemExit("figure check failed:\n  " + "\n  ".join(probs))
    fig.savefig(path + ".png", dpi=300)
    fig.savefig(path + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path)
    assert_svg(path + ".svg")


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig27_4_higher_order_snowball"

    assert comb(10, 2) == 45
    assert comb(10, 3) == 120
    assert comb(10, 4) == 210
    assert comb(40, 2) == 780
    assert comb(40, 3) == 9880
    assert comb(40, 4) == 91390

    K = np.arange(0, K_MAX + 1)
    c2 = np.array([comb(k, 2) for k in K], dtype=float)
    c3 = np.array([comb(k, 3) for k in K], dtype=float)
    c4 = np.array([comb(k, 4) for k in K], dtype=float)

    fig = plt.figure(figsize=(190 * bs.MM, 88 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.16, 0.38, 0.72])
    ax_b = fig.add_axes([0.59, 0.16, 0.37, 0.72])

    print("Figure 27.4 higher-order snowball")
    print("  panel a, binomial counts")
    for k in K_PRINT:
        print(
            "    K=%d  C(K,2)=%d  C(K,3)=%d  C(K,4)=%d"
            % (k, comb(k, 2), comb(k, 3), comb(k, 4))
        )

    # Log axis cannot show zero; start the curves at the first positive count.
    ax_a.plot(K[2:], c2[2:], color=bs.BLUE, lw=1.5, label="pairs, C(K, 2)")
    ax_a.plot(K[3:], c3[3:], color=bs.ORANGE, lw=1.5, ls="--", label="triples, C(K, 3)")
    ax_a.plot(K[4:], c4[4:], color=bs.GREEN, lw=1.5, ls="-.", label="quartets, C(K, 4)")
    ax_a.set_yscale("log")
    ax_a.set_xlim(0, 42)
    ax_a.set_ylim(0.7, 2.5e5)
    ax_a.set_xticks([0, 10, 20, 30, 40])
    ax_a.set_xlabel("Substitutions separating the lineages, K")
    ax_a.set_ylabel("Number of n-locus combinations")
    ax_a.legend(
        loc="upper left", bbox_to_anchor=(0.02, 0.98), frameon=True,
        fancybox=False, framealpha=1.0, edgecolor="none", facecolor="white",
        fontsize=7, handlelength=1.8, borderpad=0.3,
    )

    e2 = P2 * c2
    e3 = P3 * c3
    e4 = P4 * c4
    lin = (P2 * comb(K_MAX, 2) / K_MAX) * K
    print("  panel b, expected incompatibilities")
    print("    p2=%.1e  p3=%.1e  p4=%.1e" % (P2, P3, P4))
    for k in K_PRINT:
        print(
            "    K=%d  E2=%.4f  E3=%.4f  E4=%.4f  linear=%.4f"
            % (k, P2 * comb(k, 2), P3 * comb(k, 3), P4 * comb(k, 4),
               (P2 * comb(K_MAX, 2) / K_MAX) * k)
        )

    ax_b.plot(K, e2, color=bs.BLUE, lw=1.5, label="pairwise, p = 0.001")
    ax_b.plot(K, e3, color=bs.ORANGE, lw=1.5, ls="--", label="three-locus, p = 2e-5")
    ax_b.plot(K, e4, color=bs.GREEN, lw=1.5, ls="-.", label="four-locus, p = 4e-7")
    ax_b.plot(K, lin, color=bs.GREY_TXT, lw=1.1, ls=":", label="linear, matched at K = 40")
    ax_b.set_xlim(-0.8, 41.5)
    ax_b.set_ylim(-0.02, 0.95)
    ax_b.set_xticks([0, 10, 20, 30, 40])
    ax_b.set_xlabel("Substitutions separating the lineages, K")
    ax_b.set_ylabel("Expected incompatibilities")
    ax_b.legend(
        loc="upper left", bbox_to_anchor=(0.02, 0.98), frameon=True,
        fancybox=False, framealpha=1.0, edgecolor="none", facecolor="white",
        fontsize=7, handlelength=1.8, borderpad=0.3,
    )

    for ax, lab in ((ax_a, "a"), (ax_b, "b")):
        ax.text(-0.16, 1.04, lab, transform=ax.transAxes, fontsize=10,
                fontweight="bold", va="bottom")

    path = os.path.join(out, "fig27_4_higher_order_snowball")
    save_figure(fig, path)


if __name__ == "__main__":
    main()
