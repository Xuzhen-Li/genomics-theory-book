"""Figure 22.6: subgenome gene content and homoeolog-expression categories.

Usage: python -B fig22_6_subgenome_asymmetry.py OUTDIR
No random numbers.

Panel (a). Brassica rapa syntenic gene counts from Cheng, Wu, Fang et al.
2012, PLoS ONE 7:e36442, DOI 10.1371/journal.pone.0036442, Table 1 totals:
LF 10606, MF1 7037, MF2 6073. Ratios LF/MF1, LF/MF2 and MF1/MF2 are
computed from those counts.

Panel (b). Bread-wheat syntenic triad categories from Ramirez-Gonzalez,
Borrill, Lang et al. 2018, Science 361:eaar6089,
DOI 10.1126/science.aar6089: 72.5% balanced, 20.5% single-homoeolog
suppressed and 7.1% single-homoeolog dominant. Combined relative
abundance: A 33.06%, B 33.29%, D 33.65%.

Panel (c) is not used. The figure has two panels so that every printed
number can be checked against the cited tables.
"""
import os
import sys

import matplotlib.pyplot as plt
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

BRASSICA_LABELS = ["LF", "MF1", "MF2"]
BRASSICA_COUNTS = [10606, 7037, 6073]
WHEAT_LABELS = ["Balanced", "Suppressed", "Dominant"]
WHEAT_SHARES = [72.5, 20.5, 7.1]
WHEAT_SUB = ["A", "B", "D"]
WHEAT_ABUND = [33.06, 33.29, 33.65]


def assert_svg(path):
    text = open(path, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if "<dc:date>" in text or "dc:date" in text:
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
    plt.rcParams["svg.hashsalt"] = "fig22_6_subgenome_asymmetry"

    lf, mf1, mf2 = BRASSICA_COUNTS
    print("Figure 22.6 subgenome asymmetry")
    print("  Brassica counts LF %d  MF1 %d  MF2 %d" % (lf, mf1, mf2))
    print("  LF/MF1 %.3f" % (lf / mf1))
    print("  LF/MF2 %.3f" % (lf / mf2))
    print("  MF1/MF2 %.3f" % (mf1 / mf2))
    print("  wheat balanced %.1f  suppressed %.1f  dominant %.1f"
          % tuple(WHEAT_SHARES))
    print("  wheat abundance A %.2f  B %.2f  D %.2f" % tuple(WHEAT_ABUND))
    print("  wheat abundance sum %.2f" % sum(WHEAT_ABUND))

    fig = plt.figure(figsize=(176 * bs.MM, 92 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.18, 0.36, 0.70])
    ax_b = fig.add_axes([0.60, 0.18, 0.34, 0.70])

    x = list(range(len(BRASSICA_LABELS)))
    colors_a = [bs.BLUE, bs.ORANGE, bs.RED]
    ax_a.bar(x, BRASSICA_COUNTS, color=colors_a, width=0.68, zorder=2)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(BRASSICA_LABELS)
    ax_a.set_ylim(0, 14000)
    ax_a.set_ylabel("Syntenic genes")
    ax_a.set_xlabel("B. rapa subgenome")
    for xi, val in zip(x, BRASSICA_COUNTS):
        ax_a.text(xi, val + 280, "%d" % val, ha="center", va="bottom",
                  fontsize=7, color="#000000")
    ax_a.text(
        0.04, 0.97,
        "LF/MF1 = %.3f\nLF/MF2 = %.3f\nMF1/MF2 = %.3f"
        % (lf / mf1, lf / mf2, mf1 / mf2),
        transform=ax_a.transAxes, ha="left", va="top", fontsize=7,
        color="#000000",
    )

    y = list(range(len(WHEAT_LABELS)))
    colors_b = [bs.GREEN, bs.ORANGE, bs.BLUE]
    ax_b.barh(y, WHEAT_SHARES, color=colors_b, height=0.62, zorder=2)
    ax_b.set_yticks(y)
    ax_b.set_yticklabels(WHEAT_LABELS)
    ax_b.set_xlim(0, 108)
    ax_b.set_xlabel("Share of wheat syntenic triads (%)")
    for yi, val in zip(y, WHEAT_SHARES):
        ax_b.text(val + 1.8, yi, "%.1f%%" % val, va="center", ha="left",
                  fontsize=7, color="#000000")
    ax_b.text(
        0.98, 0.97,
        "Relative abundance\nA %.2f%%\nB %.2f%%\nD %.2f%%"
        % tuple(WHEAT_ABUND),
        transform=ax_b.transAxes, ha="right", va="top", fontsize=7,
        color="#000000",
    )

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.22, 1.04, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    save_figure(fig, os.path.join(out, "fig22_6_subgenome_asymmetry"))


if __name__ == "__main__":
    main()
