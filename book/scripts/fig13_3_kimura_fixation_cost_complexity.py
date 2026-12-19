"""Figure 13.3: Kimura fixation weighting and the cost of complexity.

Usage: python -B fig13_3_kimura_fixation_cost_complexity.py OUTDIR
Seed 20261126.

Panel (a) plots Fisher's large-n probability that a random mutation is
beneficial, P_ben(x) = 1 - Phi(x), against the scaled size
x = r * sqrt(n) / (2 d). A second curve is the Kimura fixation-weighted
contribution: each mutation is drawn in n = 20 dimensions at distance
d = 1, fitness is exp(-z^2 / 2), and a beneficial mutation with advantage
s contributes min(1, 2s). The weighted curve peaks at intermediate x.
Panel (b) plots the Monte Carlo probability of improvement against the
number of traits n for three fixed mutation sizes r/d, showing the cost
of complexity. Points use 20,000 mutations per n.
"""
import math
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

SEED = 20261126
N_KIMURA = 20
D = 1.0
N_DRAW = 20000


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


def survival_normal(x):
    return 0.5 * math.erfc(x / math.sqrt(2.0))


def random_unit(rng, n_draw, n):
    u = rng.normal(size=(n_draw, n))
    u /= np.linalg.norm(u, axis=1)[:, None]
    return u


def kimura_curves(rng, xs):
    p_ben = []
    weighted = []
    z = np.zeros(N_KIMURA)
    z[0] = D
    w0 = math.exp(-0.5 * D * D)
    for x in xs:
        r = 2.0 * x * D / math.sqrt(N_KIMURA)
        u = random_unit(rng, N_DRAW, N_KIMURA)
        newd = np.linalg.norm(z[None, :] + r * u, axis=1)
        ben = newd < D
        p_ben.append(float(np.mean(ben)))
        w1 = np.exp(-0.5 * newd * newd)
        s = w1 / w0 - 1.0
        contrib = np.where(s > 0.0, np.minimum(1.0, 2.0 * s), 0.0)
        weighted.append(float(np.mean(contrib)))
    return np.array(p_ben), np.array(weighted)


def cost_curves(rng, ns, ratios):
    out = {rd: [] for rd in ratios}
    for n in ns:
        z = np.zeros(n)
        z[0] = D
        for rd in ratios:
            r = rd * D
            u = random_unit(rng, N_DRAW, n)
            newd = np.linalg.norm(z[None, :] + r * u, axis=1)
            out[rd].append(float(np.mean(newd < D)))
    return {rd: np.array(v) for rd, v in out.items()}


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig13_3_kimura_fixation_cost_complexity"
    rng = np.random.default_rng(SEED)

    xs = np.linspace(0.05, 2.20, 18)
    p_sim, weighted = kimura_curves(rng, xs)
    xx = np.linspace(0.0, 2.30, 240)
    theory = np.array([survival_normal(v) for v in xx])
    peak_i = int(np.argmax(weighted))

    print("Figure 13.3a Kimura weighting, n=%d, d=%.1f, draws=%d" % (N_KIMURA, D, N_DRAW))
    for x, p, w in zip(xs, p_sim, weighted):
        print("  x=%.3f  P_ben=%.4f  E[min(1,2s)]=%.5f  Fisher=%.4f" % (
            x, p, w, survival_normal(x)))
    print("  weighted peak at x=%.3f  E[min(1,2s)]=%.5f  P_ben=%.4f" % (
        xs[peak_i], weighted[peak_i], p_sim[peak_i]))
    print("  Fisher P_ben at x=0.05: %.4f; at x=1.00: %.4f; at x=2.00: %.4f" % (
        survival_normal(0.05), survival_normal(1.00), survival_normal(2.00)))

    ns = np.array([2, 4, 6, 8, 10, 15, 20, 30, 40, 50])
    ratios = (0.20, 0.40, 0.80)
    cost = cost_curves(rng, ns, ratios)
    print("Figure 13.3b cost of complexity, d=1, draws=%d" % N_DRAW)
    for rd in ratios:
        for n, p in zip(ns, cost[rd]):
            x = rd * math.sqrt(n) / (2.0 * D)
            print("  r/d=%.2f  n=%d  x=%.3f  P_MC=%.4f  Fisher=%.4f" % (
                rd, n, x, p, survival_normal(x)))

    fig = plt.figure(figsize=(186 * bs.MM, 86 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.16, 0.35, 0.70])
    ax_b = fig.add_axes([0.63, 0.16, 0.33, 0.70])

    ax_a.plot(xx, theory, color="#000000", lw=1.2, label="Fisher: 1 - Φ(x)")
    ax_a.plot(xs, p_sim, ls="none", marker="o", ms=3.4, color=bs.BLUE,
              label="simulated P, n = 20")
    ax_a.set_xlim(0.0, 2.30)
    ax_a.set_ylim(0.0, 0.78)
    ax_a.set_xlabel("Scaled mutation size x = r√n / (2d)")
    ax_a.set_ylabel("Probability the mutation is beneficial")
    ax_r = ax_a.twinx()
    ax_r.plot(xs, weighted, color=bs.ORANGE, lw=1.3, marker="s", ms=3.2,
              label="Kimura weight E[min(1, 2s)]")
    ax_r.set_ylim(0.0, 0.046)
    ax_r.set_ylabel("Expected fixation contribution", color=bs.ORANGE_TXT)
    ax_r.tick_params(axis="y", colors=bs.ORANGE_TXT)
    ax_r.spines["right"].set_color(bs.ORANGE_TXT)
    h1, l1 = ax_a.get_legend_handles_labels()
    h2, l2 = ax_r.get_legend_handles_labels()
    ax_a.legend(h1 + h2, l1 + l2, frameon=False, loc="upper right", fontsize=6.2)
    ax_a.axvline(xs[peak_i], color=bs.ORANGE, lw=0.6, ls=":")

    colours = {0.20: bs.GREEN, 0.40: bs.BLUE, 0.80: bs.RED}
    markers = {0.20: "o", 0.40: "s", 0.80: "^"}
    for rd in ratios:
        ax_b.plot(ns, cost[rd], color=colours[rd], lw=1.2, marker=markers[rd],
                  ms=3.6, label="r/d = %.2f" % rd)
    ax_b.set_xlim(0, 54)
    ax_b.set_ylim(0.0, 0.56)
    ax_b.set_yticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax_b.set_xlabel("Number of traits n")
    ax_b.set_ylabel("Probability the mutation is beneficial")
    ax_b.legend(frameon=False, loc="upper right", fontsize=6.5)
    ax_b.set_xticks([2, 10, 20, 30, 40, 50])

    ax_a.text(-0.18, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.20, 1.04, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig13_3_kimura_fixation_cost_complexity")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    print("svg image tags", open(path + ".svg", encoding="utf-8").read().count("<image"))
    print("svg dc:date", "<dc:date>" in open(path + ".svg", encoding="utf-8").read())


if __name__ == "__main__":
    main()
