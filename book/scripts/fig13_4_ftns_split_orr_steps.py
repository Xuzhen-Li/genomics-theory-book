"""Figure 13.4: Price-Ewens split and Orr fixed-step sizes.

Usage: python -B fig13_4_ftns_split_orr_steps.py OUTDIR
Seed 20261126. The two-locus recursion is deterministic.

Panel (a) follows a haploid two-locus population with free recombination.
Haplotype fitnesses are AB 1.00, Ab 1.25, aB 1.25 and ab 0.85, and the
starting frequencies are 0.05, 0.45, 0.45 and 0.05. Mean fitness falls
while the additive genetic variance in fitness stays positive. The
partial change is VA / w-bar.
Panel (b) shows an adaptive walk in n = 12 dimensions. Fitness is
exp(-z^2 / 2), mutations have half-normal length with scale 0.35, and a
beneficial mutation fixes with probability min(1, 2s). Mean fixed
advantage declines across successive steps.
Panel (c) pools those fixed advantages and overlays an exponential
density with the same mean.
"""
import math
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

SEED = 20261126
# Haplotypes: AB, Ab, aB, ab
FITNESS = np.array([1.00, 1.25, 1.25, 0.85])
START = np.array([0.05, 0.45, 0.45, 0.05])
RECOMB = 0.5
GENERATIONS = 12
N_DIM = 12
N_WALK = 800
MAX_STEPS = 10
MUT_SCALE = 0.35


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


def additive_variance(freq, fitness):
    design = np.array([
        [1.0, 1.0, 1.0],
        [1.0, 1.0, 0.0],
        [1.0, 0.0, 1.0],
        [1.0, 0.0, 0.0],
    ])
    weight = np.diag(freq)
    beta = np.linalg.lstsq(design.T @ weight @ design, design.T @ weight @ fitness, rcond=None)[0]
    additive = design @ beta
    mean_fit = float(np.dot(freq, fitness))
    va = float(np.dot(freq, (additive - np.dot(freq, additive)) ** 2))
    return mean_fit, va


def two_locus_trajectory():
    freq = START / START.sum()
    rows = []
    for gen in range(GENERATIONS + 1):
        mean_fit, va = additive_variance(freq, FITNESS)
        rows.append((gen, mean_fit, va, va / mean_fit, freq.copy()))
        selected = freq * FITNESS / mean_fit
        d_sel = selected[0] * selected[3] - selected[1] * selected[2]
        nxt = selected.copy()
        nxt[0] = selected[0] - RECOMB * d_sel
        nxt[3] = selected[3] - RECOMB * d_sel
        nxt[1] = selected[1] + RECOMB * d_sel
        nxt[2] = selected[2] + RECOMB * d_sel
        freq = nxt
    return rows


def phenotype_fitness(z):
    dist = float(np.linalg.norm(z))
    return math.exp(-0.5 * dist * dist)


def adaptive_walks(rng):
    fixed_s = [[] for _ in range(MAX_STEPS)]
    for _ in range(N_WALK):
        z = np.zeros(N_DIM)
        z[0] = 1.0
        for step in range(MAX_STEPS):
            w0 = phenotype_fitness(z)
            accepted = False
            for _trial in range(8000):
                length = abs(rng.normal(0.0, MUT_SCALE))
                if length <= 0.0:
                    continue
                direction = rng.normal(size=N_DIM)
                direction /= np.linalg.norm(direction)
                z2 = z + length * direction
                s = phenotype_fitness(z2) / w0 - 1.0
                if s <= 0.0:
                    continue
                if rng.random() < min(1.0, 2.0 * s):
                    fixed_s[step].append(s)
                    z = z2
                    accepted = True
                    break
            if not accepted:
                break
    return fixed_s


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig13_4_ftns_split_orr_steps"
    rng = np.random.default_rng(SEED)

    rows = two_locus_trajectory()
    print("Figure 13.4a two-locus epistasis, r=0.5")
    print("  fitness AB Ab aB ab = 1.00 1.25 1.25 0.85")
    print("  start frequencies 0.05 0.45 0.45 0.05")
    gens = []
    means = []
    partials = []
    totals = []
    for i, (gen, mean_fit, va, partial, freq) in enumerate(rows):
        gens.append(gen)
        means.append(mean_fit)
        partials.append(partial)
        if i == 0:
            print("  g=%d  w=%.6f  VA=%.6f  VA/w=%.6f  freq=%s" % (
                gen, mean_fit, va, partial, np.array2string(freq, precision=4)))
        else:
            dw = mean_fit - rows[i - 1][1]
            totals.append(dw)
            print("  g=%d  w=%.6f  VA=%.6f  VA/w=%.6f  dw=%+.6f  remainder=%+.6f" % (
                gen, mean_fit, va, partial, dw, dw - rows[i - 1][3]))
    print("  w start %.6f  w after 1 generation %.6f  drop %.6f" % (
        rows[0][1], rows[1][1], rows[0][1] - rows[1][1]))
    print("  partial VA/w at generation 0: %.6f" % rows[0][3])
    print("  w at generation 12: %.6f" % rows[-1][1])

    fixed_s = adaptive_walks(rng)
    print("Figure 13.4b adaptive walk, n=%d, walks=%d, scale=%.2f" % (
        N_DIM, N_WALK, MUT_SCALE))
    mean_s = []
    steps = []
    for k, vals in enumerate(fixed_s):
        arr = np.array(vals)
        mean_s.append(float(arr.mean()) if len(arr) else float("nan"))
        steps.append(k + 1)
        print("  step %d  n=%d  mean s=%.5f  median s=%.5f" % (
            k + 1, len(arr), float(arr.mean()), float(np.median(arr))))
    pooled = np.array([s for row in fixed_s for s in row])
    print("  pooled n=%d  mean s=%.5f  median s=%.5f  mean/median=%.4f" % (
        len(pooled), float(pooled.mean()), float(np.median(pooled)),
        float(pooled.mean() / np.median(pooled))))

    fig = plt.figure(figsize=(204 * bs.MM, 76 * bs.MM))
    ax_a = fig.add_axes([0.07, 0.20, 0.22, 0.66])
    ax_b = fig.add_axes([0.43, 0.20, 0.20, 0.66])
    ax_c = fig.add_axes([0.75, 0.20, 0.21, 0.66])

    ax_a.plot(gens, means, color=bs.BLUE, lw=1.4, marker="o", ms=3.2,
              label="mean fitness")
    ax_a.set_xlim(-0.3, 12.3)
    ax_a.set_ylim(1.105, 1.245)
    ax_a.set_xlabel("Generation")
    ax_a.set_ylabel("Mean fitness")
    ax_r = ax_a.twinx()
    ax_r.plot(gens, partials, color=bs.ORANGE, lw=1.3, marker="s", ms=3.0,
              label="VA / mean fitness")
    ax_r.set_ylim(0.0, 0.0022)
    ax_r.set_ylabel("VA / mean fitness", color=bs.ORANGE_TXT)
    ax_r.tick_params(axis="y", colors=bs.ORANGE_TXT)
    ax_r.spines["right"].set_color(bs.ORANGE_TXT)
    h1, l1 = ax_a.get_legend_handles_labels()
    h2, l2 = ax_r.get_legend_handles_labels()
    ax_a.legend(h1 + h2, l1 + l2, frameon=False, loc="upper right", fontsize=6.2)

    ax_b.plot(steps, mean_s, color=bs.GREEN, lw=1.4, marker="o", ms=3.6)
    ax_b.set_xlim(0.6, 10.4)
    ax_b.set_ylim(0.0, 0.115)
    ax_b.set_xlabel("Adaptive step")
    ax_b.set_ylabel("Mean fixed advantage")
    ax_b.set_xticks([1, 2, 4, 6, 8, 10])

    bins = np.linspace(0.0, 0.22, 23)
    ax_c.hist(pooled, bins=bins, density=True, color=bs.BLUE_BG,
              edgecolor=bs.BLUE, linewidth=0.5)
    grid = np.linspace(0.0, 0.22, 200)
    rate = 1.0 / float(pooled.mean())
    ax_c.plot(grid, rate * np.exp(-rate * grid), color=bs.RED, lw=1.2,
              label="exponential, same mean")
    ax_c.set_xlim(0.0, 0.22)
    ax_c.set_xticks([0.00, 0.05, 0.10, 0.15, 0.20])
    ax_c.set_ylim(0.0, 36.0)
    ax_c.set_xlabel("Fixed fitness advantage")
    ax_c.set_ylabel("Density")
    ax_c.legend(frameon=False, loc="upper right", fontsize=6.2)
    print("  exponential rate 1/mean = %.4f" % rate)

    ax_a.text(-0.28, 1.05, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.28, 1.05, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_c.text(-0.28, 1.05, "c", transform=ax_c.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig13_4_ftns_split_orr_steps")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    print("svg image tags", open(path + ".svg", encoding="utf-8").read().count("<image"))
    print("svg dc:date", "<dc:date>" in open(path + ".svg", encoding="utf-8").read())


if __name__ == "__main__":
    main()
