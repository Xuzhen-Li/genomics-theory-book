"""Figure 29.4: checks required before a horizontal gene transfer call.

Usage: python -B fig29_4_hgt_call_criteria.py OUTDIR
No random numbers. Schematic only.

Panel (a) lists four alternative explanations that must be ruled out
before calling horizontal gene transfer:
  contamination (Koutsovoulos et al. 2016; Steinegger and Salzberg 2020);
  introgression from a close relative (vertical inheritance / hybridization);
  organelle DNA in the nucleus, NUMT/NUPT (Kleine et al. 2009);
  graft or parasite contact that moved DNA (Stegemann and Bock 2009;
  Yang et al. 2016).
A retained HGT call then requires phylogenetic nesting in the donor
lineage, physical linkage to recipient DNA, and absence from close
relatives of the recipient.

Panel (b) records three cautions: phylogeny alone is not enough;
synteny and assembly context help separate contaminants; differential
loss can mimic patchy distribution.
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


def alt_column(ax, x, w, title, cite, body, fc, ec):
    rbox(ax, x, 92.0, w, 42.0, fc, ec=ec)
    ax.text(
        fx(x + w / 2.0), fy(130.6), title,
        ha="center", va="top", fontsize=8, fontweight="bold",
        color="#111111", transform=ax.transAxes, zorder=5, linespacing=1.2,
    )
    ax.text(
        fx(x + w / 2.0), fy(121.4), cite,
        ha="center", va="top", fontsize=6.5, color="#222222",
        transform=ax.transAxes, zorder=5, linespacing=1.22,
    )
    ax.text(
        fx(x + w / 2.0), fy(108.6), body,
        ha="center", va="top", fontsize=7, color="#111111",
        transform=ax.transAxes, zorder=5, linespacing=1.25,
    )


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig29_4_hgt_call_criteria"

    fig = plt.figure(figsize=(W_MM * bs.MM, H_MM * bs.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.text(fx(4.0), fy(148.4), "a", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.6), fy(148.4),
        "Rule out other explanations before an HGT call",
        fontsize=8, fontweight="bold", va="top",
    )

    columns = [
        (
            "Contamination",
            "Koutsovoulos et al. 2016;\nSteinegger and Salzberg 2020",
            "DNA from another\norganism mixed into\nthe assembly",
            bs.RED_BG,
            bs.RED,
        ),
        (
            "Introgression",
            "Close relative of\nthe recipient",
            "Vertical inheritance\nor hybridization can\nmove the gene",
            bs.BLUE_BG,
            bs.BLUE,
        ),
        (
            "Organelle DNA",
            "Kleine et al. 2009",
            "NUMT or NUPT:\norganelle DNA now\nin the nucleus",
            bs.GREY_LIGHT,
            "#333333",
        ),
        (
            "Graft or parasite",
            "Stegemann and Bock 2009;\nYang et al. 2016",
            "Contact can move\nDNA between plants\nor from a parasite",
            "#FDF3E7",
            bs.ORANGE_TXT,
        ),
    ]
    col_w = 44.0
    lefts = [6.0, 54.0, 102.0, 150.0]
    for left, col in zip(lefts, columns):
        alt_column(ax, left, col_w, *col)
        arrow(ax, left + col_w / 2.0, 92.0, left + col_w / 2.0, 86.4)

    rbox(ax, 6.0, 54.0, 184.0, 31.6, "#EAF4EE", ec=bs.GREEN_TXT, lw=0.8)
    ax.text(
        fx(98.0), fy(82.4),
        "Retained HGT call: all three criteria",
        ha="center", va="top", fontsize=8, fontweight="bold",
        color="#111111", transform=ax.transAxes, zorder=5,
    )
    criteria = [
        (10.0, "Phylogenetic nesting\nin the donor lineage"),
        (70.0, "Physical linkage to\nrecipient DNA"),
        (130.0, "Absence from close\nrelatives of the recipient"),
    ]
    for x, label in criteria:
        rbox(ax, x, 57.2, 56.0, 16.4, "#FFFFFF", ec=bs.GREEN_TXT, lw=0.6, z=4)
        ax.text(
            fx(x + 28.0), fy(65.4), label,
            ha="center", va="center", fontsize=7, color="#111111",
            transform=ax.transAxes, zorder=5, linespacing=1.22,
        )

    ax.text(fx(4.0), fy(48.4), "b", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.6), fy(48.4), "Cautions when reading a transfer claim",
        fontsize=8, fontweight="bold", va="top",
    )

    notes = [
        (
            6.0,
            bs.BLUE_BG,
            bs.BLUE,
            "Phylogeny is not enough",
            "Phylogeny alone is not enough.\nA nested gene tree can still\ncome from contamination.",
        ),
        (
            70.0,
            bs.GREY_LIGHT,
            "#333333",
            "Assembly context",
            "Synteny and assembly context\nhelp separate contaminants\nfrom genes in recipient DNA.",
        ),
        (
            134.0,
            bs.RED_BG,
            bs.RED,
            "Patchy presence",
            "Differential loss can mimic\npatchy distribution among\nrelated species.",
        ),
    ]
    note_w, note_h, note_y = 56.0, 30.0, 8.0
    for x, fc, ec, title, body in notes:
        rbox(ax, x, note_y, note_w, note_h, fc, ec=ec, lw=0.7, z=3)
        ax.text(
            fx(x + 3.2), fy(note_y + note_h - 3.2), title,
            ha="left", va="top", fontsize=8, fontweight="bold",
            color="#111111", transform=ax.transAxes, zorder=5,
        )
        ax.text(
            fx(x + 3.2), fy(note_y + note_h - 10.4), body,
            ha="left", va="top", fontsize=7, color="#111111",
            transform=ax.transAxes, zorder=5, linespacing=1.28,
        )

    print("Figure 29.4 HGT call criteria")
    print("  alternatives: contamination; introgression; NUMT/NUPT; graft or parasite")
    print("  retained call: donor nesting; recipient linkage; absence from close relatives")
    print("  notes: phylogeny alone; synteny and assembly; differential loss")

    path = os.path.join(out, "fig29_4_hgt_call_criteria")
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
