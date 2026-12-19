"""Figure 25.3: female meiotic centromere drive.

Usage: python -B fig25_3_female_meiosis_drive.py OUTDIR
No random numbers.

Panel (a) is a schematic of asymmetric female meiosis I in a heterozygote.
One bivalent carries a stronger homologue, with more CENP-A on a larger
satellite array, oriented toward the egg pole, and a weaker homologue
oriented toward the cortical, polar-body side (Chmátal et al. 2014;
Iwata-Otsubo et al. 2017).
Panel (b) is the published molecular sequence: CDC42 from the cortex
creates asymmetric tubulin tyrosination; the stronger centromere
recruits microtubule-destabilising factors, detaches from cortical
microtubules and is retained in the egg (Akera et al. 2017;
Akera, Trimm and Lampson 2019).
"""
import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch, Rectangle
import bookstyle as bs

W_MM = 176.0
H_MM = 102.0


def fx(mm):
    return mm / W_MM


def fy(mm):
    return mm / H_MM


def ellipse(ax, cx, cy, w, h, **kwargs):
    ax.add_patch(Ellipse((fx(cx), fy(cy)), fx(w), fy(h), **kwargs))


def rbox(ax, x, y, w, h, fc, ec="#333333", lw=0.7, z=2):
    ax.add_patch(FancyBboxPatch(
        (fx(x), fy(y)), fx(w), fy(h),
        boxstyle="round,pad=0,rounding_size=0.008",
        mutation_aspect=H_MM / W_MM,
        fc=fc, ec=ec, lw=lw, transform=ax.transAxes, zorder=z,
    ))


def arrow(ax, x1, y1, x2, y2, color="#333333"):
    ax.add_patch(FancyArrowPatch(
        (fx(x1), fy(y1)), (fx(x2), fy(y2)),
        arrowstyle="-|>", mutation_scale=8, lw=0.8, color=color,
        transform=ax.transAxes, zorder=4, shrinkA=0, shrinkB=0,
    ))


def chromatid_pair(ax, cx, cy, stronger):
    """One homologue: two sister chromatids and a sized centromere."""
    arm_w, arm_h, gap = 4.0, 1.8, 0.28
    top = cy + gap / 2.0
    lower = cy - gap / 2.0 - arm_h
    cen_w = 5.6 if stronger else 3.4
    left = cx - cen_w / 2.0 - arm_w
    right = cx + cen_w / 2.0
    for y in (top, lower):
        ax.add_patch(Rectangle(
            (fx(left), fy(y)), fx(arm_w), fy(arm_h),
            fc="#FFFFFF", ec="#333333", lw=0.55,
            transform=ax.transAxes, zorder=5,
        ))
        ax.add_patch(Rectangle(
            (fx(right), fy(y)), fx(arm_w), fy(arm_h),
            fc="#FFFFFF", ec="#333333", lw=0.55,
            transform=ax.transAxes, zorder=5,
        ))
    cen_fc = bs.BLUE if stronger else bs.ORANGE
    ax.add_patch(Rectangle(
        (fx(cx - cen_w / 2.0), fy(cy - 1.7)), fx(cen_w), fy(3.4),
        fc=cen_fc, ec="#333333", lw=0.55,
        transform=ax.transAxes, zorder=6,
    ))
    n_marks = 3 if stronger else 1
    span = cen_w - 1.8
    for i in range(n_marks):
        px = cx if n_marks == 1 else cx - span / 2.0 + span * i / (n_marks - 1)
        ellipse(
            ax, px, cy, 1.05, 1.05,
            fc=bs.RED, ec="#333333", lw=0.3,
            transform=ax.transAxes, zorder=7,
        )


def fibre(ax, x1, y1, x2, y2, color):
    ax.plot(
        [fx(x1), fx(x2)], [fy(y1), fy(y2)],
        color=color, lw=0.8, transform=ax.transAxes, zorder=4,
        solid_capstyle="round",
    )


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    fig = plt.figure(figsize=(W_MM * bs.MM, H_MM * bs.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.text(fx(4.0), fy(98.0), "a", fontsize=10, fontweight="bold", va="top")
    ax.text(fx(96.0), fy(98.0), "b", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.5), fy(98.0), "Asymmetric female meiosis I",
        fontsize=8, fontweight="bold", va="top",
    )
    ax.text(
        fx(102.5), fy(98.0), "Molecular steps of drive",
        fontsize=8, fontweight="bold", va="top",
    )

    # Oocyte. The polar body is not yet extruded at metaphase I.
    ellipse(
        ax, 50.0, 48.0, 54.0, 70.0,
        fc="#FFFFFF", ec="#333333", lw=1.0,
        transform=ax.transAxes, zorder=1,
    )
    ellipse(
        ax, 50.0, 48.0, 49.0, 64.5,
        fc=bs.RED_BG, ec="none", lw=0,
        transform=ax.transAxes, zorder=1,
    )
    ellipse(
        ax, 50.0, 45.2, 49.0, 58.0,
        fc=bs.BLUE_BG, ec="none", lw=0,
        transform=ax.transAxes, zorder=2,
    )

    ax.text(fx(50.0), fy(75.2), "cortex, polar-body side", ha="center",
            va="center", fontsize=7, transform=ax.transAxes, zorder=8)
    ax.text(fx(50.0), fy(18.6), "egg interior", ha="center", va="center",
            fontsize=7, transform=ax.transAxes, zorder=8)

    ellipse(
        ax, 50.0, 70.4, 3.2, 3.2,
        fc=bs.PURPLE, ec="#333333", lw=0.5,
        transform=ax.transAxes, zorder=6,
    )
    ellipse(
        ax, 50.0, 27.6, 3.2, 3.2,
        fc=bs.PURPLE, ec="#333333", lw=0.5,
        transform=ax.transAxes, zorder=6,
    )
    ax.text(fx(54.4), fy(70.4), "cortical pole", ha="left", va="center",
            fontsize=7, transform=ax.transAxes, zorder=8)
    ax.text(fx(54.4), fy(27.6), "egg pole", ha="left", va="center",
            fontsize=7, transform=ax.transAxes, zorder=8)

    # One bivalent: weaker homologue toward the cortex, stronger toward the egg.
    chromatid_pair(ax, 50.0, 58.6, stronger=False)
    chromatid_pair(ax, 50.0, 40.0, stronger=True)
    ax.plot(
        [fx(50.0), fx(50.0)], [fy(56.4), fy(42.2)],
        color="#333333", lw=0.7, transform=ax.transAxes, zorder=5,
    )
    fibre(ax, 50.0, 70.4, 50.0, 60.5, bs.ORANGE)
    fibre(ax, 50.0, 27.6, 50.0, 38.1, bs.BLUE)

    ax.text(fx(3.4), fy(58.6), "weaker\nhomologue", ha="left", va="center",
            fontsize=7, color=bs.ORANGE_TXT, transform=ax.transAxes, zorder=9)
    ax.text(fx(3.4), fy(40.0), "stronger\ncentromere", ha="left", va="center",
            fontsize=7, color=bs.BLUE, transform=ax.transAxes, zorder=9)
    ax.text(
        fx(78.4), fy(40.0), "more CENP-A\nlarger satellite",
        ha="left", va="center", fontsize=7, transform=ax.transAxes, zorder=9,
    )

    steps = [
        (78.4, bs.RED_BG, "CDC42 from the cortex"),
        (64.6, "#FFFFFF", "asymmetric tubulin tyrosination"),
        (48.4, bs.BLUE_BG, "stronger centromere recruits\nmicrotubule-destabilising factors"),
        (32.2, "#FFFFFF", "detaches from cortical microtubules"),
        (18.4, bs.BLUE_BG, "retained in the egg"),
    ]
    box_x, box_w, box_h = 100.0, 70.0, 10.2
    for y, fc, label in steps:
        rbox(ax, box_x, y, box_w, box_h, fc)
        ax.text(
            fx(box_x + box_w / 2.0), fy(y + box_h / 2.0), label,
            ha="center", va="center", fontsize=7.5,
            transform=ax.transAxes, zorder=5, linespacing=1.25,
        )
    for i in range(len(steps) - 1):
        y_top = steps[i][0]
        y_lower = steps[i + 1][0] + box_h
        arrow(ax, box_x + box_w / 2.0, y_top - 0.55, box_x + box_w / 2.0, y_lower + 0.55)

    print("Figure 25.3 schematic: female meiotic centromere drive")
    bs.save(fig, os.path.join(out, "fig25_3_female_meiosis_drive"))


if __name__ == "__main__":
    main()
