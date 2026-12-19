"""Figure 28.3: intergenerational versus transgenerational exposure maps.

Usage: python -B fig28_3_inter_vs_transgenerational.py OUTDIR
No random numbers.

Panel (a) maps which generations are exposed in mammals and in plants.
A paternal or non-pregnant mammalian exposure reaches F0 and the F1 germ
cell or gamete; F2 is the first unexposed generation. A pregnant F0 also
exposes the F1 fetus and the F2 germline that forms inside that fetus, so
F3 is the first unexposed generation. In plants the F1 seed develops on
the exposed parent, so F2 is the first generation whose own germline was
not present during the F0 exposure.
Panel (b) states the three reading rules used to score those maps.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle
import bookstyle as bs

W_MM = 196.0
H_MM = 168.0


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


def gen_box(ax, x, y, w, h, label, exposed):
    if exposed:
        fc, ec = bs.RED_BG, bs.ORANGE
    else:
        fc, ec = bs.BLUE_BG, bs.BLUE
    rbox(ax, x, y, w, h, fc, ec=ec, lw=0.9)
    ax.text(
        fx(x + w / 2.0), fy(y + h / 2.0), label,
        ha="center", va="center", fontsize=7, color="#111111",
        transform=ax.transAxes, zorder=5, linespacing=1.22,
    )


def draw_column(ax, x, w, boxes, box_h, gap):
    ys = []
    y_top = boxes[0][0]
    for i, (_y_unused, label, exposed) in enumerate(boxes):
        y = y_top - i * (box_h + gap)
        ys.append(y)
        gen_box(ax, x, y, w, box_h, label, exposed)
    for i in range(len(boxes) - 1):
        y_from = ys[i]
        y_to = ys[i + 1] + box_h
        arrow(ax, x + w / 2.0, y_from, x + w / 2.0, y_to)
    return ys


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig28_3_inter_vs_transgenerational"

    fig = plt.figure(figsize=(W_MM * bs.MM, H_MM * bs.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.text(fx(4.0), fy(163.6), "a", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.6), fy(163.6), "Which generations were exposed",
        fontsize=8, fontweight="bold", va="top",
    )

    ax.text(
        fx(64.0), fy(155.4), "Mammals",
        ha="center", va="top", fontsize=8, fontweight="bold",
        transform=ax.transAxes,
    )
    ax.text(
        fx(160.0), fy(155.4), "Plants",
        ha="center", va="top", fontsize=8, fontweight="bold",
        transform=ax.transAxes,
    )

    col_w = 52.0
    box_h = 13.6
    gap = 5.2
    y0 = 128.8
    lefts = [8.0, 66.0, 134.0]
    headers = [
        "Paternal or\nnon-pregnant",
        "Pregnant F0",
        "Parent exposed",
    ]
    columns = [
        [
            (y0, "F0 exposed", True),
            (y0, "F1 gamete\nexposed", True),
            (y0, "F2 unexposed", False),
        ],
        [
            (y0, "F0 exposed", True),
            (y0, "F1 fetus\nexposed", True),
            (y0, "F2 germline\nexposed", True),
            (y0, "F3 unexposed", False),
        ],
        [
            (y0, "F0 parent\nexposed", True),
            (y0, "F1 seed on\nparent", True),
            (y0, "F2 germline\nunexposed", False),
        ],
    ]

    for left, header, boxes in zip(lefts, headers, columns):
        ax.text(
            fx(left + col_w / 2.0), fy(148.6), header,
            ha="center", va="top", fontsize=7, color="#111111",
            transform=ax.transAxes, linespacing=1.2,
        )
        draw_column(ax, left, col_w, boxes, box_h, gap)

    legend_y = 62.4
    ax.add_patch(Rectangle(
        (fx(8.0), fy(legend_y)), fx(5.2), fy(4.4),
        fc=bs.RED_BG, ec=bs.ORANGE, lw=0.8, transform=ax.transAxes, zorder=3,
    ))
    ax.text(
        fx(15.0), fy(legend_y + 2.2), "Exposed generation",
        ha="left", va="center", fontsize=7, color="#111111",
        transform=ax.transAxes,
    )
    ax.add_patch(Rectangle(
        (fx(62.0), fy(legend_y)), fx(5.2), fy(4.4),
        fc=bs.BLUE_BG, ec=bs.BLUE, lw=0.8, transform=ax.transAxes, zorder=3,
    ))
    ax.text(
        fx(69.0), fy(legend_y + 2.2), "Unexposed generation",
        ha="left", va="center", fontsize=7, color="#111111",
        transform=ax.transAxes,
    )

    ax.text(fx(4.0), fy(56.8), "b", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.6), fy(56.8), "How to read the scored generation",
        fontsize=8, fontweight="bold", va="top",
    )

    bs.panel(
        ax, 0.030, 0.068, 0.305, 0.210,
        "Intergenerational",
        "The scored generation\nwas itself exposed,\nincluding as a fetus,\nseed or gamete.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax, 0.348, 0.068, 0.305, 0.210,
        "Mammals",
        "Transgenerational: an\neffect that remains in F3\nafter a pregnant F0, or in\nF2 after a father or a\nnon-pregnant mother.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax, 0.666, 0.068, 0.305, 0.210,
        "Plants",
        "Transgenerational: an\neffect that remains in F2,\nafter the exposed parent\nand the F1 seed generation.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )

    print("Figure 28.3 intergenerational versus transgenerational maps")
    print("  mammals paternal or non-pregnant: F0 and F1 exposed; first unexposed F2")
    print("  mammals pregnant F0: F0, F1 and F2 exposed; first unexposed F3")
    print("  plants: F0 and F1 exposed; first unexposed germline F2")
    bs.save(fig, os.path.join(out, "fig28_3_inter_vs_transgenerational"))


if __name__ == "__main__":
    main()
