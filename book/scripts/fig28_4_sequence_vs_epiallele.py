"""Figure 28.4: separating a sequence change from a candidate epiallele.

Usage: python -B fig28_4_sequence_vs_epiallele.py OUTDIR
No random numbers.

Panel (a) is a decision path. Start from parents with little DNA-sequence
difference and contrasting methylation, as in Arabidopsis epiRILs. Remove
the inducing genotype, resequence, then follow methylation and phenotype
through unexposed generations, scoring male and female transmission
separately. The outcome is genetic confounding, a candidate pure
epiallele, or reconstruction after fertilisation.
Panel (b) records three reading notes for that path.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import bookstyle as bs

W_MM = 196.0
H_MM = 210.0


def fx(mm):
    return mm / W_MM


def fy(mm):
    return mm / H_MM


def rbox(ax, x, y, w, h, fc, ec="#333333", lw=0.7, z=3):
    ax.add_patch(FancyBboxPatch(
        (fx(x), fy(y)), fx(w), fy(h),
        boxstyle="round,pad=0,rounding_size=0.008",
        mutation_aspect=H_MM / W_MM,
        fc=fc, ec=ec, lw=lw, transform=ax.transAxes, zorder=z,
    ))


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch(
        (fx(x1), fy(y1)), (fx(x2), fy(y2)),
        arrowstyle="-|>", mutation_scale=8, lw=0.8, color="#333333",
        transform=ax.transAxes, zorder=4, shrinkA=0, shrinkB=0,
    ))


def step_box(ax, x, y, w, h, label, fc, ec):
    rbox(ax, x, y, w, h, fc, ec=ec, lw=0.8)
    ax.text(
        fx(x + w / 2.0), fy(y + h / 2.0), label,
        ha="center", va="center", fontsize=7, color="#111111",
        transform=ax.transAxes, zorder=5, linespacing=1.22,
    )


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig28_4_sequence_vs_epiallele"

    fig = plt.figure(figsize=(W_MM * bs.MM, H_MM * bs.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.text(fx(4.0), fy(205.6), "a", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.6), fy(205.6), "A path from methylation contrast to an epiallele call",
        fontsize=8, fontweight="bold", va="top",
    )

    steps = [
        (
            "1  Parents with little DNA-sequence difference\nand contrasting methylation, as in Arabidopsis epiRILs",
            bs.BLUE_BG, bs.BLUE,
        ),
        (
            "2  Remove the inducing genotype: backcross a ddm1 or met1\nparent to wild type and keep wild-type segregants",
            bs.GREY_LIGHT, "#333333",
        ),
        (
            "3  Resequence for SNPs, transposon insertions\nand structural variants",
            bs.GREY_LIGHT, "#333333",
        ),
        (
            "4  Follow methylation and the phenotype through unexposed\ngenerations; score male and female transmission separately",
            bs.GREY_LIGHT, "#333333",
        ),
    ]

    box_x, box_w, box_h, gap = 18.0, 160.0, 14.8, 5.0
    y = 182.0
    ys = []
    for label, fc, ec in steps:
        step_box(ax, box_x, y, box_w, box_h, label, fc, ec)
        ys.append(y)
        y -= box_h + gap

    for i in range(len(steps) - 1):
        arrow(ax, box_x + box_w / 2.0, ys[i], box_x + box_w / 2.0, ys[i + 1] + box_h)

    split_label_y = ys[-1] - 8.8
    ax.text(
        fx(box_x + box_w / 2.0), fy(split_label_y), "5  Split the outcome",
        ha="center", va="center", fontsize=7, fontweight="bold", color="#111111",
        transform=ax.transAxes,
    )
    arrow(ax, box_x + box_w / 2.0, ys[-1], box_x + box_w / 2.0, split_label_y + 3.4)

    outcomes = [
        (
            8.0,
            bs.RED_BG,
            bs.ORANGE,
            "Methylation tracks a linked\nsequence variant:\ngenetic confounding",
        ),
        (
            70.0,
            bs.BLUE_BG,
            bs.BLUE,
            "Methylation and phenotype\nsegregate with no sequence\nchange: candidate pure epiallele",
        ),
        (
            132.0,
            bs.GREY_LIGHT,
            "#333333",
            "State rebuilt each generation\nafter fertilisation:\nreconstruction, not persistence",
        ),
    ]
    out_w, out_h, out_y = 56.0, 22.4, 78.0
    mid_x = box_x + box_w / 2.0
    rail_y = out_y + out_h + 6.8
    arrow(ax, mid_x, split_label_y - 3.4, mid_x, rail_y)
    ax.plot(
        [fx(outcomes[0][0] + out_w / 2.0), fx(outcomes[2][0] + out_w / 2.0)],
        [fy(rail_y), fy(rail_y)],
        color="#333333", lw=0.8, transform=ax.transAxes, zorder=4,
        solid_capstyle="butt",
    )
    for x, fc, ec, label in outcomes:
        cx = x + out_w / 2.0
        arrow(ax, cx, rail_y, cx, out_y + out_h)
        step_box(ax, x, out_y, out_w, out_h, label, fc, ec)

    ax.text(fx(4.0), fy(70.4), "b", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.6), fy(70.4), "What the path is meant to separate",
        fontsize=8, fontweight="bold", va="top",
    )

    bs.panel(
        ax, 0.030, 0.098, 0.305, 0.195,
        "epiRILs",
        "epiRILs hold sequence\nnearly constant so\nmethylation differences\ncan be mapped.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax, 0.348, 0.098, 0.305, 0.195,
        "Linked sequence",
        "A linked transposon or SNP\ncan create a methylation\ndifference that is inherited\ngenetically.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax, 0.666, 0.098, 0.305, 0.195,
        "Unexposed generation",
        "An unexposed generation is\nrequired before a parental\nor seed effect is called\ntransgenerational.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )

    print("Figure 28.4 sequence change versus candidate epiallele")
    print("  path steps: 5")
    print("  outcomes: genetic confounding; candidate pure epiallele; reconstruction")
    bs.save(fig, os.path.join(out, "fig28_4_sequence_vs_epiallele"))


if __name__ == "__main__":
    main()
