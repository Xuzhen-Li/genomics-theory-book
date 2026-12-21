"""Figure 11.6: mutation load under epistasis, Fisher-Muller assembly, and Hill-Robertson fixation.

Usage: python -B fig11_6_epistasis_fisher_muller.py OUTDIR
Seed 20261126.

Panels (a) and (b) iterate an infinite haploid mutation-count model to
equilibrium. Fitness is exp(-s k^alpha), with alpha = 1 for multiplicative
effects, alpha = 1.25 for synergistic epistasis and alpha = 0.80 for
antagonistic epistasis. Sexual populations recombine freely.
Panel (c) measures the waiting time until a double beneficial mutant exceeds
frequency 0.50 in a two-locus haploid population.
Panel (d) estimates the fixation probability of a beneficial allele that starts
in coupling with a deleterious allele, against the recombination rate.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

SEED = 20261126
S_DEL = 0.03
KMAX = 320
U_GRID = np.array([0.20, 0.40, 0.60, 0.80, 1.00, 1.20, 1.40])
ALPHA = {"multiplicative": 1.00, "synergistic": 1.25, "antagonistic": 0.80}
N_FM = 800
S_BEN = 0.05
MU_BEN = 2.0e-5
R_FM = np.array([0.0, 0.01, 0.05, 0.10, 0.25, 0.50])
N_REP_FM = 40
N_HR = 400
S_HR_BEN = 0.04
S_HR_DEL = 0.03
R_HR = np.array([0.0, 0.005, 0.01, 0.02, 0.05, 0.10, 0.25, 0.50])
N_REP_HR = 2500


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


def fitness_vec(alpha):
    k = np.arange(KMAX + 1, dtype=float)
    return np.exp(-S_DEL * np.power(k, alpha))


def poisson_mutate(freq, U):
    pois = np.exp(-U)
    kernel = np.empty(KMAX + 1)
    kernel[0] = pois
    for j in range(1, KMAX + 1):
        pois *= U / j
        kernel[j] = pois
    conv = np.convolve(freq, kernel)
    out = np.zeros(KMAX + 1)
    out[:KMAX] = conv[:KMAX]
    out[KMAX] = conv[KMAX:].sum()
    return out / out.sum()


def _thin_matrix():
    import math
    thin = np.zeros((KMAX + 1, KMAX + 1))
    for k in range(KMAX + 1):
        thin[k, : k + 1] = [math.comb(k, j) * (0.5 ** k) for j in range(k + 1)]
    return thin


THIN = None


def sexual_recombine(freq):
    global THIN
    if THIN is None:
        THIN = _thin_matrix()
    gamete = THIN.T @ freq
    gamete /= gamete.sum()
    child = np.convolve(gamete, gamete)
    out = np.zeros(KMAX + 1)
    out[:KMAX] = child[:KMAX]
    out[KMAX] = child[KMAX:].sum()
    return out / out.sum()


def iterate_equilibrium(U, alpha, sexual, steps=3500):
    w = fitness_vec(alpha)
    freq = np.zeros(KMAX + 1)
    freq[0] = 1.0
    for _ in range(steps):
        selected = freq * w
        selected /= selected.sum()
        if sexual:
            selected = sexual_recombine(selected)
        freq = poisson_mutate(selected, U)
    if freq[KMAX] > 1e-6:
        raise SystemExit("KMAX too small for U=%.2f alpha=%.2f sexual=%s mass=%.3e" % (
            U, alpha, sexual, freq[KMAX]))
    mean_k = float(np.dot(np.arange(KMAX + 1), freq))
    mean_w = float(np.dot(w, freq))
    return mean_k, mean_w


def fisher_muller_wait(N, rec, rng, max_gen=4000):
    hap = np.array([1] * (N // 2) + [2] * (N - N // 2), dtype=np.int8)
    fitness = {0: 1.0, 1: 1.0 + S_BEN, 2: 1.0 + S_BEN, 3: 1.0 + 2.0 * S_BEN}
    for gen in range(1, max_gen + 1):
        w = np.array([fitness[int(h)] for h in hap])
        p = w / w.sum()
        p1 = rng.choice(N, size=N, p=p)
        if rec <= 0.0:
            hap = hap[p1].copy()
        else:
            p2 = rng.choice(N, size=N, p=p)
            sexual = rng.random(N) < rec
            child = hap[p1].copy()
            if np.any(sexual):
                h1 = hap[p1[sexual]]
                h2 = hap[p2[sexual]]
                take_a = rng.random(int(sexual.sum())) < 0.5
                take_b = rng.random(int(sexual.sum())) < 0.5
                A = np.where(take_a, (h1 & 1) != 0, (h2 & 1) != 0)
                B = np.where(take_b, (h1 & 2) != 0, (h2 & 2) != 0)
                child[sexual] = A.astype(np.int8) + 2 * B.astype(np.int8)
            hap = child
        flip_a = rng.random(N) < MU_BEN
        hap[flip_a] = hap[flip_a] ^ 1
        flip_b = rng.random(N) < MU_BEN
        hap[flip_b] = hap[flip_b] ^ 2
        if np.mean(hap == 3) >= 0.50:
            return gen
    return max_gen


def hill_robertson_fixation(N, rec, rng, reps):
    fitness = {
        0: 1.0,
        1: 1.0 + S_HR_BEN,
        2: 1.0 - S_HR_DEL,
        3: (1.0 + S_HR_BEN) * (1.0 - S_HR_DEL),
    }
    fixed = 0
    for _ in range(reps):
        hap = np.zeros(N, dtype=np.int8)
        hap[0] = 3
        t = 0
        while True:
            t += 1
            w = np.array([fitness[int(h)] for h in hap])
            p = w / w.sum()
            p1 = rng.choice(N, size=N, p=p)
            if rec <= 0.0:
                hap = hap[p1].copy()
            else:
                p2 = rng.choice(N, size=N, p=p)
                sexual = rng.random(N) < rec
                child = hap[p1].copy()
                if np.any(sexual):
                    h1 = hap[p1[sexual]]
                    h2 = hap[p2[sexual]]
                    take_a = rng.random(int(sexual.sum())) < 0.5
                    take_b = rng.random(int(sexual.sum())) < 0.5
                    A = np.where(take_a, (h1 & 1) != 0, (h2 & 1) != 0)
                    B = np.where(take_b, (h1 & 2) != 0, (h2 & 2) != 0)
                    child[sexual] = A.astype(np.int8) + 2 * B.astype(np.int8)
                hap = child
            ben = float(np.mean((hap & 1) != 0))
            if ben <= 0.0:
                break
            if ben >= 1.0:
                fixed += 1
                break
            if t > 20000:
                break
    return fixed / float(reps)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    plt.rcParams["font.size"] = 7
    plt.rcParams["axes.labelsize"] = 8
    plt.rcParams["axes.titlesize"] = 8
    plt.rcParams["xtick.labelsize"] = 7
    plt.rcParams["ytick.labelsize"] = 7
    plt.rcParams["legend.fontsize"] = 7
    mpl.rcParams["svg.hashsalt"] = "fig11_6_epistasis_fisher_muller"
    rng = np.random.default_rng(SEED)

    print("Figure 11.6a-b equilibrium load, s = %.2f, fitness = exp(-s k^alpha)" % S_DEL)
    eq = {}
    for name, alpha in ALPHA.items():
        eq[name] = {"sex_w": [], "asex_w": [], "sex_k": [], "asex_k": []}
        for U in U_GRID:
            k_a, w_a = iterate_equilibrium(float(U), alpha, sexual=False)
            k_s, w_s = iterate_equilibrium(float(U), alpha, sexual=True)
            eq[name]["asex_w"].append(w_a)
            eq[name]["sex_w"].append(w_s)
            eq[name]["asex_k"].append(k_a)
            eq[name]["sex_k"].append(k_s)
            print("  %s alpha=%.2f U=%.2f asex_w=%.5f sex_w=%.5f asex_k=%.4f sex_k=%.4f exp(-U)=%.5f" % (
                name, alpha, U, w_a, w_s, k_a, k_s, float(np.exp(-U))))

    print("Figure 11.6c Fisher-Muller waiting time, N=%d s=%.2f mu=%.1e reps=%d" % (
        N_FM, S_BEN, MU_BEN, N_REP_FM))
    waits = []
    for rec in R_FM:
        vals = [fisher_muller_wait(N_FM, float(rec), rng) for _ in range(N_REP_FM)]
        mean_wait = float(np.mean(vals))
        waits.append(mean_wait)
        print("  r=%.2f mean_wait=%.2f sd=%.2f" % (rec, mean_wait, float(np.std(vals))))

    print("Figure 11.6d Hill-Robertson fixation, N=%d reps=%d s_b=%.2f s_d=%.2f" % (
        N_HR, N_REP_HR, S_HR_BEN, S_HR_DEL))
    kimura = (1.0 - np.exp(-2.0 * S_HR_BEN)) / (1.0 - np.exp(-2.0 * N_HR * S_HR_BEN))
    print("  2s=%.5f Kimura_approx=%.5f" % (2.0 * S_HR_BEN, kimura))
    pfix = []
    for rec in R_HR:
        p = hill_robertson_fixation(N_HR, float(rec), rng, N_REP_HR)
        pfix.append(p)
        print("  r=%.3f P_fix=%.5f" % (rec, p))

    colours = {
        "multiplicative": bs.BLUE,
        "synergistic": bs.GREEN,
        "antagonistic": bs.ORANGE,
    }

    fig = plt.figure(figsize=(190 * bs.MM, 132 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.58, 0.37, 0.34])
    ax_b = fig.add_axes([0.59, 0.58, 0.37, 0.34])
    ax_c = fig.add_axes([0.09, 0.10, 0.37, 0.34])
    ax_d = fig.add_axes([0.59, 0.10, 0.37, 0.34])

    for name in ("multiplicative", "synergistic", "antagonistic"):
        ax_a.plot(U_GRID, eq[name]["sex_w"], color=colours[name], lw=1.3,
                  marker="o", ms=3.4, label=name + ", sexual")
        ax_a.plot(U_GRID, eq[name]["asex_w"], color=colours[name], lw=1.2,
                  ls="--", marker="s", ms=3.2, label=name + ", asexual")
    ax_a.set_xlim(0.12, 1.48)
    ax_a.set_xticks([0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4])
    ax_a.set_ylim(0.12, 1.02)
    ax_a.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
    ax_a.set_xlabel("Genomic deleterious rate U")
    ax_a.set_ylabel("Equilibrium mean fitness")
    ax_a.set_title("Mutation load and epistasis")
    ax_a.legend(frameon=False, loc="upper right", fontsize=7)

    for name in ("multiplicative", "synergistic", "antagonistic"):
        ax_b.plot(U_GRID, eq[name]["sex_k"], color=colours[name], lw=1.3,
                  marker="o", ms=3.4, label=name + ", sexual")
        ax_b.plot(U_GRID, eq[name]["asex_k"], color=colours[name], lw=1.2,
                  ls="--", marker="s", ms=3.2, label=name + ", asexual")
    ax_b.set_xlim(0.12, 1.48)
    ax_b.set_xticks([0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4])
    ax_b.set_ylim(-6.0, 175.0)
    ax_b.set_yticks([0, 20, 40, 60, 80, 100, 120, 140, 160])
    ax_b.set_xlabel("Genomic deleterious rate U")
    ax_b.set_ylabel("Equilibrium mean mutations")
    ax_b.set_title("Mutation number at equilibrium")
    ax_b.legend(frameon=False, loc="upper left", fontsize=7)

    ax_c.plot(R_FM, waits, color=bs.PURPLE, lw=1.3, marker="o", ms=4.0)
    ax_c.set_xlim(-0.03, 0.53)
    ax_c.set_xticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ymax_c = max(waits) * 1.15
    ax_c.set_ylim(-0.04 * ymax_c, ymax_c)
    ax_c.set_yticks([0, 200, 400, 600, 800, 1000])
    ax_c.set_xlabel("Recombination probability r")
    ax_c.set_ylabel("Generations to AB frequency 0.50")
    ax_c.set_title("Fisher-Muller assembly")

    ax_d.plot(R_HR, pfix, color=bs.RED, lw=1.3, marker="o", ms=4.0)
    ax_d.axhline(2.0 * S_HR_BEN, color="#1F1F1F", ls=":", lw=0.8)
    ax_d.set_xlim(-0.03, 0.53)
    ax_d.set_xticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax_d.set_ylim(-0.006, 0.10)
    ax_d.set_yticks([0.00, 0.02, 0.04, 0.06, 0.08, 0.10])
    ax_d.set_xlabel("Recombination probability r")
    ax_d.set_ylabel("Fixation probability")
    ax_d.set_title("Hill-Robertson hitchhiking")
    ax_d.text(0.22, 0.083, "2s = 0.08", fontsize=7, color="#1F1F1F")

    for ax, lab in ((ax_a, "a"), (ax_b, "b"), (ax_c, "c"), (ax_d, "d")):
        ax.text(-0.18, 1.05, lab, transform=ax.transAxes, fontsize=10,
                fontweight="bold", va="bottom")

    path = os.path.join(out, "fig11_6_epistasis_fisher_muller")
    probs = bs.check(fig)
    print("pre-save check", probs)
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    svg = open(path + ".svg", encoding="utf-8").read()
    print("svg image tags", svg.count("<image"))
    print("svg dc:date", "<dc:date>" in svg)


if __name__ == "__main__":
    main()
