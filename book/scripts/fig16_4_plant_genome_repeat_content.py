"""Figure 16.4: plant genome size against annotated repeat or TE content.

Usage: python -B fig16_4_plant_genome_repeat_content.py OUTDIR
No random numbers.

Genome sizes and repeat or transposable-element percentages are taken from
the genome papers cited in the chapter. Arabidopsis is plotted at the
published lower bound of "at least 10%". Maize is plotted at 85% for the
published statement "nearly 85%".
"""
import os
import sys

import matplotlib.pyplot as plt
import bookstyle as bs


# name, genome size Mb, repeat or TE %, colour, label offset (dx, dy) in points
SPECIES = [
    ("U. gibba", 82.0, 3.0, bs.GREEN, (0, 9), "center", "bottom"),
    ("A. thaliana", 125.0, 10.0, bs.BLUE, (8, -10), "left", "top"),
    ("V. vinifera", 494.87, 66.47, bs.PURPLE, (8, 8), "left", "bottom"),
    ("Z. mays", 2300.0, 85.0, bs.ORANGE, (0, 9), "center", "bottom"),
    ("T. aestivum", 14066.0, 84.7, bs.RED, (-8, -11), "right", "top"),
]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    plt.rcParams["svg.hashsalt"] = "fig16_4_plant_genome_repeat_content"

    fig = plt.figure(figsize=(160 * bs.MM, 92 * bs.MM))
    ax = fig.add_axes([0.14, 0.16, 0.80, 0.74])

    print("Figure 16.4 plant genome size and repeat content")
    for name, size, pct, colour, (dx, dy), ha, va in SPECIES:
        ax.scatter([size], [pct], s=36, color=colour, zorder=3, edgecolors="#222222", linewidths=0.4)
        ax.annotate(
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
        print("  %s  size=%.2f Mb  repeat=%.2f%%" % (name, size, pct))

    ax.set_xscale("log")
    ax.set_xlim(50, 30000)
    ax.set_ylim(0, 104)
    ax.set_xticks([100, 300, 1000, 3000, 10000])
    ax.set_xticklabels(["100", "300", "1,000", "3,000", "10,000"])
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.minorticks_off()
    ax.set_xlabel("Genome size (Mb)")
    ax.set_ylabel("Annotated repeats or transposable elements (%)")

    bs.save(fig, os.path.join(out, "fig16_4_plant_genome_repeat_content"))


if __name__ == "__main__":
    main()
