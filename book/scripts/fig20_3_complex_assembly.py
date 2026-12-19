"""Figure 20.3: heuristic trimer yield when the bridge subunit dose changes.

Usage: python -B fig20_3_complex_assembly.py OUTDIR
No random numbers.

Panel (a) plots the three relative yields in the heuristic example of
Birchler and Veitia (2010) New Phytol 186:54-62, Figure 2:
  dose of bridge subunit B = 1.5, trimer yield 200% of the balanced value;
  dose 3, yield 100%;
  dose 4.5, yield 67%.
The balanced dose is 3. The values are that published heuristic, not a
fit to a measured assembly reaction.
Panel (b) states what the heuristic shows.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

# Birchler and Veitia (2010), Figure 2 heuristic.
DOSE = [1.5, 3.0, 4.5]
YIELD = [200.0, 100.0, 67.0]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig20_3_complex_assembly"

    fig = plt.figure(figsize=(176 * bs.MM, 92 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.18, 0.42, 0.70])
    ax_b = fig.add_axes([0.58, 0.08, 0.38, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    colors = [bs.ORANGE, bs.BLUE, bs.RED]
    ax_a.plot(DOSE, YIELD, color="#333333", lw=1.0, zorder=2)
    ax_a.scatter(DOSE, YIELD, s=36, c=colors, zorder=3, edgecolors="#333333", linewidths=0.4)
    ax_a.axhline(100.0, color="#333333", lw=0.8, ls="--", zorder=1)
    ax_a.set_xlim(1.1, 4.9)
    ax_a.set_ylim(0, 250)
    ax_a.set_xticks(DOSE)
    ax_a.set_xticklabels(["1.5", "3", "4.5"])
    ax_a.set_xlabel("Relative dose of bridge subunit B")
    ax_a.set_ylabel("Trimer yield (% of balanced)")
    # Place each yield label clear of the dashed 100% line and of the markers.
    ax_a.text(1.5, 214, "200", ha="center", va="bottom", fontsize=7, color="#000000")
    ax_a.text(3.0, 118, "100", ha="center", va="bottom", fontsize=7, color="#000000")
    ax_a.text(4.5, 48, "67", ha="center", va="top", fontsize=7, color="#000000")
    ax_a.text(4.82, 128, "balanced yield", ha="right", va="bottom",
              fontsize=7, color="#333333")
    print("Figure 20.3 heuristic yields")
    for d, y in zip(DOSE, YIELD):
        print("  dose %.1f yield %.0f" % (d, y))

    bs.panel(
        ax_b, 0.04, 0.68, 0.92, 0.28,
        "Too little bridge",
        "Halving subunit B raises\ntrimer yield to 200%.\nPartners are less often\ntrapped in unfinished pairs.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.36, 0.92, 0.28,
        "Balanced dose",
        "At the balanced dose of B\nthe heuristic yield is 100%.\nThe dashed line marks\nthat reference.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.04, 0.92, 0.28,
        "Too much bridge",
        "Raising B to 1.5 times\nthe balanced dose lowers\nyield to 67%, an inverse\ndosage effect.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.06, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig20_3_complex_assembly")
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
