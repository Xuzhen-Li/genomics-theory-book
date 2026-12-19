"""Figure 29.3: gene-family occupancy in 69 Arabidopsis thaliana genomes.

Usage: python -B fig29_3_arabidopsis_pangenome_occupancy.py OUTDIR
No random numbers.

Panel (a) plots published gene-family occupancy from Lian et al. (2024)
Nature Genetics 56:982-991, DOI 10.1038/s41588-024-01715-9:
  Core: present in all 69 genomes: 19,721 (60%)
  Softcore: present in 63-69 accessions: 1,613 (5%)
  Dispensable: present in 2-62 genomes: 5,582 (17%)
  Private: present in only one genome: 6,070 (18%)
Total gene families among the 69 A. thaliana genomes: 32,986.

Panel (b) states what the occupancy classes mean. Among private families,
78.9% were split-merge annotation cases in that paper.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

# Lian et al. (2024), main text: 32,986 gene families in 69 genomes.
ROWS = [
    ("Core\nall 69 genomes", 19721, "60%", bs.BLUE),
    ("Softcore\n63–69 accessions", 1613, "5%", bs.GREEN),
    ("Dispensable\n2–62 genomes", 5582, "17%", bs.ORANGE),
    ("Private\none genome", 6070, "18%", bs.PURPLE),
]
TOTAL = 32986
PRIVATE_SPLIT_MERGE = 78.9


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig29_3_arabidopsis_pangenome_occupancy"

    fig = plt.figure(figsize=(196 * bs.MM, 112 * bs.MM))
    ax_a = fig.add_axes([0.20, 0.16, 0.38, 0.72])
    ax_b = fig.add_axes([0.64, 0.08, 0.34, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    y = list(range(len(ROWS)))[::-1]
    counts = [r[1] for r in ROWS]
    ax_a.barh(
        y, counts,
        color=[r[3] for r in ROWS],
        height=0.62, zorder=2,
    )
    ax_a.set_yticks(y)
    ax_a.set_yticklabels([r[0] for r in ROWS])
    # Pad past the longest bar so the count labels stay inside the axes.
    ax_a.set_xlim(-700, 29200)
    ax_a.set_ylim(-0.55, 3.55)
    ax_a.set_xticks([0, 5000, 10000, 15000, 20000, 25000])
    ax_a.set_xticklabels(["0", "5,000", "10,000", "15,000", "20,000", "25,000"])
    ax_a.set_xlabel("Gene families")
    ax_a.tick_params(axis="y", pad=4)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    for yi, (name, count, pct, _) in zip(y, ROWS):
        ax_a.text(
            count + 420, yi, "%s (%s)" % (format(count, ","), pct),
            va="center", ha="left", fontsize=7, color="#000000",
        )

    print("Figure 29.3 Lian et al. (2024) gene-family occupancy")
    print("  total gene families %d" % TOTAL)
    running = 0
    for name, count, pct, _ in ROWS:
        running += count
        print("  %s %d (%s)" % (name.replace("\n", " "), count, pct))
    print("  sum of classes %d" % running)
    print("  private split-merge share %.1f%%" % PRIVATE_SPLIT_MERGE)

    bs.panel(
        ax_b, 0.04, 0.68, 0.92, 0.28,
        "Core families",
        "Core families are shared by\nevery sampled accession.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.36, 0.92, 0.28,
        "Variable families",
        "Softcore + dispensable families\nvary among accessions.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.04, 0.92, 0.28,
        "Private families",
        "Private families appear in one\ngenome. 78.9% were split–merge\ncases among private families.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )

    ax_a.text(-0.48, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.08, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig29_3_arabidopsis_pangenome_occupancy")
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
