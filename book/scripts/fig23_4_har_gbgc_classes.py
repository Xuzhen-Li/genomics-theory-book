"""Figure 23.4: human accelerated regions classified by gBGC and acceleration.

Usage: python -B fig23_4_har_gbgc_classes.py OUTDIR
No random numbers.

Panel (a) plots the 202 human accelerated regions classified by Kostka,
Hubisz, Siepel and Pollard (2012) Mol Biol Evol 29:1047-1057:
  154 acceleration without gBGC, 38 gBGC alone, 10 both.
Panel (b) is a schematic of why a weak-to-strong excess is not by itself
evidence of positive selection.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import bookstyle as bs

# Kostka et al. (2012), Table 1 and text: 154 Ca, 38 Cb, 10 Cab.
ROWS = [
    ("Acceleration,\nno gBGC", 154, bs.BLUE),
    ("gBGC alone", 38, bs.ORANGE),
    ("Acceleration\nand gBGC", 10, bs.GREEN),
]


def arrow(ax, p, q):
    ax.add_patch(FancyArrowPatch(
        p, q, arrowstyle="-|>", mutation_scale=9, color="#333333",
        lw=0.9, shrinkA=0, shrinkB=0, transform=ax.transAxes, zorder=4,
    ))


def box(ax, x, y, w, h, text, fc):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.02",
        fc=fc, ec="#333333", lw=0.6, transform=ax.transAxes, zorder=3,
    ))
    ax.text(
        x + w / 2, y + h / 2, text, ha="center", va="center",
        fontsize=7, color="#111111", transform=ax.transAxes, zorder=5,
        linespacing=1.25,
    )


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig23_4_har_gbgc_classes"

    fig = plt.figure(figsize=(176 * bs.MM, 88 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.20, 0.38, 0.68])
    ax_b = fig.add_axes([0.56, 0.08, 0.40, 0.84])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)
    ax_b.axis("off")

    labels = [r[0] for r in ROWS]
    values = [r[1] for r in ROWS]
    colors = [r[2] for r in ROWS]
    x = list(range(len(ROWS)))
    ax_a.bar(x, values, color=colors, width=0.68, zorder=2)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(labels)
    ax_a.set_ylabel("Human accelerated regions")
    ax_a.set_ylim(0, 190)
    ax_a.set_yticks([0, 40, 80, 120, 160])
    for xi, val in zip(x, values):
        ax_a.text(xi, val + 4, str(val), ha="center", va="bottom",
                  fontsize=7, color="#000000")
    print("Figure 23.4 HAR classes")
    for name, val, _ in ROWS:
        print("  %s %d" % (name.replace("\n", " "), val))

    box(ax_b, 0.10, 0.78, 0.80, 0.16,
        "AT/GC heterozygote\nat a conversion tract", bs.BLUE_BG)
    box(ax_b, 0.10, 0.52, 0.80, 0.16,
        "Repair favours G or C\nGC allele transmitted more often", bs.RED_BG)
    box(ax_b, 0.10, 0.26, 0.80, 0.16,
        "Weak-to-strong excess\nand faster substitution", "#DDF2EC")
    box(ax_b, 0.10, 0.02, 0.80, 0.16,
        "Looks like selection\ncan fix deleterious GC alleles", bs.GREY_LIGHT)
    # pad=0, so arrows start and end on the drawn box edges.
    arrow(ax_b, (0.50, 0.78), (0.50, 0.68))
    arrow(ax_b, (0.50, 0.52), (0.50, 0.42))
    arrow(ax_b, (0.50, 0.26), (0.50, 0.18))
    print("Figure 23.4b schematic drawn")

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.04, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig23_4_har_gbgc_classes")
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
