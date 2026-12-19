"""Figure 19.3: preservation routes after a gene duplicates.

Usage: python -B fig19_3_duplicate_fate_routes.py OUTDIR
No random numbers.

Panel (a) draws four short vertical flows:
  classical neofunctionalization / MDN (Ohno 1970; Hughes 1994 critique);
  innovation-amplification-divergence (Bergthorsson, Andersson and Roth 2007);
  DDC subfunctionalization (Force et al. 1999; Lynch and Force 2000);
  escape from adaptive conflict (Hughes 1994; Des Marais and Rausher 2008).
Panel (b) records three later findings: most copies are lost within a few
million years (Lynch and Conery 2000); survivors are often under purifying
selection from early on (Hughes 1994; Kondrashov et al. 2002); later
neofunctionalization can follow rapid subfunctionalization (He and Zhang 2005).
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import bookstyle as bs

W_MM = 196.0
H_MM = 152.0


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


def arrow(ax, x1, y1, x2, y2, color="#333333"):
    ax.add_patch(FancyArrowPatch(
        (fx(x1), fy(y1)), (fx(x2), fy(y2)),
        arrowstyle="-|>", mutation_scale=8, lw=0.8, color=color,
        transform=ax.transAxes, zorder=4, shrinkA=0, shrinkB=0,
    ))


def flow_column(ax, x, w, title, cite, steps, fc, ec):
    ax.text(
        fx(x + w / 2.0), fy(139.6), title,
        ha="center", va="top", fontsize=7.5, fontweight="bold",
        transform=ax.transAxes, linespacing=1.2, zorder=5,
    )
    ax.text(
        fx(x + w / 2.0), fy(129.4), cite,
        ha="center", va="top", fontsize=7, color="#222222",
        transform=ax.transAxes, linespacing=1.2, zorder=5,
    )
    box_h = 12.4
    gap = 4.0
    y_top = 118.6
    ys = []
    for i, label in enumerate(steps):
        y = y_top - (i + 1) * box_h - i * gap
        ys.append(y)
        rbox(ax, x, y, w, box_h, fc, ec=ec)
        ax.text(
            fx(x + w / 2.0), fy(y + box_h / 2.0), label,
            ha="center", va="center", fontsize=7, color="#111111",
            transform=ax.transAxes, zorder=5, linespacing=1.22,
        )
    for i in range(len(steps) - 1):
        y_from = ys[i]
        y_to = ys[i + 1] + box_h
        arrow(ax, x + w / 2.0, y_from, x + w / 2.0, y_to, color=ec)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig19_3_duplicate_fate_routes"

    fig = plt.figure(figsize=(W_MM * bs.MM, H_MM * bs.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.text(fx(4.0), fy(148.4), "a", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.6), fy(148.4), "Preservation routes after a gene duplicates",
        fontsize=8, fontweight="bold", va="top",
    )

    routes = [
        (
            "Classical neofunctionalization\n/ MDN",
            "Ohno 1970;\nHughes 1994 critique",
            [
                "Two copies after\nduplication",
                "Redundant copy is\nfree to change",
                "Usual fate: loss",
                "Rare new function",
            ],
            bs.BLUE_BG,
            bs.BLUE,
        ),
        (
            "Innovation–amplification–\ndivergence",
            "Bergthorsson, Andersson\nand Roth 2007",
            [
                "Ancestral side\nactivity",
                "Selection favours\nmore copies",
                "One copy improves\nthe new activity",
                "Extra copies can\nthen be lost",
            ],
            bs.GREY_LIGHT,
            bs.ORANGE,
        ),
        (
            "DDC\nsubfunctionalization",
            "Force et al. 1999;\nLynch and Force 2000",
            [
                "Two copies after\nduplication",
                "Complementary\ndegenerative losses",
                "Both copies become\nessential",
                "No new function\nrequired",
            ],
            bs.RED_BG,
            bs.RED,
        ),
        (
            "Escape from\nadaptive conflict",
            "Hughes 1994; Des Marais\nand Rausher 2008",
            [
                "One gene holds two\nconflicting functions",
                "Gene duplicates",
                "Each copy improves\none function",
                "Conflict is resolved",
            ],
            bs.GREY_LIGHT,
            bs.PURPLE,
        ),
    ]

    col_w = 44.0
    lefts = [6.0, 54.0, 102.0, 150.0]
    for left, route in zip(lefts, routes):
        flow_column(ax, left, col_w, *route)

    ax.text(fx(4.0), fy(50.6), "b", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.6), fy(50.6), "What later work added",
        fontsize=8, fontweight="bold", va="top",
    )

    notes = [
        (
            6.0,
            bs.BLUE_BG,
            bs.BLUE,
            "Most copies are lost",
            "Most copies are lost within\na few million years.\nLynch and Conery 2000.",
        ),
        (
            70.0,
            bs.RED_BG,
            bs.RED,
            "Survivors stay constrained",
            "Survivors are often under\npurifying selection from early on.\nHughes 1994; Kondrashov et al. 2002.",
        ),
        (
            134.0,
            bs.GREY_LIGHT,
            "#333333",
            "Mixed later fates",
            "Later neofunctionalization can\nfollow rapid subfunctionalization.\nHe and Zhang 2005.",
        ),
    ]
    note_w, note_h, note_y = 56.0, 28.0, 10.0
    for x, fc, ec, title, body in notes:
        rbox(ax, x, note_y, note_w, note_h, fc, ec=ec, lw=0.7, z=3)
        ax.text(
            fx(x + 3.2), fy(note_y + note_h - 3.4), title,
            ha="left", va="top", fontsize=8, fontweight="bold",
            color="#111111", transform=ax.transAxes, zorder=5,
        )
        ax.text(
            fx(x + 3.2), fy(note_y + note_h - 10.2), body,
            ha="left", va="top", fontsize=7, color="#111111",
            transform=ax.transAxes, zorder=5, linespacing=1.28,
        )

    print("Figure 19.3 duplicate-gene fate routes")
    print("  routes: classical MDN; IAD; DDC; escape from adaptive conflict")
    print("  notes: Lynch and Conery 2000; Hughes 1994 and Kondrashov 2002; He and Zhang 2005")
    bs.save(fig, os.path.join(out, "fig19_3_duplicate_fate_routes"))


if __name__ == "__main__":
    main()
