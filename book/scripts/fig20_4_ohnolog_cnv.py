"""Figure 20.4: copy-number variation of human ohnologs and other genes.

Usage: python -B fig20_4_ohnolog_cnv.py OUTDIR
No random numbers.

Panel (a) plots the share of genes whose whole coding sequence lies inside
a copy-number variant, from Makino and McLysaght (2010) PNAS 107:9270-9274:
  ohnologs 22.6% (1,648/7,294);
  all protein-coding genes 29.3% (6,136/20,907);
  small-scale duplicates 36.6% (3,306/9,027).
The dashed line marks the genome average of 29.3%.
Panel (b) states what the comparison shows.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

# Makino and McLysaght (2010).
ROWS = [
    ("Ohnologs", 22.6, "ohnolog"),
    ("All protein-coding genes", 29.3, "genome"),
    ("Small-scale duplicates", 36.6, "ssd"),
]
GENOME = 29.3


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig20_4_ohnolog_cnv"

    fig = plt.figure(figsize=(186 * bs.MM, 92 * bs.MM))
    ax_a = fig.add_axes([0.26, 0.18, 0.32, 0.70])
    ax_b = fig.add_axes([0.62, 0.08, 0.36, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    colors = {
        "ohnolog": bs.BLUE,
        "genome": bs.GREY_TXT,
        "ssd": bs.ORANGE,
    }
    y = list(range(len(ROWS)))[::-1]
    ax_a.barh(
        y, [r[1] for r in ROWS],
        color=[colors[r[2]] for r in ROWS],
        height=0.62, zorder=2,
    )
    ax_a.axvline(GENOME, color="#333333", lw=0.8, ls="--", zorder=3)
    ax_a.set_yticks(y)
    ax_a.set_yticklabels([r[0] for r in ROWS])
    ax_a.set_xlim(0, 52)
    ax_a.set_xlabel("Genes inside a copy-number variant (%)")
    ax_a.set_xticks([0, 10, 20, 29.3, 40, 50])
    ax_a.set_xticklabels(["0", "10", "20", "29.3", "40", "50"])
    for yi, (_, val, kind) in zip(y, ROWS):
        # Keep digits off the dashed genome-average line.
        if abs(val - GENOME) < 0.05:
            label_x = GENOME + 1.6
        elif val < GENOME:
            label_x = val + 1.2
        else:
            label_x = val + 1.2
        ax_a.text(label_x, yi, "%.1f" % val, va="center", ha="left",
                  fontsize=7, color="#000000")
    print("Figure 20.4 copy-number shares")
    for name, val, kind in ROWS:
        print("  %s %s %.1f" % (kind, name, val))

    bs.panel(
        ax_b, 0.04, 0.68, 0.92, 0.28,
        "Ohnologs vary less",
        "Ohnologs lie inside\na copy-number variant\nless often than the\ngenome average.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.36, 0.92, 0.28,
        "Duplicates vary more",
        "Small-scale duplicates\nlie inside a variant\nmore often than the\ngenome average.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.04, 0.92, 0.28,
        "A lasting dose constraint",
        "Whole-genome retention\nand later copy-number\nstasis point the same\nway.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )

    ax_a.text(-0.72, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.08, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig20_4_ohnolog_cnv")
    bs.save(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    text = text.replace(
        text.split("<dc:date>")[1].split("</dc:date>")[0],
        "2026-12-19T00:00:00",
    )
    open(svg, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
