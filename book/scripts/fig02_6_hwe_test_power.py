"""Figure 2.6: power and type I error of Hardy–Weinberg tests.

Usage: python -B fig02_6_hwe_test_power.py OUTDIR
Seed 20261126.

Panel (a). Power of the two-sided exact test at alpha = 0.05 against
sample size, for FIS = 0.05, 0.10 and 0.20 at minor-allele frequency 0.20.
Each point is the rejection rate in N_REP independent samples.

Panel (b). Type I error under Hardy–Weinberg proportions at n = 200,
against minor-allele frequency, for the chi-square test, the standard
exact test and the mid-p exact test.

Exact probabilities use the conditional distribution of the heterozygote
count given the allele counts (Levene 1949; Haldane 1954; Wigginton,
Cutler and Abecasis 2005). The mid-p value subtracts half the probability
of the observed table (Graffelman and Moreno 2013).
"""
import math
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

SEED = 20261126
N_REP = 2000
ALPHA = 0.05
MAF_POWER = 0.20
N_VALUES = (50, 100, 200, 400, 800, 1600)
F_VALUES = (0.05, 0.10, 0.20)
N_TYPE1 = 200
MAF_TYPE1 = (0.02, 0.05, 0.10, 0.20, 0.35, 0.50)


def log_choose(n, k):
    if k < 0 or k > n:
        return float("-inf")
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def het_counts(n, n_a):
    """Possible heterozygote counts given n diploids and n_A allele copies."""
    n_minor_alleles = n_a
    lo = n_minor_alleles % 2
    hi = min(n_minor_alleles, 2 * n - n_minor_alleles)
    return list(range(lo, hi + 1, 2))


def exact_probs(n, n_a):
    """Conditional probabilities of each heterozygote count under HWE."""
    counts = het_counts(n, n_a)
    n_a_alleles = n_a
    n_b = 2 * n - n_a
    logs = []
    for n_het in counts:
        n_aa = (n_a_alleles - n_het) // 2
        n_bb = (n_b - n_het) // 2
        if n_aa < 0 or n_bb < 0 or n_aa + n_het + n_bb != n:
            logs.append(float("-inf"))
            continue
        logp = (
            log_choose(n, n_aa)
            + log_choose(n - n_aa, n_het)
            + n_het * math.log(2.0)
            + log_choose(2 * n, n_a_alleles)
            - log_choose(2 * n, n_a_alleles)  # placeholder, replaced below
        )
        # Standard conditional probability:
        # P = [n! / (n_AA! n_Aa! n_aa!)] * 2^{n_Aa} * n_A! n_a! / (2n)!
        logp = (
            math.lgamma(n + 1)
            - math.lgamma(n_aa + 1)
            - math.lgamma(n_het + 1)
            - math.lgamma(n_bb + 1)
            + n_het * math.log(2.0)
            + math.lgamma(n_a_alleles + 1)
            + math.lgamma(n_b + 1)
            - math.lgamma(2 * n + 1)
        )
        logs.append(logp)
    logs = np.array(logs, dtype=float)
    m = np.max(logs)
    probs = np.exp(logs - m)
    probs = probs / probs.sum()
    return counts, probs


def exact_pvalues(n, n_aa, n_het, n_bb):
    n_a = 2 * n_aa + n_het
    counts, probs = exact_probs(n, n_a)
    try:
        idx = counts.index(n_het)
    except ValueError:
        return 1.0, 1.0
    p_obs = probs[idx]
    # two-sided exact: sum probabilities <= observed probability
    p_exact = float(probs[probs <= p_obs + 1e-15].sum())
    p_mid = p_exact - 0.5 * float(p_obs)
    return min(p_exact, 1.0), min(max(p_mid, 0.0), 1.0)


def chi_square_p(n, n_aa, n_het, n_bb):
    p = (2 * n_aa + n_het) / (2.0 * n)
    q = 1.0 - p
    e_aa = n * p * p
    e_het = n * 2.0 * p * q
    e_bb = n * q * q
    # Avoid division by zero when an allele is absent.
    chi = 0.0
    for obs, exp in ((n_aa, e_aa), (n_het, e_het), (n_bb, e_bb)):
        if exp > 0:
            chi += (obs - exp) ** 2 / exp
    # Survival function of chi-square with 1 df: erfc(sqrt(chi/2))
    return math.erfc(math.sqrt(chi / 2.0))


def draw_genotypes(rng, n, p, f):
    het = 2.0 * p * (1.0 - p) * (1.0 - f)
    hom_a = p * p + f * p * (1.0 - p)
    hom_b = (1.0 - p) ** 2 + f * p * (1.0 - p)
    probs = np.array([hom_a, het, hom_b], dtype=float)
    probs = np.clip(probs, 0.0, None)
    probs = probs / probs.sum()
    counts = rng.multinomial(n, probs)
    return int(counts[0]), int(counts[1]), int(counts[2])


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
    plt.rcParams["svg.hashsalt"] = "fig02_6_hwe_test_power"
    plt.rcParams["font.size"] = 7
    plt.rcParams["legend.fontsize"] = 7

    rng = np.random.default_rng(SEED)
    print("Figure 2.6 HWE test power and type I error")
    print("  seed %d  replicates %d  alpha %.2f" % (SEED, N_REP, ALPHA))

    power = {f: [] for f in F_VALUES}
    for n in N_VALUES:
        for f in F_VALUES:
            reject = 0
            for _ in range(N_REP):
                n_aa, n_het, n_bb = draw_genotypes(rng, n, MAF_POWER, f)
                p_exact, _ = exact_pvalues(n, n_aa, n_het, n_bb)
                if p_exact < ALPHA:
                    reject += 1
            rate = reject / N_REP
            power[f].append(rate)
            print("  power n=%d F=%.2f MAF=%.2f exact reject=%.4f"
                  % (n, f, MAF_POWER, rate))

    type1 = {"chi-square": [], "exact": [], "mid-p": []}
    for maf in MAF_TYPE1:
        rej = {"chi-square": 0, "exact": 0, "mid-p": 0}
        for _ in range(N_REP):
            n_aa, n_het, n_bb = draw_genotypes(rng, N_TYPE1, maf, 0.0)
            p_chi = chi_square_p(N_TYPE1, n_aa, n_het, n_bb)
            p_exact, p_mid = exact_pvalues(N_TYPE1, n_aa, n_het, n_bb)
            if p_chi < ALPHA:
                rej["chi-square"] += 1
            if p_exact < ALPHA:
                rej["exact"] += 1
            if p_mid < ALPHA:
                rej["mid-p"] += 1
        for key in type1:
            rate = rej[key] / N_REP
            type1[key].append(rate)
            print("  type I n=%d MAF=%.2f %s reject=%.4f"
                  % (N_TYPE1, maf, key, rate))

    fig = plt.figure(figsize=(183 * bs.MM, 92 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.16, 0.37, 0.72])
    ax_b = fig.add_axes([0.59, 0.16, 0.37, 0.72])

    colors = [bs.BLUE, bs.ORANGE, bs.RED]
    markers = ["o", "s", "D"]
    for f, color, marker in zip(F_VALUES, colors, markers):
        ax_a.plot(N_VALUES, power[f], color=color, lw=1.3, marker=marker,
                  ms=4.0, label="FIS = %.2f" % f)
    ax_a.axhline(0.80, color="#333333", lw=0.7, ls="--", zorder=1)
    ax_a.set_xscale("log")
    ax_a.set_xlim(40, 2000)
    ax_a.set_ylim(-0.04, 1.06)
    ax_a.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_a.set_xticks(N_VALUES)
    ax_a.set_xticklabels([str(n) for n in N_VALUES])
    ax_a.set_xlabel("Sample size")
    ax_a.set_ylabel("Exact-test power")
    ax_a.legend(loc="upper left", bbox_to_anchor=(0.02, 0.98), frameon=False,
                fontsize=7, handlelength=1.6)
    ax_a.text(-0.02, 1.02, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom", ha="left")

    styles = (
        ("chi-square", bs.RED, "o", "Chi-square"),
        ("exact", bs.BLUE, "s", "Exact"),
        ("mid-p", bs.GREEN, "D", "Mid-p"),
    )
    x = np.arange(len(MAF_TYPE1))
    for key, color, marker, label in styles:
        ax_b.plot(x, type1[key], color=color, lw=1.3, marker=marker,
                  ms=4.0, label=label)
    ax_b.axhline(ALPHA, color="#333333", lw=0.7, ls="--", zorder=1)
    ax_b.set_xlim(-0.35, len(MAF_TYPE1) - 0.65)
    ax_b.set_ylim(-0.004, 0.125)
    ax_b.set_yticks([0.00, 0.02, 0.04, 0.05, 0.06, 0.08, 0.10, 0.12])
    ax_b.set_xticks(x)
    ax_b.set_xticklabels(["%.2f" % m for m in MAF_TYPE1])
    ax_b.set_xlabel("Minor-allele frequency")
    ax_b.set_ylabel("Type I error at n = 200")
    ax_b.legend(loc="upper right", bbox_to_anchor=(0.98, 0.98), frameon=False,
                fontsize=7, handlelength=1.6)
    ax_b.text(-0.02, 1.02, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom", ha="left")

    save_figure(fig, os.path.join(out, "fig02_6_hwe_test_power"))


if __name__ == "__main__":
    main()
