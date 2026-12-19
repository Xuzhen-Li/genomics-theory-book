"""Figure 22.5: short-deletion mechanism and biased gene loss after maize tetraploidy.

Usage: python -B fig22_5_short_deletion_bias.py OUTDIR
No random numbers.

All plotted values are taken from Woodhouse, Schnable, Pedersen, Lyons,
Lisch, Subramaniam and Freeling 2010, PLoS Biology 8:e1000409,
DOI 10.1371/journal.pbio.1000409.

Panel (a). Best-fit mixture of deletion-run lengths reported for the
under-fractionated homeolog: 80% one-gene deletions, 15% two-gene
deletions and 5% three-gene deletions.

Panel (b). Published bias ratios. Deleted shared genes on the
over-fractionated versus under-fractionated homeolog: 2.3. Mean
fractionation bias from gene counts on Zm-Zm syntenic lines: 1.5.
The same comparison in base pairs: 2.3. Sixteen fully flanked
intra-exon deletions were found; 15 of 16 (93.75%) sat on the
over-fractionated homeolog. Those exon gaps ranged from 5 bp to
178 bp, with mean 25.9 bp.
"""
import os
import sys

import matplotlib.pyplot as plt
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

RUN_LABELS = ["1 gene", "2 genes", "3 genes"]
RUN_SHARES = [80.0, 15.0, 5.0]
BIAS_LABELS = [
    "Deleted genes\nover / under",
    "Gene-count\nbias",
    "Base-pair\nbias",
]
BIAS_VALUES = [2.3, 1.5, 2.3]
EXON_GAPS_OVER = 15
EXON_GAPS_TOTAL = 16
EXON_GAP_MIN = 5
EXON_GAP_MAX = 178
EXON_GAP_MEAN = 25.9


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
    plt.rcParams["svg.hashsalt"] = "fig22_5_short_deletion_bias"

    exon_share = 100.0 * EXON_GAPS_OVER / EXON_GAPS_TOTAL
    print("Figure 22.5 short-deletion mechanism")
    print("  deletion-run shares: 1-gene %.1f%%  2-gene %.1f%%  3-gene %.1f%%"
          % tuple(RUN_SHARES))
    print("  deleted-gene bias %.1f" % BIAS_VALUES[0])
    print("  gene-count bias %.1f" % BIAS_VALUES[1])
    print("  base-pair bias %.1f" % BIAS_VALUES[2])
    print("  exon gaps on over-fractionated homeolog: %d/%d = %.2f%%"
          % (EXON_GAPS_OVER, EXON_GAPS_TOTAL, exon_share))
    print("  exon gap size: min %d bp  max %d bp  mean %.1f bp"
          % (EXON_GAP_MIN, EXON_GAP_MAX, EXON_GAP_MEAN))

    fig = plt.figure(figsize=(176 * bs.MM, 92 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.18, 0.36, 0.70])
    ax_b = fig.add_axes([0.60, 0.18, 0.34, 0.70])

    colors = [bs.BLUE, bs.ORANGE, bs.GREEN]
    x = list(range(len(RUN_LABELS)))
    ax_a.bar(x, RUN_SHARES, color=colors, width=0.68, zorder=2)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(RUN_LABELS)
    ax_a.set_ylim(0, 100)
    ax_a.set_ylabel("Share of deletion events (%)")
    ax_a.set_xlabel("Genes removed in one deletion run")
    for xi, val in zip(x, RUN_SHARES):
        ax_a.text(xi, val + 2.4, "%.0f%%" % val, ha="center", va="bottom",
                  fontsize=7, color="#000000")

    y = list(range(len(BIAS_LABELS)))
    ax_b.barh(y, BIAS_VALUES, color=bs.BLUE, height=0.62, zorder=2)
    ax_b.axvline(1.0, color="#333333", lw=0.8, ls="--", zorder=3)
    ax_b.set_yticks(y)
    ax_b.set_yticklabels(BIAS_LABELS)
    ax_b.set_xlim(0.0, 3.20)
    ax_b.set_xlabel("Bias ratio, over- / under-fractionated")
    for yi, val in zip(y, BIAS_VALUES):
        ax_b.text(val + 0.08, yi, "%.1f" % val, va="center", ha="left",
                  fontsize=7, color="#000000")

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.28, 1.04, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    save_figure(fig, os.path.join(out, "fig22_5_short_deletion_bias"))


if __name__ == "__main__":
    main()
