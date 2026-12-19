"""Figure 12b.5: barrier strength, coupling and linkage disequilibrium.

Usage: python -B fig12b_5_barrier_coupling_ld.py OUTDIR
Seed 20261126 is fixed. The barrier integral and the linkage-disequilibrium
curves are deterministic. The multilocus widths come from a deterministic
recursion started from a fixed parental contact.

Panel (a) uses the underdominant cline of width w = sqrt(8) sigma / sqrt(s)
with sigma = 1 and s = 0.05. Mean fitness is W = 1 - 2 s p (1 - p).
Barton's barrier integral for a neutral marker that recombines at rate r
with the selected locus is
    B = integral [ W(x)^(-1/r) - 1 ] dx
(Barton 1986; Westram et al. 2022). The coupling ratio is theta = s / r.
Panel (b) converts that barrier into an effective-migration ratio for a
reference span L = 40 sigma:
    m_e / m = L / (L + B).
Panel (c) plots linkage disequilibrium across the two-locus stepping stone
used for Figure 12b.4c, at r = 0.02 and r = 0.005, after 6,000 generations.
    The script also prints four-locus mean cline widths against theta; those
widths are quoted in the chapter and are not drawn here. The multilocus
recursion uses exact diploid zygotic selection: the fitness of a zygote is
the product, over loci, of 1 - s when the two haplotypes differ at that
locus and 1 otherwise.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

SEED = 20261126
SIGMA = 1.0
S_REF = 0.05
SPAN = 40.0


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


def barrier_strength(sigma, s, r, half=140.0, n=56001):
    w = np.sqrt(8.0) * sigma / np.sqrt(s)
    x = np.linspace(-half, half, n)
    p = 0.5 * (1.0 + np.tanh(2.0 * x / w))
    fitness = 1.0 - 2.0 * s * p * (1.0 - p)
    integrand = fitness ** (-1.0 / r) - 1.0
    return float(np.trapezoid(integrand, x)), w


def two_locus_diseq(r, s=0.05, m=0.20, n=121, gens=6000):
    x = np.zeros((n, 4))
    mid = n // 2
    x[:mid, 0] = 1.0
    x[mid:, 3] = 1.0
    x[mid] = 0.25
    for _ in range(gens):
        left = np.vstack([x[:1], x[:-1]])
        right = np.vstack([x[1:], x[-1:]])
        x = (1.0 - m) * x + 0.5 * m * (left + right)
        p_s = x[:, 2] + x[:, 3]
        p_m = x[:, 1] + x[:, 3]
        diseq = x[:, 3] - p_s * p_m
        dp = s * p_s * (1.0 - p_s) * (2.0 * p_s - 1.0)
        p_s2 = np.clip(p_s + dp, 1e-12, 1.0 - 1e-12)
        denom = np.maximum(p_s * (1.0 - p_s), 1e-12)
        p_m2 = np.clip(p_m + dp * (diseq / denom), 1e-12, 1.0 - 1e-12)
        diseq2 = (1.0 - r) * diseq
        d_lo = np.maximum(-p_s2 * p_m2, -(1.0 - p_s2) * (1.0 - p_m2))
        d_hi = np.minimum(p_s2 * (1.0 - p_m2), (1.0 - p_s2) * p_m2)
        diseq2 = np.clip(diseq2, d_lo, d_hi)
        x[:, 3] = p_s2 * p_m2 + diseq2
        x[:, 2] = p_s2 * (1.0 - p_m2) - diseq2
        x[:, 1] = (1.0 - p_s2) * p_m2 - diseq2
        x[:, 0] = (1.0 - p_s2) * (1.0 - p_m2) + diseq2
        x = np.clip(x, 0.0, None)
        x /= x.sum(axis=1, keepdims=True)
    p_s = x[:, 2] + x[:, 3]
    p_m = x[:, 1] + x[:, 3]
    diseq = x[:, 3] - p_s * p_m
    pos = np.arange(n) - mid
    return pos, diseq


def multilocus_width(nloc, s, r_adj, m, n_demes=101, gens=2200):
    n_hap = 1 << nloc
    freq = np.zeros((n_demes, n_hap))
    mid = n_demes // 2
    freq[:mid, 0] = 1.0
    freq[mid:, n_hap - 1] = 1.0
    freq[mid] = 1.0 / n_hap
    alleles = np.array([[(h >> k) & 1 for k in range(nloc)] for h in range(n_hap)], dtype=float)

    pair = np.zeros((n_hap, n_hap, n_hap))
    nmask = 1 << (nloc - 1)
    for h1 in range(n_hap):
        for h2 in range(n_hap):
            probs = np.zeros(n_hap)
            for mask in range(nmask):
                pr = 1.0
                for i in range(nloc - 1):
                    pr *= r_adj if ((mask >> i) & 1) else (1.0 - r_adj)
                for start in (0, 1):
                    out = 0
                    src = start
                    for k in range(nloc):
                        if k > 0 and ((mask >> (k - 1)) & 1):
                            src ^= 1
                        parent = h1 if src == 0 else h2
                        out |= ((parent >> k) & 1) << k
                    probs[out] += 0.5 * pr
            pair[h1, h2] = probs

    fit_het = np.ones((n_hap, n_hap))
    for k in range(nloc):
        differ = alleles[:, k][:, None] != alleles[:, k][None, :]
        fit_het *= np.where(differ, 1.0 - s, 1.0)

    for _ in range(gens):
        left = np.vstack([freq[:1], freq[:-1]])
        right = np.vstack([freq[1:], freq[-1:]])
        freq = (1.0 - m) * freq + 0.5 * m * (left + right)
        nxt = np.empty_like(freq)
        for d in range(n_demes):
            hap = freq[d]
            wi = fit_het @ hap
            wbar = float(hap @ wi)
            sel = hap * wi / wbar
            nxt[d] = np.einsum("a,b,abh->h", sel, sel, pair)
        freq = nxt
        freq /= freq.sum(axis=1, keepdims=True)

    p = freq @ alleles
    pos = np.arange(n_demes) - mid
    widths = []
    for k in range(nloc):
        slope = np.gradient(p[:, k], pos.astype(float))
        widths.append(1.0 / np.max(np.abs(slope)))
    return float(np.mean(widths)), widths


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig12b_5_barrier_coupling_ld"
    np.random.default_rng(SEED)

    fig = plt.figure(figsize=(180 * bs.MM, 124 * bs.MM))
    ax_a = fig.add_axes([0.11, 0.58, 0.35, 0.35])
    ax_b = fig.add_axes([0.60, 0.58, 0.35, 0.35])
    ax_c = fig.add_axes([0.11, 0.10, 0.84, 0.35])

    theta = np.array([0.10, 0.20, 0.40, 0.70, 1.00, 1.50, 2.00, 3.00, 4.00, 5.00])
    barriers = []
    ratios = []
    print("Figure 12b.5a barrier integral, sigma=1, s=0.05, span L=40")
    for th in theta:
        r = S_REF / th
        bval, w = barrier_strength(SIGMA, S_REF, r)
        me = SPAN / (SPAN + bval)
        barriers.append(bval)
        ratios.append(me)
        print("  theta=%.2f  r=%.4f  B=%.4f  B/sigma=%.4f  me/m=%.4f  w=%.4f" % (
            th, r, bval, bval / SIGMA, me, w))
    barriers = np.array(barriers)
    ratios = np.array(ratios)

    ax_a.plot(theta, barriers / SIGMA, color=bs.BLUE, lw=1.5, marker="o", ms=3.2)
    ax_a.set_xlabel("Coupling ratio θ = s / r")
    ax_a.set_ylabel("Barrier strength B / σ")
    ax_a.set_xlim(0.0, 5.2)
    ax_a.set_xticks([0, 1, 2, 3, 4, 5])
    ax_a.set_ylim(-5.0, 110.0)
    ax_a.set_yticks([0, 20, 40, 60, 80, 100])
    ax_a.axvline(1.0, color="#333333", lw=0.7, ls=":")
    ax_a.text(1.12, 100.0, "θ = 1", fontsize=7, color="#333333", va="top")

    ax_b.plot(theta, ratios, color=bs.ORANGE, lw=1.4, marker="s", ms=3.0,
              markerfacecolor="white", markeredgewidth=0.9, markeredgecolor=bs.ORANGE)
    ax_b.set_xlabel("Coupling ratio θ = s / r")
    ax_b.set_ylabel("Effective migration m_e / m")
    ax_b.set_xlim(0.0, 5.2)
    ax_b.set_xticks([0, 1, 2, 3, 4, 5])
    ax_b.set_ylim(0.0, 1.08)
    ax_b.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_b.axvline(1.0, color="#333333", lw=0.7, ls=":")
    ax_b.text(1.12, 0.16, "θ = 1", fontsize=7, color="#333333", va="bottom")

    print("Figure 12b.5c linkage disequilibrium")
    for r, col, ls, lab in (
        (0.02, bs.PURPLE, "--", "r = 0.02"),
        (0.005, bs.RED, "-", "r = 0.005"),
    ):
        pos, diseq = two_locus_diseq(r)
        print("  r=%.3f  max D=%.4f  D at centre=%.4f  D at deme 20=%.4f" % (
            r, float(np.max(diseq)), float(diseq[len(diseq) // 2]), float(diseq[np.where(pos == 20)[0][0]])))
        ax_c.plot(pos, diseq, color=col, lw=1.4, ls=ls, label=lab)
    ax_c.set_xlim(-60, 60)
    ax_c.set_xticks([-60, -40, -20, 0, 20, 40, 60])
    ax_c.set_ylim(-0.01, 0.30)
    ax_c.set_yticks([0.00, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30])
    ax_c.set_xlabel("Deme")
    ax_c.set_ylabel("Linkage disequilibrium D")
    ax_c.legend(frameon=False, loc="upper right", fontsize=7, handlelength=2.2)

    print("Figure 12b.5 multilocus widths, s=0.05, m=0.20")
    theta_m = (0.25, 0.50, 1.00, 2.00, 4.00)
    widths = []
    for th in theta_m:
        r_adj = S_REF / th
        mean_w, each = multilocus_width(4, S_REF, r_adj, 0.20)
        widths.append(mean_w)
        print("  theta=%.2f  r=%.4f  mean width=%.4f  locus widths=%s" % (
            th, r_adj, mean_w, ", ".join("%.4f" % v for v in each)))
    single = np.sqrt(8.0) * np.sqrt(0.20) / np.sqrt(S_REF)
    print("  single-locus reference width %.4f demes" % single)

    ax_a.text(-0.20, 1.05, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.18, 1.05, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_c.text(-0.08, 1.05, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig12b_5_barrier_coupling_ld")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    svg = open(path + ".svg", encoding="utf-8").read()
    print("svg image tags", svg.count("<image"))
    print("svg dc:date", "<dc:date>" in svg)


if __name__ == "__main__":
    main()
