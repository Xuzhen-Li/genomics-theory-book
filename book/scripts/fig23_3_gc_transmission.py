"""Figure 23.3: published GC transmission at converted heterozygous sites.

Usage: python -B fig23_3_gc_transmission.py OUTDIR
No random numbers.

Panel (a) plots the share of converted products that carry the G or C allele.
Mendelian transmission is 50%. Sources:
  Williams et al. (2015) eLife 4:e04637, human non-crossover conversions, 68%.
  Halldorsson et al. (2016) Nat Genet 48:1377-1384, human non-crossover
    conversions, 67.6%.
  Odenthal-Hesse et al. (2014) PLoS Genet 10:e1004106, sperm hotspots F and K:
    non-crossovers 71% and 68%; crossovers 51% and 48%.
Panel (b) states what the comparison shows.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

# GC share among converted products, in percent.
ROWS = [
    ("Mendelian expectation", 50.0, "ref"),
    ("Williams 2015, human NCO", 68.0, "nco"),
    ("Halldorsson 2016, human NCO", 67.6, "nco"),
    ("Hotspot F, NCO", 71.0, "nco"),
    ("Hotspot F, CO", 51.0, "co"),
    ("Hotspot K, NCO", 68.0, "nco"),
    ("Hotspot K, CO", 48.0, "co"),
]


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig23_3_gc_transmission"

    fig = plt.figure(figsize=(196 * bs.MM, 100 * bs.MM))
    ax_a = fig.add_axes([0.27, 0.16, 0.33, 0.74])
    ax_b = fig.add_axes([0.63, 0.08, 0.35, 0.84])
    ax_b.set_axis_off()
    ax_b.set_xticks([])
    ax_b.set_yticks([])
    ax_b.set_xlim(0, 1)
    ax_b.set_ylim(0, 1)

    labels = [r[0] for r in ROWS]
    values = [r[1] for r in ROWS]
    colors = {
        "ref": bs.GREY_TXT,
        "nco": bs.BLUE,
        "co": bs.ORANGE,
    }
    y = list(range(len(ROWS)))[::-1]
    ax_a.barh(
        y, values, color=[colors[r[2]] for r in ROWS],
        height=0.68, zorder=2,
    )
    ax_a.axvline(50.0, color="#333333", lw=0.8, ls="--", zorder=3)
    ax_a.set_yticks(y)
    ax_a.set_yticklabels(labels)
    ax_a.set_xlim(0, 118)
    ax_a.set_xlabel("GC allele among converted products (%)")
    ax_a.set_xticks([0, 20, 40, 50, 60, 80, 100])
    for yi, val in zip(y, values):
        # Bars below 50% end left of the dashed line; park the label to the
        # right of that line so the digits do not sit on the reference stroke.
        label_x = 52.0 if val < 50 else val + 1.4
        ax_a.text(label_x, yi, "%.1f" % val, va="center", ha="left",
                  fontsize=7, color="#000000")
    ax_a.plot([], [], color=bs.BLUE, lw=6, label="Non-crossover")
    ax_a.plot([], [], color=bs.ORANGE, lw=6, label="Crossover")
    ax_a.plot([], [], color=bs.GREY_TXT, lw=6, label="Mendelian 50%")
    ax_a.legend(frameon=False, loc="upper right", fontsize=7, handlelength=1.4)
    print("Figure 23.3 transmission shares")
    for name, val, kind in ROWS:
        print("  %s %s %.1f" % (kind, name, val))

    bs.panel(
        ax_b, 0.04, 0.68, 0.92, 0.28,
        "Bias above one half",
        "Human non-crossovers\ntransmit GC near 68%.\nHotspot crossovers\nstay near 50%.",
        fc=bs.BLUE_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.36, 0.92, 0.28,
        "Hotspot-specific path",
        "At two sperm hotspots\nthe GC bias is confined\nto non-crossovers.",
        fc=bs.RED_BG, tsize=8, bsize=7,
    )
    bs.panel(
        ax_b, 0.04, 0.04, 0.92, 0.28,
        "Not a fitness effect",
        "The excess is a repair\nbias in heterozygotes.\nIt can still raise the\nGC allele frequency.",
        fc=bs.GREY_LIGHT, tsize=8, bsize=7,
    )

    ax_a.text(-0.62, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.08, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig23_3_gc_transmission")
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
