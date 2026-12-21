"""Figure 1.5: Mendel's seven monohybrid F2 counts against the 3:1 expectation.

Usage: python -B fig01_5_mendel_f2_counts.py OUTDIR
No random numbers.

Counts are taken from the Abbott and Fairbanks 2016 translation of Mendel
1866, Genetics 204:407-422, DOI 10.1534/genetics.116.195198, PMID 27729492:

    seed shape            5474 round, 1850 wrinkled, n = 7324
    cotyledon colour      6022 yellow, 2001 green, n = 8023
    seed-coat colour       705 coloured, 224 white, n = 929
    pod shape              882 inflated, 299 constricted, n = 1181
    unripe-pod colour      428 green, 152 yellow, n = 580
    flower position        651 axial, 207 terminal, n = 858
    stem length            787 tall, 277 dwarf, n = 1064

Panel (a) plots the observed dominant share against 3/4.
Panel (b) plots the one-degree-of-freedom chi-square of each count
against 3:1. The script prints every plotted number.
"""
import os
import sys

import matplotlib.pyplot as plt
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

TRAITS = [
    ("Shape", 5474, 1850),
    ("Cotyl.", 6022, 2001),
    ("Coat", 705, 224),
    ("Pod", 882, 299),
    ("Unripe", 428, 152),
    ("Flower", 651, 207),
    ("Stem", 787, 277),
]


def chi_square_3to1(dominant, recessive):
    n = dominant + recessive
    exp_d = 0.75 * n
    exp_r = 0.25 * n
    return (dominant - exp_d) ** 2 / exp_d + (recessive - exp_r) ** 2 / exp_r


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
    plt.rcParams["svg.hashsalt"] = "fig01_5_mendel_f2_counts"

    labels = []
    shares = []
    chis = []
    ratios = []
    totals = []
    sum_chi = 0.0
    pooled_d = 0
    pooled_r = 0
    print("Figure 1.5 Mendel F2 counts")
    for name, dominant, recessive in TRAITS:
        n = dominant + recessive
        share = dominant / n
        ratio = dominant / recessive
        chi = chi_square_3to1(dominant, recessive)
        labels.append(name)
        shares.append(100.0 * share)
        chis.append(chi)
        ratios.append(ratio)
        totals.append(n)
        sum_chi += chi
        pooled_d += dominant
        pooled_r += recessive
        print("  %s: dominant %d  recessive %d  n %d  ratio %.4f  dominant share %.4f  chi2 %.4f"
              % (name.replace("\n", " "), dominant, recessive, n, ratio, share, chi))
    pooled_n = pooled_d + pooled_r
    print("  pooled: dominant %d  recessive %d  n %d  ratio %.4f  sum of chi2 %.4f"
          % (pooled_d, pooled_r, pooled_n, pooled_d / pooled_r, sum_chi))

    fig = plt.figure(figsize=(176 * bs.MM, 96 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.18, 0.38, 0.70])
    ax_b = fig.add_axes([0.62, 0.18, 0.32, 0.70])

    x = list(range(len(labels)))
    ax_a.plot(x, shares, color=bs.BLUE, lw=0.8, zorder=2)
    ax_a.scatter(x, shares, s=28, color=bs.BLUE, zorder=4, clip_on=False)
    ax_a.axhline(75.0, color="#333333", lw=0.8, ls="--", zorder=3)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(labels, fontsize=7)
    ax_a.set_xlim(-0.55, 6.55)
    ax_a.set_ylim(72.8, 77.4)
    ax_a.set_ylabel("Dominant share (%)")
    ax_a.set_xlabel("Mendel's monohybrid F2")
    for xi, val in zip(x, shares):
        if abs(val - 75.0) < 0.20:
            ax_a.text(xi - 0.12, val + 0.38, "%.2f" % val, ha="right", va="bottom",
                      fontsize=6.5, color="#000000")
        elif val >= 75.0:
            ax_a.text(xi, val + 0.22, "%.2f" % val, ha="center", va="bottom",
                      fontsize=6.5, color="#000000")
        else:
            ax_a.text(xi, val - 0.28, "%.2f" % val, ha="center", va="top",
                      fontsize=6.5, color="#000000")

    ax_b.barh(x, chis, color=bs.ORANGE, height=0.62, zorder=2)
    ax_b.set_yticks(x)
    ax_b.set_yticklabels([lab.replace("\n", " ") for lab in labels], fontsize=6.5)
    ax_b.set_xlim(0.0, 0.92)
    ax_b.set_xlabel("Chi-square against 3:1")
    ax_b.invert_yaxis()
    for yi, val in zip(x, chis):
        ax_b.text(val + 0.025, yi, "%.3f" % val, va="center", ha="left",
                  fontsize=6.5, color="#000000")

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.28, 1.04, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    save_figure(fig, os.path.join(out, "fig01_5_mendel_f2_counts"))


if __name__ == "__main__":
    main()
