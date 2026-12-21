"""Figure 27.3: fitness-ridge geometry of a two-locus Dobzhansky-Muller incompatibility.

Usage: python -B fig27_3_bdmi_fitness_ridge.py OUTDIR
No random numbers.

Panel (a). Diploid two-locus fitnesses. The ancestral genotype is aabb, with
fitness 1. One lineage substitutes A and reaches AAbb; the other substitutes B
and reaches aaBB. Both derived homozygotes keep fitness 1. The F1 hybrid of
those derived genotypes is AaBb. Fitness of a genotype that carries at least
one A and one B is 1 - h*s when the genotype is heterozygous at one or both
loci, and 1 - s when it is homozygous for both derived alleles.

Two dominance schemes are plotted, both with s = 0.80:
    recessive incompatibility, h = 0
    additive incompatibility, h = 0.5
The plotted genotypes, in order, are the ancestral homozygote, the two
single-locus heterozygotes on the ridge, the two derived homozygotes, the
F1 double heterozygote, and the double derived homozygote AABB.

Panel (b). Mean fitness of the F2 of AAbb x aaBB, assuming free recombination
and Mendelian segregation. The nine two-locus genotype frequencies are the
standard products of the single-locus frequencies (1/4, 1/2, 1/4).
    recessive-recessive: only AABB is unfit, frequency 1/16
        mean fitness = 1 - s/16
    dominant-dominant: any genotype with at least one A and one B is unfit
        unfit frequency = 9/16
        mean fitness = 1 - 9s/16
The curves are evaluated at s from 0 to 1. Printed values use s = 0.20, 0.40,
0.60, 0.80 and 1.00. These are model calculations, not empirical estimates.
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

S_PANEL_A = 0.80
H_RECESSIVE = 0.0
H_ADDITIVE = 0.5
S_PRINT = (0.20, 0.40, 0.60, 0.80, 1.00)

# Diploid genotype order for panel (a).
# nA and nB are the counts of derived alleles.
GENOTYPES = (
    ("aabb", 0, 0),
    ("Aabb", 1, 0),
    ("aaBb", 0, 1),
    ("AAbb", 2, 0),
    ("aaBB", 0, 2),
    ("AaBb", 1, 1),
    ("AABb", 2, 1),
    ("AaBB", 1, 2),
    ("AABB", 2, 2),
)


def genotype_fitness(n_a, n_b, s, h):
    if n_a == 0 or n_b == 0:
        return 1.0
    if n_a == 2 and n_b == 2:
        return 1.0 - s
    return 1.0 - h * s


def f2_frequencies():
    """Two-locus F2 frequencies for unlinked loci, keyed by (nA, nB)."""
    p = {0: 0.25, 1: 0.50, 2: 0.25}
    return {(na, nb): p[na] * p[nb] for na in (0, 1, 2) for nb in (0, 1, 2)}


def mean_f2_fitness(s, scheme):
    freq = f2_frequencies()
    total = 0.0
    for (na, nb), f in freq.items():
        if scheme == "recessive":
            w = 1.0 - s if (na == 2 and nb == 2) else 1.0
        elif scheme == "dominant":
            w = 1.0 - s if (na >= 1 and nb >= 1) else 1.0
        else:
            raise ValueError(scheme)
        total += f * w
    return total


def assert_svg(path):
    text = open(path, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if "dc:date" in text:
        raise SystemExit("SVG still contains dc:date")
    print("svg dc:date absent")


def save_figure(fig, path):
    probs = bs.check(fig)
    print("bookstyle.check", probs)
    if probs:
        raise SystemExit("figure check failed:\n  " + "\n  ".join(probs))
    fig.savefig(path + ".png", dpi=300)
    fig.savefig(path + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path)
    assert_svg(path + ".svg")


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig27_3_bdmi_fitness_ridge"

    freq = f2_frequencies()
    assert abs(sum(freq.values()) - 1.0) < 1e-12
    assert abs(freq[(2, 2)] - 1.0 / 16.0) < 1e-12
    unfit_dom = sum(f for (na, nb), f in freq.items() if na >= 1 and nb >= 1)
    assert abs(unfit_dom - 9.0 / 16.0) < 1e-12
    assert abs(mean_f2_fitness(0.0, "recessive") - 1.0) < 1e-12
    assert abs(mean_f2_fitness(1.0, "recessive") - (1.0 - 1.0 / 16.0)) < 1e-12
    assert abs(mean_f2_fitness(1.0, "dominant") - (1.0 - 9.0 / 16.0)) < 1e-12

    fig = plt.figure(figsize=(190 * bs.MM, 88 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.22, 0.42, 0.66])
    ax_b = fig.add_axes([0.60, 0.16, 0.36, 0.72])

    x = np.arange(len(GENOTYPES))
    width = 0.36
    fit_r = [genotype_fitness(na, nb, S_PANEL_A, H_RECESSIVE) for _, na, nb in GENOTYPES]
    fit_a = [genotype_fitness(na, nb, S_PANEL_A, H_ADDITIVE) for _, na, nb in GENOTYPES]

    print("Figure 27.3 BDMI fitness ridge")
    print("  panel a, s = %.2f" % S_PANEL_A)
    for (name, na, nb), wr, wa in zip(GENOTYPES, fit_r, fit_a):
        print("    %s  recessive %.3f  additive %.3f" % (name, wr, wa))

    bars_r = ax_a.bar(
        x - width / 2, fit_r, width, color=bs.BLUE, label="recessive, h = 0",
        zorder=2,
    )
    bars_a = ax_a.bar(
        x + width / 2, fit_a, width, color=bs.ORANGE, label="additive, h = 0.5",
        zorder=2,
    )
    # Keep markers inside the spines: ylim starts below the lowest bar.
    ax_a.set_xlim(-0.6, len(GENOTYPES) - 0.4)
    ax_a.set_ylim(0.0, 1.28)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels([g[0] for g in GENOTYPES], rotation=40, ha="right")
    ax_a.set_ylabel("Fitness")
    ax_a.set_xlabel("Two-locus genotype")
    ax_a.axhline(1.0, color="#333333", lw=0.6, ls=":", zorder=1)
    ax_a.legend(
        loc="upper right", bbox_to_anchor=(0.99, 0.99), frameon=True,
        fancybox=False, framealpha=1.0, edgecolor="none", facecolor="white",
        fontsize=7, handlelength=1.4, borderpad=0.3,
    )

    s = np.linspace(0.0, 1.0, 201)
    y_rec = np.array([mean_f2_fitness(float(v), "recessive") for v in s])
    y_dom = np.array([mean_f2_fitness(float(v), "dominant") for v in s])
    ax_b.plot(s, y_rec, color=bs.BLUE, lw=1.5, label="recessive-recessive")
    ax_b.plot(s, y_dom, color=bs.ORANGE, lw=1.5, ls="--", label="dominant-dominant")
    print("  panel b, F2 mean fitness")
    for sv in S_PRINT:
        wr = mean_f2_fitness(sv, "recessive")
        wd = mean_f2_fitness(sv, "dominant")
        print("    s=%.2f  recessive %.4f  dominant %.4f" % (sv, wr, wd))
        ax_b.plot([sv], [wr], marker="o", color=bs.BLUE, ms=3.5, zorder=3)
        ax_b.plot([sv], [wd], marker="o", color=bs.ORANGE, ms=3.5, zorder=3)

    ax_b.set_xlim(-0.03, 1.03)
    ax_b.set_ylim(0.38, 1.08)
    ax_b.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_b.set_xlabel("Incompatibility cost, s")
    ax_b.set_ylabel("Mean F2 fitness")
    ax_b.legend(
        loc="lower left", bbox_to_anchor=(0.02, 0.04), frameon=True,
        fancybox=False, framealpha=1.0, edgecolor="none", facecolor="white",
        fontsize=7, handlelength=1.8, borderpad=0.3,
    )

    for ax, lab in ((ax_a, "a"), (ax_b, "b")):
        ax.text(-0.16, 1.04, lab, transform=ax.transAxes, fontsize=10,
                fontweight="bold", va="bottom")

    path = os.path.join(out, "fig27_3_bdmi_fitness_ridge")
    save_figure(fig, path)


if __name__ == "__main__":
    main()
