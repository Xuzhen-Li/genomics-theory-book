"""Figure 17.4: genome size, TE content, and criteria for co-option.

Usage: python -B fig17_4_genome_size_te_bursts.py OUTDIR
No random numbers.

Panel (a) plots published genome size against annotated transposable-element
or repeat content:
  Vitis vinifera, 487 Mb assembly, 41.4% repetitive/TE (Jaillon et al. 2007);
  Zea mays B73, 2.3 Gb, nearly 85% TE, plotted at 85% (Schnable et al. 2009);
  Hordeum vulgare Morex, 4.79 Gb assembly, 80.8% TE (Mascher et al. 2017);
  Ambystoma mexicanum, 32 Gb genome, 65.6% repetitive sequence of the
  contig assembly (Nowoshilow et al. 2018).
Annotation methods differ, so the points are a comparison of published
summaries, not a single reannotation.

Panel (b) lists four criteria used in the chapter before an insertion is
called co-opted rather than selfish or neutral.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import bookstyle as bs

# name, genome size Mb, TE or repeat %, colour, offset (dx, dy), ha, va
SPECIES = [
    ("V. vinifera", 487.0, 41.4, bs.PURPLE, (8, -11), "left", "top"),
    ("Z. mays", 2300.0, 85.0, bs.ORANGE, (8, 8), "left", "bottom"),
    ("H. vulgare", 4790.0, 80.8, bs.GREEN, (-8, -11), "right", "top"),
    ("A. mexicanum", 32000.0, 65.6, bs.BLUE, (-8, 8), "right", "bottom"),
]


def fix_svg_date(path):
    text = open(path, encoding="utf-8").read()
    if "<dc:date>" in text:
        old = text.split("<dc:date>")[1].split("</dc:date>")[0]
        text = text.replace(old, "2026-12-19T00:00:00")
        open(path, "w", encoding="utf-8").write(text)


def rbox(ax, x, y, w, h, fc, ec="#333333"):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.012,rounding_size=0.02",
        fc=fc, ec=ec, lw=0.6, transform=ax.transAxes, zorder=3,
    ))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig17_4_genome_size_te_bursts"

    fig = plt.figure(figsize=(176 * bs.MM, 92 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.16, 0.42, 0.72])
    ax_b = fig.add_axes([0.56, 0.08, 0.42, 0.84])

    print("Figure 17.4 genome size and TE or repeat content")
    for name, size, pct, colour, (dx, dy), ha, va in SPECIES:
        ax_a.scatter(
            [size], [pct], s=38, color=colour, zorder=3,
            edgecolors="#222222", linewidths=0.4,
        )
        ax_a.annotate(
            name,
            xy=(size, pct),
            xytext=(dx, dy),
            textcoords="offset points",
            fontsize=7.5,
            fontstyle="italic",
            color="#000000",
            ha=ha,
            va=va,
        )
        print("  %s  size=%.1f Mb  content=%.1f%%" % (name, size, pct))

    ax_a.set_xscale("log")
    ax_a.set_xlim(280, 52000)
    ax_a.set_ylim(28, 98)
    ax_a.set_xticks([500, 1000, 3000, 10000, 30000])
    ax_a.set_xticklabels(["500", "1,000", "3,000", "10,000", "30,000"])
    ax_a.set_yticks([30, 40, 50, 60, 70, 80, 90])
    ax_a.minorticks_off()
    ax_a.set_xlabel("Genome size (Mb)")
    ax_a.set_ylabel("Annotated TE or repeat content (%)")

    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)
    ax_b.axis("off")
    boxes = [
        (0.04, 0.76, bs.BLUE_BG, "Current use is not enough",
         "A later useful effect is exaptation.\nIt does not show that the insertion\nwas kept by selection for that role."),
        (0.04, 0.52, bs.GREY_LIGHT, "Assay activity is not function",
         "Reporter activity or an expression\nassociation can occur without\nevidence of current maintenance."),
        (0.04, 0.28, "#FDF3E7", "A few co-opted copies",
         "Domesticated insertions are known.\nThey remain a small share of the\ninsertion class."),
        (0.04, 0.04, bs.RED_BG, "Persistence can be selfish",
         "Inactive copies can remain by drift\nor weak selection long after they\nlose mobility."),
    ]
    for x, y, fc, title, body in boxes:
        rbox(ax_b, x, y, 0.92, 0.20, fc)
        ax_b.text(
            x + 0.04, y + 0.155, title,
            ha="left", va="top", fontsize=8, fontweight="bold",
            color="#111111", transform=ax_b.transAxes, zorder=5,
        )
        ax_b.text(
            x + 0.04, y + 0.105, body,
            ha="left", va="top", fontsize=7, color="#111111",
            transform=ax_b.transAxes, zorder=5, linespacing=1.25,
        )
    print("Figure 17.4b co-option criteria drawn")

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.02, 1.02, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig17_4_genome_size_te_bursts")
    bs.save(fig, path)
    fix_svg_date(path + ".svg")


if __name__ == "__main__":
    main()
