"""Figure 16.6: C-value span, human genome partition, and ENCODE versus constraint.

Usage: python -B fig16_6_cvalue_genome_partition.py OUTDIR
No random numbers.

Panel (a) plots published haploid genome sizes on a log axis.
Utricularia gibba 82 Mb is the Ibarra-Laclette et al. (2013) assembly;
flow cytometry in that paper estimated 77.38 Mb. Arabidopsis thaliana
125 Mb is the Arabidopsis Genome Initiative (2000) estimate used in
Figure 15.3; later assemblies and flow cytometry give larger values.
Human 3100 Mb is the conventional haploid size used in the Chapter 16
load calculation (G = 3.1e9). Nurk et al. (2022) reported T2T-CHM13
as 3,054,815,472 bp for chromosomes 1-22 and X. Paris japonica
148.89 Gb and Tmesipteris oblanceolata 160.45 Gb are from Fernandez
et al. (2024); Figure 15.3 stores the same sizes as 148890 Mb and
160450 Mb.

Panel (b) draws independently published human fractions. The classes
overlap, so the bars are not a partition that sums to 100%.
Coding exons: ENCODE 2012 / GENCODE 1.22%; Lander et al. (2001)
estimated about 1.5%. Constrained bases: Rands et al. (2014) 8.2%
and Zoonomia 10.7%; both include coding exons. Zoonomia also reported
that 80% of 101 million significantly constrained single bases lie
outside protein-coding exons. Transposable elements: Lander et al.
44.83% interspersed repeats; T2T-CHM13 RepeatMasker 53.94%; de Koning
et al. (2011) 66-69% repetitive or repeat-derived. Gene span:
ENCODE 2012 protein-coding genes cover 33.45% from start to stop;
Lander et al. estimated that about one-third of the genome is
transcribed in genes.

Panel (c) compares ENCODE 2012 biochemical coverage 80.4% with
constraint estimates 8.2% and 10.7% and ENCODE 2020 cCRE coverage 7.9%.
"""
import os
import sys

import matplotlib.pyplot as plt
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

# Haploid sizes in Mb. Paris and Tmesipteris use the Fernandez 2024 Gb values.
TAXA = [
    ("U. gibba", 82.0, bs.GREEN, "82 Mb"),
    ("A. thaliana", 125.0, bs.BLUE, "125 Mb"),
    ("H. sapiens", 3100.0, bs.PURPLE, "3,100 Mb"),
    ("P. japonica", 148890.0, bs.ORANGE, "148.89 Gb"),
    ("T. oblanceolata", 160450.0, bs.RED, "160.45 Gb"),
]

# Independently published fractions. kind "point" or "span".
PARTITION = [
    ("Coding exons, GENCODE\n(ENCODE 2012)", "point", (1.22,), bs.BLUE),
    ("Coding sequence\n(Lander et al. 2001)", "point", (1.5,), bs.BLUE),
    ("Constrained bases\n(Rands et al. 2014)", "point", (8.2,), bs.GREEN_TXT),
    ("Constrained bases,\nlower bound (Zoonomia)", "point", (10.7,), bs.GREEN_TXT),
    ("Protein-coding gene span\n(ENCODE 2012)", "point", (33.45,), bs.PURPLE),
    ("Interspersed repeats\n(Lander et al. 2001)", "point", (44.83,), bs.ORANGE),
    ("RepeatMasker repeats\n(T2T-CHM13)", "point", (53.94,), bs.ORANGE),
    ("Repeat-derived DNA\n(de Koning et al. 2011)", "span", (66.0, 69.0), bs.ORANGE_TXT),
]

COMPARE = [
    ("ENCODE 2020\ncCRE", 7.9, bs.ORANGE_TXT),
    ("Rands et al.\nconstrained", 8.2, bs.GREEN_TXT),
    ("Zoonomia\nconstrained", 10.7, bs.BLUE),
    ("ENCODE 2012\nbiochemical", 80.4, bs.GREY_TXT),
]


def save_checked(fig, path_noext):
    probs = bs.check(fig)
    print("bookstyle.check", probs)
    if probs:
        raise SystemExit("figure check failed for %s:\n  %s" % (path_noext, "\n  ".join(probs)))
    bs.save(fig, path_noext)
    svg_file = path_noext + ".svg"
    svg_text = open(svg_file, encoding="utf-8").read()
    svg_text = "\n".join(line for line in svg_text.splitlines() if "<dc:date>" not in line) + "\n"
    open(svg_file, "w", encoding="utf-8").write(svg_text)
    n_img = svg_text.count("<image")
    n_date = svg_text.count("<dc:date>") + svg_text.count("dc:date")
    print("svg image count", n_img)
    print("svg dc:date count", n_date)
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if n_date:
        raise SystemExit("SVG still contains a date")


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    plt.rcParams["svg.hashsalt"] = "fig16_6_cvalue_genome_partition"
    plt.rcParams["font.size"] = 7
    plt.rcParams["axes.labelsize"] = 8
    plt.rcParams["xtick.labelsize"] = 7
    plt.rcParams["ytick.labelsize"] = 7
    plt.rcParams["legend.fontsize"] = 7

    print("Figure 16.6 C-value, human partition, ENCODE versus constraint")
    print("panel_a published haploid sizes")
    print("  Utricularia gibba assembly 82 Mb (Ibarra-Laclette et al. 2013)")
    print("  Utricularia gibba flow cytometry 77.38 Mb (same paper; not plotted)")
    print("  Arabidopsis thaliana 125 Mb (Arabidopsis Genome Initiative 2000; Figure 15.3)")
    print("  Arabidopsis later values not plotted: TAIR10 about 135 Mb; flow cytometry about 157 Mb")
    print("  Homo sapiens plotted 3100 Mb (Chapter 16 load G = 3.1e9)")
    print("  Homo sapiens T2T-CHM13 3054.815472 Mb for chromosomes 1-22+X (Nurk et al. 2022; not plotted)")
    print("  Paris japonica 148.89 Gb = 148890 Mb (Fernandez et al. 2024; Figure 15.3)")
    print("  Tmesipteris oblanceolata 160.45 Gb = 160450 Mb (Fernandez et al. 2024; Figure 15.3)")
    print("  Tmesipteris uncertainty +/- 0.81 Gb (Fernandez et al. 2024)")
    for lab, mb, _col, shown in TAXA:
        print("  plotted  %s  %.4f Mb  label %s" % (lab, mb, shown))
    fold = 160450.0 / 82.0
    print("  fold Tmesipteris / Utricularia = %.1f" % fold)

    print("panel_b published fractions; classes overlap and are not summed")
    print("  coding exons GENCODE 1.22% (ENCODE 2012)")
    print("  coding sequence about 1.5% (Lander et al. 2001)")
    print("  constrained 8.2% (Rands et al. 2014), includes coding")
    print("  constrained at least 10.7% (Zoonomia / Christmas et al. 2023), includes coding")
    print("  Zoonomia: 80% of 101 million significantly constrained single bases lie outside protein-coding exons")
    print("  protein-coding gene span 33.45% start-to-stop (ENCODE 2012); most of that span is intron")
    print("  Lander et al. 2001: about one-third of the genome transcribed in genes")
    print("  interspersed repeats 44.83% (Lander et al. 2001 Table 11)")
    print("  RepeatMasker T2T-CHM13 53.94% (Nurk et al. 2022)")
    print("  repetitive or repeat-derived 66-69% (de Koning et al. 2011)")
    print("  unconstrained remainder is not a published exclusive class; repeats sit inside introns and intergenic DNA")
    for label, kind, values, _col in PARTITION:
        flat = label.replace("\n", " ")
        if kind == "point":
            print("  bar  %.2f%%  %s" % (values[0], flat))
        else:
            print("  span %.1f-%.1f%%  %s" % (values[0], values[1], flat))

    print("panel_c ENCODE versus constraint")
    print("  ENCODE 2012 biochemical coverage 80.4%; abstract wording 80%")
    print("  Rands et al. 2014 constrained 8.2%")
    print("  Zoonomia constrained 10.7%")
    print("  ENCODE 2020 cCRE 7.9% (926,535 human elements)")
    for label, val, _col in COMPARE:
        print("  bar  %.1f%%  %s" % (val, label.replace("\n", " ")))

    fig = plt.figure(figsize=(183 * bs.MM, 196 * bs.MM))
    ax_a = fig.add_axes([0.28, 0.76, 0.66, 0.18])
    ax_b = fig.add_axes([0.40, 0.38, 0.54, 0.28])
    ax_c = fig.add_axes([0.12, 0.07, 0.82, 0.18])

    ys = list(range(len(TAXA)))
    for y, (_lab, mb, col, shown) in zip(ys, TAXA):
        ax_a.hlines(y, 40.0, mb, color=col, lw=1.2, zorder=2)
        ax_a.plot(mb, y, "o", color=col, ms=6.0, zorder=3)
        ax_a.text(mb * 1.18, y, shown, va="center", ha="left", fontsize=7, color="#111111")
    ax_a.set_xscale("log")
    ax_a.set_xlim(40.0, 8.0e5)
    ax_a.set_ylim(-0.6, len(TAXA) - 0.4)
    ax_a.set_yticks(ys)
    ax_a.set_yticklabels([t[0] for t in TAXA], fontstyle="italic")
    ax_a.set_xticks([100, 1000, 10000, 100000])
    ax_a.set_xticklabels(["100 Mb", "1 Gb", "10 Gb", "100 Gb"])
    ax_a.minorticks_off()
    ax_a.tick_params(axis="y", length=0)
    ax_a.set_xlabel("Haploid genome size (1C, log scale)")
    ax_a.text(-0.38, 1.06, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")

    yb = list(range(len(PARTITION) - 1, -1, -1))
    for y, (label, kind, values, col) in zip(yb, PARTITION):
        if kind == "point":
            ax_b.barh(y, values[0], color=col, height=0.62, zorder=2)
            ax_b.text(values[0] + 1.2, y, "%.2f%%" % values[0],
                      va="center", ha="left", fontsize=7, color="#111111")
        else:
            lo, hi = values
            ax_b.barh(y, hi - lo, left=lo, color=col, height=0.62, zorder=2)
            ax_b.text(hi + 1.2, y, "%.0f–%.0f%%" % (lo, hi),
                      va="center", ha="left", fontsize=7, color="#111111")
    ax_b.set_yticks(yb)
    ax_b.set_yticklabels([row[0] for row in PARTITION], fontsize=7)
    ax_b.set_xlim(0.0, 88.0)
    ax_b.set_ylim(-0.6, len(PARTITION) - 0.4)
    ax_b.set_xlabel("Share of the human genome (%)")
    ax_b.minorticks_off()
    ax_b.tick_params(axis="y", length=0)
    ax_b.text(
        0.0, 1.10,
        "Published fractions overlap; bars are not a partition that sums to 100%",
        transform=ax_b.transAxes, fontsize=7, ha="left", va="bottom",
    )
    fig.text(
        0.12, 0.300,
        "Classes overlap. Unconstrained intron and intergenic DNA is not an exclusive published class.",
        fontsize=7, ha="left", va="top",
    )
    ax_b.text(-0.68, 1.10, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    xs = list(range(len(COMPARE)))
    for x, (label, val, col) in zip(xs, COMPARE):
        ax_c.bar(x, val, color=col, width=0.68, zorder=2)
        ax_c.text(x, val + 2.0, "%.1f%%" % val, ha="center", va="bottom", fontsize=7, color="#111111")
    ax_c.set_xticks(xs)
    ax_c.set_xticklabels([row[0] for row in COMPARE], fontsize=7)
    ax_c.set_ylim(0.0, 98.0)
    ax_c.set_ylabel("Share of the genome (%)")
    ax_c.minorticks_off()
    ax_c.text(-0.08, 1.08, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig16_6_cvalue_genome_partition")
    save_checked(fig, path)


if __name__ == "__main__":
    main()
