"""Figure 1.4: Mendelian-to-quantitative bridge.

Usage: python -B fig01_4_polygenic_convergence.py OUTDIR
Seed 20261126. Needs numpy and matplotlib; bookstyle.py must be importable.

Mathematical illustration, not data. Panel a shows the exact distribution of an
additive polygenic trait in an F2. Each of n independent diploid loci contributes
0, 1 or 2 "+" alleles with probabilities 1/4, 1/2, 1/4 (heterozygote F2 dosage).
Effects are equal and additive. The sum of dosages is Binomial(2n, 1/2), with
mean n and variance n/2, because one locus has mean dosage 1 and variance 1/2.
The curves for n = 1, 2, 5 and 20 are exact convolutions of the one-locus
distribution. The overlay on n = 20 is a Gaussian density with the same mean
and variance. Panel b is a schematic of the Fisher 1918 variance partition
(published 1919, Trans. R. Soc. Edinb. 52:399-433; DOI 10.1017/S0080456800012163):
VP = VG + VE and VG = VA + VD. No empirical heritability is shown. The only
numbers in panel b belong to the additive F2 model of panel a, in which
VD = 0 and VA = n/2. Dominance remains a separate Mendelian term when the
heterozygote is not intermediate. Epistasis VI is named and not drawn.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import comb
import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()
rng = np.random.default_rng(20261126)  # fixed house seed; panel a is exact, not sampled

LOCUS = np.array([0.25, 0.50, 0.25])  # F2 dosage 0, 1, 2


def convolution_pmf(n):
    p = np.array([1.0])
    for _ in range(n):
        p = np.convolve(p, LOCUS)
    return p


def binomial_pmf(n):
    k = np.arange(2 * n + 1)
    return np.array([comb(2 * n, int(i)) for i in k], dtype=float) / (2.0 ** (2 * n))


def gauss_density(x, mean, var):
    sd = np.sqrt(var)
    return np.exp(-0.5 * ((x - mean) / sd) ** 2) / (sd * np.sqrt(2.0 * np.pi))


NS = (1, 2, 5, 20)
pmfs = {}
for n in NS:
    p = convolution_pmf(n)
    q = binomial_pmf(n)
    if not np.allclose(p, q, atol=1e-12):
        raise SystemExit("convolution and binomial disagree for n = %d" % n)
    k = np.arange(p.size)
    mean = float(np.dot(k, p))
    var = float(np.dot((k - mean) ** 2, p))
    if abs(mean - n) > 1e-10 or abs(var - n / 2.0) > 1e-10:
        raise SystemExit("mean/variance check failed for n = %d" % n)
    pmfs[n] = p
    print("n = %d: mean = %.4f, variance = %.4f, classes = %d" % (n, mean, var, p.size))

fig = plt.figure(figsize=(183 * bs.MM, 100 * bs.MM))

# Panel a: four exact F2 distributions
lefts = [0.078, 0.318, 0.558, 0.798]
width, bottom, height = 0.180, 0.578, 0.292
for i, n in enumerate(NS):
    ax = fig.add_axes([lefts[i], bottom, width, height])
    p = pmfs[n]
    k = np.arange(p.size)
    ax.bar(k, p, width=0.86, color=bs.BLUE, edgecolor="#333333", linewidth=0.25, zorder=2)
    ymax = float(p.max())
    if n == 20:
        xs = np.linspace(-0.5, 2 * n + 0.5, 400)
        dens = gauss_density(xs, n, n / 2.0)
        ax.plot(xs, dens, color=bs.ORANGE_TXT, lw=1.3, zorder=3)
        ymax = max(ymax, float(dens.max()))
        ax.plot([], [], color=bs.BLUE, lw=4, label="exact")
        ax.plot([], [], color=bs.ORANGE_TXT, lw=1.3, label="Gaussian")
        ax.legend(frameon=False, fontsize=7, loc="upper right", handlelength=1.4,
                  borderaxespad=0.15, labelspacing=0.25)
    ax.set_xlim(-0.7, 2 * n + 0.7)
    ax.set_ylim(0.0, ymax * (1.48 if n == 20 else 1.22))
    ax.set_title("n = %d" % n, fontsize=8, pad=3)
    if n == 1:
        ax.set_xticks([0, 1, 2])
        ax.set_yticks([0.0, 0.2, 0.4, 0.6])
    elif n == 2:
        ax.set_xticks([0, 1, 2, 3, 4])
        ax.set_yticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    elif n == 5:
        ax.set_xticks([0, 2, 4, 6, 8, 10])
        ax.set_yticks([0.00, 0.05, 0.10, 0.15, 0.20, 0.25])
    else:
        ax.set_xticks([0, 10, 20, 30, 40])
        ax.set_yticks([0.00, 0.04, 0.08, 0.12])
    ax.tick_params(length=2.2, pad=1.5)
    ax.set_xlabel("+ alleles", fontsize=7, labelpad=2)
    if i == 0:
        ax.set_ylabel("Probability")

ov = fig.add_axes([0, 0, 1, 1])
ov.set_axis_off()
ov.set_xticks([])
ov.set_yticks([])
ov.set_xlim(0, 1)
ov.set_ylim(0, 1)

ov.text(0.016, 0.978, "a", ha="left", va="top", fontsize=10, fontweight="bold", color="#000000")
ov.text(0.046, 0.978, "Discrete to continuous", ha="left", va="top", fontsize=8,
        fontweight="bold", color="#000000")
ov.text(0.046, 0.946,
        "F2 additive model: n independent loci, dosage 0/1/2 with probabilities 1/4, 1/2, 1/4.  "
        "Mean = n, variance = n/2.",
        ha="left", va="top", fontsize=7, color="#000000")

ov.text(0.016, 0.508, "b", ha="left", va="top", fontsize=10, fontweight="bold", color="#000000")
ov.text(0.046, 0.508, "Fisher 1918 variance partition", ha="left", va="top", fontsize=8,
        fontweight="bold", color="#000000")
ov.text(0.046, 0.476,
        "VP = VG + VE;  VG = VA + VD.  Schematic, not an empirical partition.  "
        "Fisher 1918, Trans. R. Soc. Edinb. 52:399-433.",
        ha="left", va="top", fontsize=7, color="#000000")

bs.panel(ov, 0.030, 0.128, 0.940, 0.318, "Phenotypic variance  VP", fc="#FFFFFF")
bs.panel(ov, 0.050, 0.148, 0.590, 0.228, "Genetic variance  VG", fc=bs.BLUE_BG)
bs.panel(ov, 0.660, 0.148, 0.285, 0.228, "Environment  VE",
         "No value assigned.\nNot set by the\nadditive F2 model.",
         fc=bs.GREY_LIGHT)
bs.panel(ov, 0.070, 0.162, 0.270, 0.162, "Additive  VA",
         "Panel a: VA = n/2\nn = 20: VA = 10",
         fc="#FFFFFF")
bs.panel(ov, 0.355, 0.162, 0.265, 0.162, "Dominance  VD",
         "Panel a: VD = 0\neffects additive",
         fc="#FFFFFF")

ov.text(0.030, 0.018,
        "Numbers in VA and VD are the additive F2 model of panel a, not empirical estimates.\n"
        "Dominance is a separate Mendelian term if the heterozygote is not intermediate.\n"
        "Epistasis VI is omitted.  DOI 10.1017/S0080456800012163.",
        ha="left", va="bottom", fontsize=7, color="#000000", linespacing=1.22)

bs.save(fig, os.path.join(out, "fig01_4_polygenic_convergence"))
