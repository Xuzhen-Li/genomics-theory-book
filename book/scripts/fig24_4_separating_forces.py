"""Figure 24.4: separating mutation bias, translational selection and gBGC.

Usage: python -B fig24_4_separating_forces.py OUTDIR
No random numbers.

Panel (a) is a schematic of three forces that change synonymous codon
usage: mutation bias, translational selection and GC-biased gene
conversion. The drawing follows the distinctions used by Sharp, Emery
and Zeng (2010), Galtier et al. (2018) and Clement et al. (2017).
Panel (b) lists the observations that separate those forces: weakly
expressed genes for the mutational floor, a rise of preferred codons
with expression after local GC is controlled, and a split between
GC-conservative and GC-changing synonymous changes.
"""
import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import bookstyle as bs


def box(ax, x, y, w, h, title, body, fc):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
        fc=fc, ec="#333333", lw=0.7, transform=ax.transAxes, zorder=2,
    ))
    ax.text(x + w / 2, y + h - 0.028, title, ha="center", va="top",
            fontsize=8, fontweight="bold", color="#000000",
            transform=ax.transAxes, zorder=3)
    ax.text(x + w / 2, y + h - 0.078, body, ha="center", va="top",
            fontsize=7, color="#000000", transform=ax.transAxes,
            linespacing=1.30, zorder=3)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    fig = plt.figure(figsize=(176 * bs.MM, 96 * bs.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.text(0.025, 0.965, "a", fontsize=10, fontweight="bold", va="top")
    ax.text(0.025, 0.455, "b", fontsize=10, fontweight="bold", va="top")

    box(ax, 0.06, 0.58, 0.26, 0.32, "Mutation bias",
        "Sets codon mix in\nweakly expressed genes\nand differs among species",
        bs.GREY_LIGHT)
    box(ax, 0.37, 0.58, 0.26, 0.32, "Translational selection",
        "Favours codons matching\nabundant tRNAs, mainly\nin highly expressed genes",
        bs.BLUE_BG)
    box(ax, 0.68, 0.58, 0.26, 0.32, "GC-biased conversion",
        "Raises GC-ending codons\nwhere recombination and\ngBGC are strong",
        bs.RED_BG)

    box(ax, 0.06, 0.08, 0.26, 0.30, "Read the floor",
        "Codon use in weakly\nexpressed genes tracks\nmutation and base composition",
        "#FFFFFF")
    box(ax, 0.37, 0.08, 0.26, 0.30, "Control local GC",
        "Preferred-codon frequency\nrises with expression after\nlocal GC is controlled",
        "#FFFFFF")
    box(ax, 0.68, 0.08, 0.26, 0.30, "Split the changes",
        "GC-conservative changes\ntrack selection; GC-changing\nchanges also track gBGC",
        "#FFFFFF")

    print("Figure 24.4 schematic: mutation bias, translational selection and gBGC")
    bs.save(fig, os.path.join(out, "fig24_4_separating_forces"))


if __name__ == "__main__":
    main()
