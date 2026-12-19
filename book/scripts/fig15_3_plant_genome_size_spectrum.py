"""Figure 15.3: published 1C genome sizes spanning compact and giant plant genomes.

Usage: python -B fig15_3_plant_genome_size_spectrum.py OUTDIR
No random numbers.

Each point is a published haploid (1C) value, plotted on a log10 axis in
megabase pairs. The values come from different papers and methods
(flow cytometry or sequence assembly) and are not a single comparative
dataset. Sources are named in the chapter caption.
"""
import os
import sys

import matplotlib.pyplot as plt
import bookstyle as bs


# (label, 1C size in Mb, colour). Order is small to large, drawn bottom to top.
TAXA = [
    (r"$\it{Genlisea\ tuberosa}$", 61.0, bs.GREEN),
    (r"$\it{Genlisea\ aurea}$", 63.6, bs.GREEN),
    (r"$\it{Utricularia\ gibba}$", 82.0, bs.GREEN),
    (r"$\it{Arabidopsis\ thaliana}$", 125.0, bs.BLUE),
    (r"$\it{Vitis\ vinifera}$", 475.0, bs.BLUE),
    (r"$\it{Paris\ japonica}$", 148890.0, bs.ORANGE),
    (r"$\it{Tmesipteris\ oblanceolata}$", 160450.0, bs.RED),
]


def size_label(mb):
    if mb >= 1000:
        gbp = mb / 1000.0
        if abs(gbp - round(gbp)) < 1e-9:
            return "%d Gb" % int(round(gbp))
        return "%.2f Gb" % gbp
    if abs(mb - round(mb)) < 1e-9:
        return "%d Mb" % int(round(mb))
    return "%.1f Mb" % mb


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    fig = plt.figure(figsize=(176 * bs.MM, 108 * bs.MM))
    ax = fig.add_axes([0.30, 0.28, 0.64, 0.66])

    ys = list(range(len(TAXA)))
    print("Figure 15.3 published 1C sizes")
    for y, (lab, mb, col) in zip(ys, TAXA):
        ax.hlines(y, 30, mb, color=col, lw=1.2, zorder=2)
        ax.plot(mb, y, "o", color=col, ms=6.5, zorder=3)
        ax.text(mb * 1.18, y, size_label(mb), va="center", ha="left", fontsize=7, color="#111111")
        print("  %s  %.4g Mb" % (lab, mb))

    ax.set_xscale("log")
    ax.set_xlim(30, 8.0e5)
    ax.set_ylim(-0.7, len(TAXA) - 0.3)
    ax.set_yticks(ys)
    ax.set_yticklabels([t[0] for t in TAXA])
    ax.set_xticks([100, 1000, 10000, 100000])
    ax.set_xticklabels(["100 Mb", "1 Gb", "10 Gb", "100 Gb"])
    ax.minorticks_off()
    ax.set_xlabel("Haploid genome size (1C, log scale)")
    ax.tick_params(axis="y", length=0)
    ax.plot([], [], "o", color=bs.GREEN, ms=6.5, label="compact carnivorous genomes")
    ax.plot([], [], "o", color=bs.BLUE, ms=6.5, label="model plant and grapevine")
    ax.plot([], [], "o", color=bs.ORANGE, ms=6.5, label="largest angiosperm genome")
    ax.plot([], [], "o", color=bs.RED, ms=6.5, label="largest eukaryotic genome")
    ax.legend(
        frameon=False, loc="upper center", bbox_to_anchor=(0.50, -0.22),
        ncol=2, fontsize=7, handletextpad=0.4, columnspacing=1.2, borderaxespad=0.0,
    )

    bs.save(fig, os.path.join(out, "fig15_3_plant_genome_size_spectrum"))


if __name__ == "__main__":
    main()
