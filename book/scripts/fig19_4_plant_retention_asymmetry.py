"""Figure 19.4: plant whole-genome versus small-scale duplicate retention.

Usage: python -B fig19_4_plant_retention_asymmetry.py OUTDIR
No random numbers.

Panel (a) plots published Arabidopsis estimates from Maere, De Bodt, Raes
et al. (2005) PNAS 102:5454-5459. The three whole-genome duplications
account for about 90% of transcription factors, 92% of developmental genes
and 99% of kinases and signal-transduction genes created since Ks = 5,
about 350 million years. The transcription-factor bar is drawn at 90.
Panel (b) is the reciprocity reviewed by Freeling (2009) Annu Rev Plant
Biol 60:433-453: connected, dose-sensitive genes are more often kept after
paleotetraploidy and less often kept after tandem or transposed duplication.
The two boxes are a contrast, not a time sequence.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import bookstyle as bs

# Maere et al. (2005): shares of genes in each class created since Ks = 5.
# Transcription factors were reported as about 90%; the bar is drawn at 90.
ROWS = [
    ("Transcription factors", 90.0, "~90%", bs.BLUE),
    ("Developmental genes", 92.0, "92%", bs.GREEN),
    ("Kinases and\nsignal transduction", 99.0, "99%", bs.ORANGE),
]

W_MM = 196.0
H_MM = 112.0
# Panel (b) axes in figure fractions; used to keep rounded corners circular.
B_POS = (0.545, 0.08, 0.430, 0.82)


def rbox(ax, x, y, w, h, fc, ec="#333333", lw=0.7, z=3):
    panel_w = B_POS[2] * W_MM
    panel_h = B_POS[3] * H_MM
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.018",
        mutation_aspect=panel_h / panel_w,
        fc=fc, ec=ec, lw=lw, transform=ax.transAxes, zorder=z,
    ))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig19_4_plant_retention_asymmetry"

    fig = plt.figure(figsize=(W_MM * bs.MM, H_MM * bs.MM))
    ax_a = fig.add_axes([0.22, 0.20, 0.28, 0.68])
    ax_b = fig.add_axes(list(B_POS))
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    labels = [r[0] for r in ROWS]
    values = [r[1] for r in ROWS]
    colors = [r[3] for r in ROWS]
    y = list(range(len(ROWS)))[::-1]
    ax_a.barh(y, values, color=colors, height=0.62, zorder=2)
    ax_a.set_yticks(y)
    ax_a.set_yticklabels(labels)
    ax_a.set_xlim(0, 122)
    ax_a.set_xticks([0, 20, 40, 60, 80, 100])
    ax_a.set_xlabel(
        "Share of genes in each class created\n"
        "since Ks = 5, about 350 million years (%)"
    )
    ax_a.tick_params(axis="y", pad=6)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    for yi, row in zip(y, ROWS):
        ax_a.text(
            row[1] + 1.8, yi, row[2],
            va="center", ha="left", fontsize=7, color="#000000",
        )
    print("Figure 19.4 Maere et al. (2005) WGD shares")
    for name, val, lab, _ in ROWS:
        print("  %s bar=%d label=%s" % (name.replace("\n", " "), int(val), lab))

    ax_b.text(
        0.50, 0.975, "Freeling 2009 reciprocity",
        ha="center", va="top", fontsize=8, fontweight="bold",
        transform=ax_b.transAxes,
    )

    boxes = [
        (
            0.54, 0.34, bs.BLUE_BG, bs.BLUE,
            "After paleotetraploidy",
            "Connected, dose-sensitive genes are\n"
            "more often kept: transcription factors,\n"
            "kinases, proteasome and motors.",
        ),
        (
            0.10, 0.34, bs.RED_BG, bs.RED,
            "After tandem or transposed duplication",
            "The same connected genes are less\n"
            "often kept: a single extra copy\n"
            "unbalances dosage.",
        ),
    ]
    for y0, h, fc, ec, title, body in boxes:
        rbox(ax_b, 0.04, y0, 0.92, h, fc, ec=ec)
        ax_b.text(
            0.50, y0 + h * 0.64, title,
            ha="center", va="center", fontsize=8, fontweight="bold",
            transform=ax_b.transAxes, zorder=5,
        )
        ax_b.text(
            0.50, y0 + h * 0.36, body,
            ha="center", va="center", fontsize=7,
            transform=ax_b.transAxes, zorder=5, linespacing=1.28,
        )

    ax_a.text(-0.72, 1.06, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.04, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    print("Figure 19.4b schematic: Freeling 2009 reciprocity")
    bs.save(fig, os.path.join(out, "fig19_4_plant_retention_asymmetry"))


if __name__ == "__main__":
    main()
