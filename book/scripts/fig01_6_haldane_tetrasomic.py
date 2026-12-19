"""Figure 1.6: Haldane's flexible-chromosome map relation and tetrasomic ratios.

Usage: python -B fig01_6_haldane_tetrasomic.py OUTDIR
No random numbers.

Panel (a). Haldane 1919, Journal of Genetics 8:299-309, derived for a
perfectly flexible chromosome that the recombination fraction equals the
sum of the probabilities of odd numbers of crossovers, and that this
fraction approaches 1/2 as distance grows. With map distance d in morgans
equal to the mean number of crossovers, that sum is
    r = (1 - exp(-2 d)) / 2.
The same value is recovered here by summing a Poisson series of odd
crossover counts and by the closed form. Morgan's linear rule r = d is
drawn only up to r = 1/2. Kosambi's 1943 formula is not plotted: the
paper text could not be retrieved for this figure.

Panel (b). Expected recessive percentages from Blakeslee, Belling and
Farnham 1920, Science 52:388-390, DOI 10.1126/science.52.1347.388,
PMID 17829955:
    diploid heterozygote selfed, 3:1, recessive share 1/4
    tetraploid duplex selfed, 35:1, recessive share 1/36
    tetraploid duplex backcrossed, 5:1, recessive share 1/6
    tetraploid simplex selfed, 3:1, recessive share 1/4
    tetraploid simplex backcrossed, 1:1, recessive share 1/2
"""
import math
import os
import sys

import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"


def haldane_closed(d):
    return 0.5 * (1.0 - np.exp(-2.0 * d))


def haldane_odd_sum(d, terms=80):
    """Sum Poisson probabilities of odd crossover counts; mean count = d."""
    mean = d
    total = 0.0
    term = math.exp(-mean)
    # k = 0 term is even; advance to k = 1, 3, 5, ...
    fact = 1.0
    pois = term
    for k in range(1, terms + 1):
        pois *= mean / k
        if k % 2 == 1:
            total += pois
    return total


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
    plt.rcParams["svg.hashsalt"] = "fig01_6_haldane_tetrasomic"

    distances = np.linspace(0.0, 2.0, 401)
    closed = haldane_closed(distances)
    odd = np.array([haldane_odd_sum(float(d)) for d in distances])
    if not np.allclose(closed, odd, atol=1e-12):
        raise SystemExit("closed form and odd-crossover sum disagree")

    print("Figure 1.6 Haldane map relation and tetrasomic ratios")
    for d in (0.05, 0.10, 0.20, 0.50, 1.00, 2.00):
        r = float(haldane_closed(d))
        print("  d = %.2f morgan  Haldane r = %.6f  Morgan linear r = %.6f"
              % (d, r, min(d, 0.5)))

    labels = [
        "Diploid\nself",
        "Duplex\nself",
        "Duplex\nbackcross",
        "Simplex\nself",
        "Simplex\nbackcross",
    ]
    ratios = [(3, 1), (35, 1), (5, 1), (3, 1), (1, 1)]
    recessive_pct = [100.0 * rec / (dom + rec) for dom, rec in ratios]
    for lab, (dom, rec), pct in zip(labels, ratios, recessive_pct):
        print("  %s: %d:%d  recessive share %.4f%%"
              % (lab.replace("\n", " "), dom, rec, pct))

    fig = plt.figure(figsize=(176 * bs.MM, 100 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.20, 0.36, 0.68])
    ax_b = fig.add_axes([0.60, 0.24, 0.34, 0.64])

    morgan_d = np.linspace(0.0, 0.5, 50)
    ax_a.plot(morgan_d, morgan_d, color=bs.ORANGE, lw=1.4, label="Morgan linear", zorder=3)
    ax_a.plot(distances, closed, color=bs.BLUE, lw=1.6, label="Haldane", zorder=4)
    ax_a.axhline(0.5, color="#333333", lw=0.8, ls="--", zorder=2)
    ax_a.set_xlim(0.0, 2.05)
    ax_a.set_ylim(0.0, 0.58)
    ax_a.set_xlabel("Map distance (morgan)")
    ax_a.set_ylabel("Recombination fraction")
    ax_a.legend(frameon=False, fontsize=7, loc="center right", handlelength=1.6,
                borderaxespad=0.6)

    x = list(range(len(labels)))
    colors = [bs.BLUE, bs.GREEN, bs.ORANGE, bs.BLUE, bs.PURPLE]
    ax_b.bar(x, recessive_pct, color=colors, width=0.68, zorder=2)
    ax_b.set_xticks(x)
    ax_b.set_xticklabels(labels, fontsize=6.5)
    ax_b.tick_params(axis="x", pad=2)
    ax_b.set_xlim(-0.55, 4.55)
    ax_b.set_ylim(0.0, 64.0)
    ax_b.set_ylabel("Expected recessive share (%)")
    for xi, val in zip(x, recessive_pct):
        ax_b.text(xi, val + 1.3, "%.2f" % val, ha="center", va="bottom",
                  fontsize=6.5, color="#000000")

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.22, 1.04, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    save_figure(fig, os.path.join(out, "fig01_6_haldane_tetrasomic"))


if __name__ == "__main__":
    main()
