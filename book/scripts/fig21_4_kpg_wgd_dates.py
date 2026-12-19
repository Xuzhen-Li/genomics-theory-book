"""Figure 21.4: phylogenetic dates of younger plant WGDs near the K-Pg boundary.

Usage: python -B fig21_4_kpg_wgd_dates.py OUTDIR
No random numbers.

Panel (a) plots the penalized-likelihood dates in Table 1 of
Fawcett, Maere and Van de Peer (2009) PNAS 106:5737-5742.
Independent events are shown once: Medicago stands for the
legume duplication, Solanum for tomato and potato, and Oryza
for rice and sorghum. The poplar date of 48 Ma was reported as
probably underestimated. The dashed line marks 65 Ma, the
Cretaceous-Tertiary boundary used in that paper.
Panel (b) states what the dates show.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

# Fawcett et al. (2009) Table 1, phylogenetic dates from this study.
# Shared events are plotted once.
ROWS = [
    ("Eschscholzia", 70, "cluster"),
    ("Solanum", 69, "cluster"),
    ("Medicago", 65, "cluster"),
    ("Lactuca", 65, "cluster"),
    ("Oryza", 65, "cluster"),
    ("Gossypium", 59, "cluster"),
    ("Acorus", 57, "cluster"),
    ("Populus", 48, "younger"),
    ("Arabidopsis", 43, "younger"),
]
KPG = 65.0


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig21_4_kpg_wgd_dates"

    fig = plt.figure(figsize=(196 * bs.MM, 112 * bs.MM))
    ax_a = fig.add_axes([0.18, 0.14, 0.36, 0.76])
    ax_b = fig.add_axes([0.60, 0.08, 0.37, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    colors = {"cluster": bs.BLUE, "younger": bs.ORANGE}
    y = list(range(len(ROWS)))[::-1]
    ax_a.barh(
        y, [r[1] for r in ROWS],
        color=[colors[r[2]] for r in ROWS],
        height=0.68, zorder=2,
    )
    ax_a.axvline(KPG, color="#333333", lw=0.8, ls="--", zorder=3)
    ax_a.set_yticks(y)
    ax_a.set_yticklabels([r[0] for r in ROWS])
    # Padding keeps the 43 Ma bar and the 70 Ma label inside the frame.
    ax_a.set_xlim(0, 92)
    ax_a.set_ylim(-0.7, len(ROWS) + 0.15)
    ax_a.set_xlabel("Phylogenetic date of the youngest WGD (Ma)")
    ax_a.set_xticks([0, 20, 40, 60, 65, 80])
    for yi, row in zip(y, ROWS):
        # Keep the number clear of the dashed 65 Ma line.
        if abs(row[1] - KPG) < 0.5:
            label_x = KPG + 2.2
        else:
            label_x = row[1] + 1.6
        ax_a.text(label_x, yi, "%d" % row[1], va="center", ha="left",
                  fontsize=7, color="#000000")
    ax_a.text(78.5, 8.35, "65 Ma", fontsize=7, color="#333333",
              ha="left", va="center")
    print("Figure 21.4 Fawcett 2009 WGD dates")
    for name, val, kind in ROWS:
        print("  %s %d %s" % (name, val, kind))

    bs.panel(
        ax_b, 0.04, 0.68, 0.92, 0.28,
        "Cluster near 65 Ma",
        "Seven dates fall\nbetween 57 and 70 Ma.\nThat grouping was\nsignificant.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.36, 0.92, 0.28,
        "Two younger dates",
        "Arabidopsis: 43 Ma.\nPoplar: 48 Ma.\nThat poplar date may\nbe underestimated.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.04, 0.92, 0.28,
        "Survival, then lag",
        "A date near 65 Ma\nis not a radiation.\nDiversification can\nfollow later.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )

    ax_a.text(-0.42, 1.03, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.08, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig21_4_kpg_wgd_dates")
    bs.save(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    if "<dc:date>" in text:
        text = text.replace(
            text.split("<dc:date>")[1].split("</dc:date>")[0],
            "2026-12-19T00:00:00",
        )
        open(svg, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
