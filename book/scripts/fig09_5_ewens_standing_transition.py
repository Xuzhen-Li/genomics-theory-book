"""Figure 9.5: Ewens haplotype-number distribution and standing-variation
soft-sweep probabilities.

Usage: python -B fig09_5_ewens_standing_transition.py OUTDIR
No random numbers.

Two population-scaled mutation rates are kept distinct.
- Hermisson and Pennings 2005 analyse a diploid population and define
  Theta_u = 4 Ne u.
- Pennings and Hermisson 2006 analyse a haploid population and define
  Theta = 2 Ne u. Because Theta_u = 2 Theta, the Ewens formulae below
  are evaluated at the 2006 haploid Theta, and the upper axis reports
  the corresponding 2005 diploid Theta_u.

Panel (a). Ewens sampling probabilities for the number of independent
ancestral haplotypes K in a sample of n = 20 (Pennings and Hermisson
2006, equation 12):
    Pr(K = k | n, Theta) = Theta^k |S_n^{(k)}| / Theta^{(n)},
where S_n^{(k)} is the unsigned Stirling number of the first kind and
Theta^{(n)} = Theta (Theta+1) ... (Theta+n-1). Curves show k = 1
(hard in the sample), k = 2, k = 3 and k >= 4.

Panel (b). Expected number of ancestral haplotypes
    E[K] = sum_{i=0}^{n-1} Theta / (Theta + i)
for n = 20 and n = 50, together with P(K = 1) for n = 20.

Panel (c). Standing-variation Poisson approximation of Hermisson and
Pennings 2005. If the beneficial allele has frequency x when selection
starts, the number of copies that escape stochastic loss is
approximately Poisson with mean lambda = 2 h alpha_b x, where
alpha_b = 2 Ne s_b. The plotted additive case uses h = 1/2, so
lambda = 2 Ne s_b x. The unconditional probability that more than one
copy establishes is
    P(k > 1) = 1 - (1 + lambda) exp(-lambda).
Curves are shown against initial frequency x for four values of
2 Ne s_b. This panel is not conditioned on fixation.

Panel (d). Transition regime for recurrent mutation at n = 20:
P(K = 1), P(K = 2) and P(K >= 3) versus Theta, with the 2006 bands
Theta < 0.01, 0.01 < Theta < 1 and Theta > 1.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

N_SAMPLE = 20
N_SAMPLE_B = 50
H_ADD = 0.5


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


def unsigned_stirling_first_kind(n):
    """Return c[k] = |S_n^{(k)}| for k = 0..n."""
    c = [0] * (n + 1)
    c[0] = 1
    for m in range(1, n + 1):
        nxt = [0] * (n + 1)
        for k in range(1, m + 1):
            nxt[k] = c[k - 1] + (m - 1) * c[k]
        c = nxt
    return c


STIRLING_20 = unsigned_stirling_first_kind(N_SAMPLE)
STIRLING_50 = unsigned_stirling_first_kind(N_SAMPLE_B)


def rising_factorial(theta, n):
    out = 1.0
    for i in range(n):
        out *= theta + i
    return out


def ewens_pk(n, theta, stirling):
    theta = float(theta)
    if theta <= 0.0:
        pk = np.zeros(n + 1)
        pk[1] = 1.0
        return pk
    denom = rising_factorial(theta, n)
    pk = np.zeros(n + 1)
    power = 1.0
    for k in range(1, n + 1):
        power *= theta
        pk[k] = stirling[k] * power / denom
    pk /= pk.sum()
    return pk


def p_k_equals(n, theta, k, stirling):
    return ewens_pk(n, theta, stirling)[k]


def p_k_ge(n, theta, kmin, stirling):
    pk = ewens_pk(n, theta, stirling)
    return float(pk[kmin:].sum())


def expected_k(n, theta):
    theta = float(theta)
    return float(sum(theta / (theta + i) for i in range(n)))


def p_soft_standing(lam):
    lam = np.asarray(lam, dtype=float)
    return 1.0 - (1.0 + lam) * np.exp(-lam)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["svg.hashsalt"] = "fig09_5_ewens_standing_transition"
    mpl.rcParams["pdf.fonttype"] = 42

    theta = np.logspace(-3, 1.2, 400)
    p1 = np.array([p_k_equals(N_SAMPLE, th, 1, STIRLING_20) for th in theta])
    p2 = np.array([p_k_equals(N_SAMPLE, th, 2, STIRLING_20) for th in theta])
    p3 = np.array([p_k_equals(N_SAMPLE, th, 3, STIRLING_20) for th in theta])
    pge4 = np.array([p_k_ge(N_SAMPLE, th, 4, STIRLING_20) for th in theta])
    ek20 = np.array([expected_k(N_SAMPLE, th) for th in theta])
    ek50 = np.array([expected_k(N_SAMPLE_B, th) for th in theta])

    print("Figure 9.5 Ewens haplotype-number probabilities, n = 20, haploid Theta = 2 Ne u")
    print("Diploid conversion: Theta_u = 4 Ne u = 2 * Theta")
    for th in (0.01, 0.02, 0.1, 1.0):
        pk = ewens_pk(N_SAMPLE, th, STIRLING_20)
        print(
            "Theta=%.2f Theta_u=%.2f: P(K=1) %.4f, P(K=2) %.4f, P(K=3) %.4f, P(K>=4) %.4f, E[K] %.4f"
            % (th, 2.0 * th, pk[1], pk[2], pk[3], pk[4:].sum(), expected_k(N_SAMPLE, th))
        )
        pk50 = ewens_pk(N_SAMPLE_B, th, STIRLING_50)
        print(
            "  n=50: P(K=1) %.4f, E[K] %.4f"
            % (pk50[1], expected_k(N_SAMPLE_B, th))
        )

    two_nes = [10.0, 50.0, 200.0, 1000.0]
    x = np.logspace(-5, -0.3, 400)
    print("Figure 9.5 standing-variation Poisson P(k>1), h = 1/2, lambda = 2 Ne s x")
    for alpha in two_nes:
        for freq in (1e-4, 1e-3, 1e-2, 5e-2):
            lam = alpha * freq
            print(
                "2Ne s=%.0f x=%.4f lambda=%.4f P(k>1)=%.4f"
                % (alpha, freq, lam, float(p_soft_standing(lam)))
            )

    fig = plt.figure(figsize=(160 * bs.MM, 188 * bs.MM))

    a1 = fig.add_axes([0.10, 0.755, 0.84, 0.175])
    a1.plot(theta, p1, color=bs.RED, lw=1.4, label="K = 1")
    a1.plot(theta, p2, color=bs.BLUE, lw=1.4, label="K = 2")
    a1.plot(theta, p3, color=bs.ORANGE, lw=1.4, label="K = 3")
    a1.plot(theta, pge4, color=bs.PURPLE, lw=1.4, label=r"K $\geq$ 4")
    a1.set_xscale("log")
    a1.minorticks_off()
    a1.set_xlim(1e-3, 10 ** 1.2)
    a1.set_xticks([1e-3, 1e-2, 0.1, 1, 10])
    a1.set_xticklabels(["0.001", "0.01", "0.1", "1", "10"])
    a1.set_ylim(0, 1.18)
    a1.set_yticks([0, 0.25, 0.5, 0.75, 1])
    a1.set_xlabel(r"Haploid beneficial mutation rate, $\Theta = 2N_e u$")
    a1.set_ylabel("Ewens probability")
    a1.legend(frameon=False, loc="center right", fontsize=7)
    a1.text(-0.10, 1.06, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")
    top = a1.twiny()
    top.set_xscale("log")
    top.set_xlim(a1.get_xlim())
    top.set_xticks([1e-3, 1e-2, 0.1, 1, 10])
    top.set_xticklabels(["0.002", "0.02", "0.2", "2", "20"])
    top.minorticks_off()
    top.set_xlabel(r"Diploid scaling, $\Theta_u = 4N_e u = 2\Theta$", fontsize=8)

    a2 = fig.add_axes([0.10, 0.445, 0.84, 0.175])
    a2.plot(theta, ek20, color=bs.BLUE, lw=1.4, label="E[K], n = 20")
    a2.plot(theta, ek50, color=bs.PURPLE, lw=1.4, label="E[K], n = 50")
    a2.set_xscale("log")
    a2.minorticks_off()
    a2.set_xlim(1e-3, 10 ** 1.2)
    a2.set_xticks([1e-3, 1e-2, 0.1, 1, 10])
    a2.set_xticklabels(["0.001", "0.01", "0.1", "1", "10"])
    a2.set_ylim(0, 26)
    a2.set_yticks([0, 5, 10, 15, 20, 25])
    a2.set_xlabel(r"Haploid beneficial mutation rate, $\Theta = 2N_e u$")
    a2.set_ylabel("Expected number of haplotypes")
    a2.legend(frameon=False, loc="upper left", fontsize=7)
    a2.text(-0.10, 1.06, "b", transform=a2.transAxes, fontsize=10, fontweight="bold", va="bottom")

    a3 = fig.add_axes([0.10, 0.085, 0.40, 0.195])
    cols = [bs.BLUE, bs.ORANGE, bs.GREEN, bs.RED]
    for alpha, col in zip(two_nes, cols):
        lam = alpha * x
        a3.plot(x, p_soft_standing(lam), color=col, lw=1.4, label=r"$2N_e s = %.0f$" % alpha)
    a3.set_xscale("log")
    a3.minorticks_off()
    a3.set_xlim(1e-5, 0.5)
    a3.set_xticks([1e-5, 1e-4, 1e-3, 1e-2, 1e-1])
    a3.set_xticklabels([r"$10^{-5}$", r"$10^{-4}$", r"$10^{-3}$", r"$10^{-2}$", r"$10^{-1}$"])
    a3.set_ylim(0, 1.18)
    a3.set_yticks([0, 0.25, 0.5, 0.75, 1])
    a3.set_xlabel(r"Initial frequency, $x$")
    a3.set_ylabel(r"$P(k > 1)$")
    a3.legend(frameon=False, loc="upper left", fontsize=7)
    a3.text(-0.20, 1.06, "c", transform=a3.transAxes, fontsize=10, fontweight="bold", va="bottom")

    a4 = fig.add_axes([0.58, 0.085, 0.36, 0.195])
    a4.axvspan(1e-3, 0.01, color=bs.RED_BG, lw=0, zorder=0)
    a4.axvspan(0.01, 1.0, color=bs.GREY_LIGHT, lw=0, zorder=0)
    a4.axvspan(1.0, 10 ** 1.2, color=bs.BLUE_BG, lw=0, zorder=0)
    a4.plot(theta, p1, color=bs.RED, lw=1.4, label="P(K = 1)")
    a4.plot(theta, p2, color=bs.BLUE, lw=1.4, label="P(K = 2)")
    pge3 = np.array([p_k_ge(N_SAMPLE, th, 3, STIRLING_20) for th in theta])
    a4.plot(theta, pge3, color=bs.ORANGE, lw=1.4, label=r"P(K $\geq$ 3)")
    a4.set_xscale("log")
    a4.minorticks_off()
    a4.set_xlim(1e-3, 10 ** 1.2)
    a4.set_xticks([1e-3, 1e-2, 0.1, 1, 10])
    a4.set_xticklabels(["0.001", "0.01", "0.1", "1", "10"])
    a4.set_ylim(0, 1.28)
    a4.set_yticks([0, 0.25, 0.5, 0.75, 1])
    a4.set_xlabel(r"$\Theta = 2N_e u$")
    a4.set_ylabel("Probability, n = 20")
    a4.legend(frameon=False, loc="center left", fontsize=7, bbox_to_anchor=(0.02, 0.42))
    a4.text(0.0032, 1.18, "rare", ha="center", va="top", fontsize=7)
    a4.text(0.10, 1.18, "transitional", ha="center", va="top", fontsize=7)
    a4.text(4.0, 1.18, "soft", ha="center", va="top", fontsize=7)
    a4.text(-0.22, 1.02, "d", transform=a4.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig09_5_ewens_standing_transition")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    print("svg image tags", open(path + ".svg", encoding="utf-8").read().count("<image"))
    print("svg dc:date", "<dc:date>" in open(path + ".svg", encoding="utf-8").read())
    print("bookstyle.check", bs.check(fig))


if __name__ == "__main__":
    main()
