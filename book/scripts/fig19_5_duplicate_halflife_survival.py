"""Figure 19.5: duplicate-gene half-life and survival kinetics.

Usage: python -B fig19_5_duplicate_halflife_survival.py OUTDIR
No random numbers.

Panel (a). Approximate half-lives in million years reported by Lynch and
Conery 2003, J. Struct. Funct. Genomics 3:35-44, DOI 10.1023/A:1022696612931.
Humans 7.5, flies 3.2, nematodes 1.7, Arabidopsis 17.3, and the three fungi
averaging 1.0. The paper also states an overall average of about 4.0 MY.

Panel (b). Birth rates per gene per million years from the same paper:
humans 0.009, C. elegans 0.016, D. melanogaster 0.001, A. thaliana 0.002,
both yeasts 0.004, E. cuniculi 0.030. The abstract average is on the order
of 0.01.

Panel (c). Exponential survival with the published average half-life of
4.0 MY: remaining fraction = 2^(-t / 4). At t = 4, 8 and 12 MY the
remaining fractions are 0.5000, 0.2500 and 0.1250.

Panel (d). Half-lives in silent-site units S_0.5 from Lynch and Conery
2003 Table 1: H. sapiens 0.038, C. elegans 0.053, D. melanogaster 0.100,
A. thaliana 0.212, S. cerevisiae 0.023, S. pombe 0.016, E. cuniculi 0.011.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

HALF_LIFE_MY = [
    ("Human", 7.5, bs.BLUE),
    ("Fly", 3.2, bs.ORANGE),
    ("Nematode", 1.7, bs.GREEN),
    ("Arabidopsis", 17.3, bs.RED),
    ("Fungi\n(mean)", 1.0, bs.PURPLE),
]
BIRTH = [
    ("Human", 0.009, bs.BLUE),
    ("Nematode", 0.016, bs.GREEN),
    ("Fly", 0.001, bs.ORANGE),
    ("Arabidopsis", 0.002, bs.RED),
    ("S. cerevisiae", 0.004, bs.PURPLE),
    ("S. pombe", 0.004, "#7A5C9E"),
    ("E. cuniculi", 0.030, "#4A4A4A"),
]
S_HALF = [
    ("Human", 0.038),
    ("Nematode", 0.053),
    ("Fly", 0.100),
    ("Arabidopsis", 0.212),
    ("S. cerevisiae", 0.023),
    ("S. pombe", 0.016),
    ("E. cuniculi", 0.011),
]
T_HALF = 4.0


def strip_svg_date(path):
    text = open(path, encoding="utf-8").read()
    while "<dc:date>" in text:
        start = text.index("<dc:date>")
        end = text.index("</dc:date>") + len("</dc:date>")
        text = text[:start] + text[end:]
    if "<image" in text:
        raise SystemExit("SVG is not pure vector: " + path)
    if "<dc:date>" in text:
        raise SystemExit("SVG still contains dc:date: " + path)
    open(path, "w", encoding="utf-8").write(text)


def survival(t, half=T_HALF):
    return np.power(2.0, -np.asarray(t, dtype=float) / half)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig19_5_duplicate_halflife_survival"

    fig = plt.figure(figsize=(196 * bs.MM, 148 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.58, 0.40, 0.34])
    ax_b = fig.add_axes([0.58, 0.58, 0.38, 0.34])
    ax_c = fig.add_axes([0.08, 0.10, 0.40, 0.34])
    ax_d = fig.add_axes([0.58, 0.10, 0.38, 0.34])

    names = [r[0] for r in HALF_LIFE_MY]
    vals = [r[1] for r in HALF_LIFE_MY]
    cols = [r[2] for r in HALF_LIFE_MY]
    x = np.arange(len(names))
    ax_a.bar(x, vals, color=cols, width=0.68, zorder=2)
    ax_a.axhline(4.0, color="#333333", lw=0.8, ls="--", zorder=3)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(names)
    ax_a.set_ylabel("Half-life (million years)")
    ax_a.set_ylim(0, 22)
    ax_a.set_yticks([0, 5, 10, 15, 20])
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    for xi, v, name in zip(x, vals, names):
        if name == "Fly":
            ax_a.text(xi, v * 0.52, "%.1f" % v, ha="center", va="center", fontsize=7, color="#1A1A1A")
        else:
            ax_a.text(xi, v + 0.45, "%.1f" % v, ha="center", va="bottom", fontsize=7)
    ax_a.text(4.35, 4.35, "mean 4.0", ha="right", va="bottom", fontsize=7, color="#333333")
    ax_a.text(-0.18, 1.06, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")

    bnames = [r[0] for r in BIRTH]
    bvals = [r[1] for r in BIRTH]
    bcols = [r[2] for r in BIRTH]
    xb = np.arange(len(bnames))
    ax_b.bar(xb, bvals, color=bcols, width=0.68, zorder=2)
    ax_b.axhline(0.01, color="#333333", lw=0.8, ls="--", zorder=3)
    ax_b.set_xticks(xb)
    ax_b.set_xticklabels(bnames, rotation=28, ha="right")
    ax_b.set_ylabel("Births per gene per million years")
    ax_b.set_ylim(0, 0.040)
    ax_b.set_yticks([0, 0.01, 0.02, 0.03, 0.04])
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)
    for xi, v, name in zip(xb, bvals, bnames):
        if name == "Human":
            ax_b.text(xi, 0.0128, "%.3f" % v, ha="center", va="bottom", fontsize=7)
        else:
            ax_b.text(xi, v + 0.0014, "%.3f" % v, ha="center", va="bottom", fontsize=7)
    ax_b.text(-0.20, 1.06, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    t = np.linspace(0.0, 16.0, 321)
    ax_c.plot(t, survival(t), color=bs.BLUE, lw=1.5, zorder=3)
    marks = (4.0, 8.0, 12.0)
    for tm in marks:
        sm = float(survival(tm))
        ax_c.plot([tm], [sm], marker="o", ms=4.5, color=bs.ORANGE, zorder=4)
        ax_c.text(tm + 0.25, sm + 0.035, "%.4f" % sm, ha="left", va="bottom", fontsize=7)
    ax_c.set_xlim(-0.45, 16.7)
    ax_c.set_ylim(-0.03, 1.14)
    ax_c.set_xticks([0, 4, 8, 12, 16])
    ax_c.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax_c.set_xlabel("Time after duplication (million years)")
    ax_c.set_ylabel("Remaining fraction")
    ax_c.spines["top"].set_visible(False)
    ax_c.spines["right"].set_visible(False)
    ax_c.text(-0.18, 1.06, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")

    snames = [r[0] for r in S_HALF]
    svals = [r[1] for r in S_HALF]
    xd = np.arange(len(snames))
    ax_d.bar(xd, svals, color=bs.BLUE, width=0.68, zorder=2)
    ax_d.set_xticks(xd)
    ax_d.set_xticklabels(snames, rotation=28, ha="right")
    ax_d.set_ylabel(r"Half-life in silent-site units, $S_{0.5}$")
    ax_d.set_ylim(0, 0.28)
    ax_d.set_yticks([0, 0.05, 0.10, 0.15, 0.20, 0.25])
    ax_d.spines["top"].set_visible(False)
    ax_d.spines["right"].set_visible(False)
    for xi, v in zip(xd, svals):
        ax_d.text(xi, v + 0.006, "%.3f" % v, ha="center", va="bottom", fontsize=7)
    ax_d.text(-0.20, 1.06, "d", transform=ax_d.transAxes, fontsize=10, fontweight="bold", va="bottom")

    print("Figure 19.5 Lynch and Conery 2003 half-lives and birth rates")
    for name, val, _ in HALF_LIFE_MY:
        print("  half-life MY %s %.1f" % (name.replace("\n", " "), val))
    for name, val, _ in BIRTH:
        print("  birth %s %.3f" % (name, val))
    for tm in marks:
        print("  survival t=%.1f remaining=%.4f" % (tm, float(survival(tm))))
    for name, val in S_HALF:
        print("  S_0.5 %s %.3f" % (name, val))

    path = os.path.join(out, "fig19_5_duplicate_halflife_survival")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    print("svg image tags", open(path + ".svg", encoding="utf-8").read().count("<image"))
    print("svg dc:date", "<dc:date>" in open(path + ".svg", encoding="utf-8").read())
    print("bookstyle.check", bs.check(fig))


if __name__ == "__main__":
    main()
