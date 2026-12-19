"""Figure 9.3: Pennings-Hermisson regimes for soft sweeps from recurrent mutation,
standing variation, and migration.

Usage: python -B fig09_3_soft_sweep_regimes.py OUTDIR
No random numbers.

Two population-scaled mutation rates appear in the source papers and must not
be mixed:
- Pennings and Hermisson 2006 (Mol Biol Evol 23:1076-1084) analyse a haploid
  population and define Theta = 2 Ne u and M = 2 Ne m. Their first-order
  soft-sweep probability in a sample of n copies is
      P(soft) = 1 - prod_{i=1}^{n-1} i / (i + Theta).
  They state that soft sweeps from recurrent mutation are rare for Theta < 0.01,
  appear in about 5% of cases for Theta between 0.01 and 0.02, occupy a
  transitional range for 0.01 < Theta < 1, and are almost universal for
  Theta > 1. Migration uses the same Ewens form with Theta replaced by M.
- Hermisson and Pennings 2005 (Genetics 169:2335-2352) analyse a diploid
  population and define Theta_u = 4 Ne u.

The plotted Ewens curves in panels (a) and (c) use the 2006 haploid Theta
(and M). They are not drawn on the 2005 diploid scale Theta_u = 4 Ne u.
Because Theta_u = 2 * Theta, a numerical value on this figure is half the
corresponding diploid 4 Ne u value.

Panel (a). Recurrent mutation. Sample sizes n = 20 and n = 50 are shown so
the curves are not a redraw of Figure 9.2 (n = 2, 10, 100). Regime bands
follow the 2006 text: Theta < 0.01 rare; 0.01 < Theta < 1 transitional;
Theta > 1 almost all soft.

Panel (b). Standing variation, kept as an illustrative establishment
calculation. Hermisson and Pennings 2005 treat copies of a previously
neutral allele present when selection starts as independently escaping
stochastic loss. With heterozygous advantage, the establishment probability
of one copy is about 2 h s_b. If k copies are present, the number that
establish is modelled here as Binomial(k, p_est). A sweep is soft if more
than one copy contributes. Conditioning on at least one establishment,
    P(soft | k, p_est) = 1 - [k p_est (1-p_est)^{k-1}] / [1 - (1-p_est)^k].
For k = 1 this probability is 0. A Poisson approximation with
lambda = k p_est gives the unconditional probability
    Pr(K > 1) = 1 - (1 + lambda) exp(-lambda),
which is printed for comparison and is not the plotted curve. The p_est
values are illustrative theoretical establishment probabilities, not
empirical estimates. This panel is not on the Theta axis of panel (a).

Panel (c). Computed comparison of the three sources at two illustrative
input levels each. Recurrent mutation and migration use the 2006 haploid
definitions Theta = 2 Ne u and M = 2 Ne m, with the same numerical values
0.01 and 1 as the regime boundaries in panel (a). Standing variation uses
the binomial establishment model of panel (b) with p_est = 0.01. Parameter
values are illustrative, not taken from a population sample.
"""
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()


def p_hard(n, th):
    th = np.asarray(th, dtype=float)
    i = np.arange(1, n)[:, None]
    return np.prod(i / (i + th[None, :]), axis=0)


def p_soft_ewens(n, th):
    return 1.0 - p_hard(n, th)


def p_soft_standing(k, p_est):
    """Binomial establishment; conditioned on at least one copy establishing."""
    k = np.asarray(k, dtype=float)
    p = float(p_est)
    p_one = k * p * (1.0 - p) ** (k - 1.0)
    p_any = 1.0 - (1.0 - p) ** k
    out_p = np.zeros_like(k, dtype=float)
    ok = p_any > 0
    out_p[ok] = 1.0 - p_one[ok] / p_any[ok]
    out_p[k <= 1] = 0.0
    return out_p


def p_soft_standing_poisson_uncond(k, p_est):
    lam = np.asarray(k, dtype=float) * float(p_est)
    return 1.0 - (1.0 + lam) * np.exp(-lam)


# 2006 haploid Theta = 2 Ne u
Theta = np.logspace(-3, 2, 500)
n_a, n_b = 20, 50
ps20 = p_soft_ewens(n_a, Theta)
ps50 = p_soft_ewens(n_b, Theta)
ph20 = p_hard(n_a, Theta)

print("Figure 9.3 recurrent-mutation Ewens probabilities (2006 haploid Theta = 2 Ne u)")
print("Diploid conversion: Theta_u (2005) = 4 Ne u = 2 * Theta")
for n, ps in [(n_a, ps20), (n_b, ps50)]:
    print(
        "n=%d: P(soft) at Theta 0.01 %.3f, 0.02 %.3f, 1 %.3f; P(hard) at 0.01 %.3f, 0.02 %.3f, 1 %.3f"
        % (
            n,
            np.interp(0.01, Theta, ps),
            np.interp(0.02, Theta, ps),
            np.interp(1.0, Theta, ps),
            np.interp(0.01, Theta, 1.0 - ps),
            np.interp(0.02, Theta, 1.0 - ps),
            np.interp(1.0, Theta, 1.0 - ps),
        )
    )

k_grid = np.arange(1, 201)
p_ests = [0.005, 0.01, 0.02]
print("Figure 9.3 standing-variation binomial P(soft | at least one copy establishes)")
for p_est in p_ests:
    for k in (1, 2, 5, 10, 20, 50, 100):
        print(
            "p_est=%.3f k=%d: P(soft|establish) %.3f; Poisson Pr(K>1) %.3f"
            % (p_est, k, p_soft_standing([k], p_est)[0], p_soft_standing_poisson_uncond([k], p_est)[0])
        )

# Panel (c) comparison values; mutation/migration on the 2006 haploid scale
cmp_labels = [
    "Mutation\n$\\Theta$ = 0.01",
    "Mutation\n$\\Theta$ = 1",
    "Standing\nk = 2",
    "Standing\nk = 40",
    "Migration\nM = 0.01",
    "Migration\nM = 1",
]
cmp_vals = [
    float(p_soft_ewens(n_a, [0.01])[0]),
    float(p_soft_ewens(n_a, [1.0])[0]),
    float(p_soft_standing([2], 0.01)[0]),
    float(p_soft_standing([40], 0.01)[0]),
    float(p_soft_ewens(n_a, [0.01])[0]),
    float(p_soft_ewens(n_a, [1.0])[0]),
]
print("Figure 9.3 panel c comparison (n = 20 for Ewens; Theta and M on the 2006 haploid scale; p_est = 0.01 for standing variation)")
for lab, val in zip(cmp_labels, cmp_vals):
    print("  %s: P(soft) %.3f" % (lab.replace("\n", " "), val))

fig = plt.figure(figsize=(160 * bs.MM, 158 * bs.MM))

a1 = fig.add_axes([0.10, 0.71, 0.86, 0.23])
a1.axvspan(1e-3, 0.01, color=bs.RED_BG, lw=0, zorder=0)
a1.axvspan(0.01, 1.0, color=bs.GREY_LIGHT, lw=0, zorder=0)
a1.axvspan(1.0, 100, color=bs.BLUE_BG, lw=0, zorder=0)
a1.plot(Theta, ps20, color=bs.BLUE, lw=1.4, label="P(soft), n = 20")
a1.plot(Theta, ps50, color=bs.PURPLE, lw=1.4, label="P(soft), n = 50")
a1.plot(Theta, ph20, color=bs.ORANGE, lw=1.3, ls="--", label="P(hard), n = 20")
a1.axvline(0.01, color=bs.GREY_TXT, lw=0.6, ls=":")
a1.axvline(1.0, color=bs.GREY_TXT, lw=0.6, ls=":")
a1.set_xscale("log")
a1.minorticks_off()
a1.set_xlim(1e-3, 100)
a1.set_xticks([1e-3, 1e-2, 0.1, 1, 10, 100])
a1.set_xticklabels(["0.001", "0.01", "0.1", "1", "10", "100"])
a1.set_ylim(0, 1.28)
a1.set_yticks([0, 0.25, 0.5, 0.75, 1])
a1.set_xlabel(r"Population-scaled beneficial mutation rate, $\Theta = 2N_e u$")
a1.set_ylabel("Probability in the sample")
# Open space to the right of Θ = 1: P(soft) is near 1 and P(hard) is near 0.
a1.legend(
    frameon=True,
    facecolor="white",
    edgecolor="none",
    framealpha=1.0,
    loc="center",
    bbox_to_anchor=(0.80, 0.48),
    fontsize=7,
)
a1.text(0.0032, 1.18, "rare\n$\\Theta$ < 0.01", ha="center", va="top", fontsize=6.5, color="#000000")
a1.text(0.10, 1.18, "transitional\n0.01 < $\\Theta$ < 1", ha="center", va="top", fontsize=6.5, color="#000000")
a1.text(10, 1.18, "almost all soft\n$\\Theta$ > 1", ha="center", va="top", fontsize=6.5, color="#000000")
a1.text(-0.10, 1.06, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")

a2 = fig.add_axes([0.10, 0.40, 0.86, 0.23])
cols = [bs.BLUE, bs.ORANGE, bs.GREEN]
for p_est, col in zip(p_ests, cols):
    a2.plot(
        k_grid,
        p_soft_standing(k_grid, p_est),
        color=col,
        lw=1.4,
        label=r"$p_{\mathrm{est}} = 2hs = %.3f$" % p_est,
    )
a2.set_xlim(1, 200)
a2.set_ylim(0, 1.48)
a2.set_yticks([0, 0.25, 0.5, 0.75, 1])
a2.set_xlabel("Copies present when selection starts, k")
a2.set_ylabel("P(soft | at least one copy establishes)")
a2.legend(
    frameon=True,
    facecolor="white",
    edgecolor="none",
    framealpha=1.0,
    loc="upper right",
    bbox_to_anchor=(0.99, 0.99),
    fontsize=7,
)
a2.text(
    0.02,
    0.96,
    r"Binomial establishment; illustrative $p_{\mathrm{est}}$, not empirical",
    transform=a2.transAxes,
    ha="left",
    va="top",
    fontsize=6.5,
    color="#000000",
)
a2.text(-0.10, 1.06, "b", transform=a2.transAxes, fontsize=10, fontweight="bold", va="bottom")

a3 = fig.add_axes([0.10, 0.11, 0.86, 0.21])
x = np.arange(len(cmp_vals))
bar_cols = [bs.BLUE, bs.BLUE, bs.ORANGE, bs.ORANGE, bs.GREEN, bs.GREEN]
a3.bar(x, cmp_vals, color=bar_cols, width=0.72, edgecolor="#333333", linewidth=0.4)
for i, val in enumerate(cmp_vals):
    a3.text(i, val + 0.03, "%.3f" % val, ha="center", va="bottom", fontsize=6.5)
a3.set_xticks(x)
a3.set_xticklabels(cmp_labels, fontsize=6.5)
a3.set_ylim(0, 1.18)
a3.set_yticks([0, 0.25, 0.5, 0.75, 1])
a3.set_ylabel("P(soft sweep)")
a3.set_xlabel("Adaptive source")
a3.text(-0.10, 1.06, "c", transform=a3.transAxes, fontsize=10, fontweight="bold", va="bottom")

bs.save(fig, os.path.join(out, "fig09_3_soft_sweep_regimes"))
