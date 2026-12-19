"""Figure 11.5: Haigh's least-loaded class, click-rate transition, and weak recombination.

Usage: python -B fig11_5_haigh_recombination_transition.py OUTDIR
Seed 20261126.

Panel (a) plots Haigh's n0 = N exp(-U/s) against scaled load U/s for four
population sizes, with n0 = 1 and n0 = 100 marked.
Panel (b) plots mean Wright-Fisher click rates against U/s at the same N, with
s = 0.02, showing the transition from a slow to a fast ratchet.
Panel (c) plots irreversible ratchet advance against the probability of free
recombination in a population near that transition.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

SEED = 20261126
S_SEL = 0.02
N_CLICK = (200, 800, 2500, 8000)
US_GRID = np.array([2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0])
GEN_CLICK = 1800
BURN = 200
N_REP = 6
N_REC = 1200
U_REC = 0.12
S_REC = 0.02
GEN_REC = 1800
R_GRID = np.array([0.0, 0.002, 0.005, 0.01, 0.02, 0.05, 0.10, 0.20])
N_REP_REC = 8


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


def simulate(N, U, s, generations, rng, rec=0.0):
    k = rng.poisson(U / s, N).astype(np.int32)
    clicks = 0
    irreversible = 0
    last_min = int(k.min())
    peak_min = last_min
    fitness_end = None
    for g in range(generations):
        w = (1.0 - s) ** (k - k.min())
        p = w / w.sum()
        if rec <= 0.0:
            parents = rng.choice(N, size=N, p=p)
            k = k[parents]
        else:
            sexual = rng.random(N) < rec
            p1 = rng.choice(N, size=N, p=p)
            p2 = rng.choice(N, size=N, p=p)
            inherited = k[p1].copy()
            if np.any(sexual):
                k1 = k[p1[sexual]]
                k2 = k[p2[sexual]]
                inherited[sexual] = rng.binomial(k1, 0.5) + rng.binomial(k2, 0.5)
            k = inherited
        k = k + rng.poisson(U, N).astype(np.int32)
        current = int(k.min())
        if g >= BURN:
            if current > last_min:
                clicks += current - last_min
            if current > peak_min:
                irreversible += current - peak_min
                peak_min = current
        last_min = current
        if current > peak_min:
            peak_min = current
        fitness_end = float(((1.0 - s) ** k).mean())
    scored = generations - BURN
    return {
        "clicks": clicks,
        "irreversible": irreversible,
        "rate": 1000.0 * clicks / scored,
        "irr_rate": 1000.0 * irreversible / scored,
        "fitness": fitness_end,
        "min_k": int(k.min()),
    }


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
    mpl.rcParams["svg.hashsalt"] = "fig11_5_haigh_recombination_transition"
    rng = np.random.default_rng(SEED)

    colours = {200: bs.RED, 800: bs.ORANGE, 2500: bs.GREEN, 8000: bs.BLUE}
    markers = {200: "o", 800: "s", 2500: "^", 8000: "D"}

    print("Figure 11.5a Haigh n0 = N exp(-U/s), s = %.2f" % S_SEL)
    for N in N_CLICK:
        for us in US_GRID:
            print("  N=%d U/s=%.1f n0=%.4f" % (N, us, N * np.exp(-us)))

    print("Figure 11.5b mean click rates, s = %.2f, reps = %d, scored generations = %d" % (
        S_SEL, N_REP, GEN_CLICK - BURN))
    rates = {N: [] for N in N_CLICK}
    for N in N_CLICK:
        for us in US_GRID:
            U = us * S_SEL
            vals = [simulate(N, U, S_SEL, GEN_CLICK, rng, rec=0.0)["rate"] for _ in range(N_REP)]
            mean_rate = float(np.mean(vals))
            rates[N].append(mean_rate)
            print("  N=%d U/s=%.1f U=%.3f n0=%.3f mean_rate_per_1000=%.3f sd=%.3f" % (
                N, us, U, N * np.exp(-us), mean_rate, float(np.std(vals))))

    print("Figure 11.5c recombination, N=%d U=%.2f s=%.2f n0=%.3f reps=%d" % (
        N_REC, U_REC, S_REC, N_REC * np.exp(-U_REC / S_REC), N_REP_REC))
    rec_irr = []
    rec_fit = []
    for rec in R_GRID:
        irr_vals = []
        fit_vals = []
        for _ in range(N_REP_REC):
            res = simulate(N_REC, U_REC, S_REC, GEN_REC, rng, rec=float(rec))
            irr_vals.append(res["irr_rate"])
            fit_vals.append(res["fitness"])
        rec_irr.append(float(np.mean(irr_vals)))
        rec_fit.append(float(np.mean(fit_vals)))
        print("  r=%.3f irr_rate_per_1000=%.3f mean_fitness=%.5f" % (
            rec, rec_irr[-1], rec_fit[-1]))

    fig = plt.figure(figsize=(190 * bs.MM, 80 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.24, 0.70])
    ax_b = fig.add_axes([0.41, 0.16, 0.24, 0.70])
    ax_c = fig.add_axes([0.74, 0.16, 0.23, 0.70])

    us_fine = np.linspace(2.0, 10.0, 200)
    for N in N_CLICK:
        ax_a.plot(us_fine, N * np.exp(-us_fine), color=colours[N], lw=1.3,
                  label="N = %d" % N)
    ax_a.axhline(1.0, color="#1F1F1F", ls=":", lw=0.8)
    ax_a.axhline(100.0, color="#1F1F1F", ls="--", lw=0.8)
    ax_a.set_yscale("log")
    ax_a.set_xlim(2.0, 10.0)
    ax_a.set_ylim(0.08, 2.0e4)
    ax_a.set_xlabel("Scaled load U/s")
    ax_a.set_ylabel("Least-loaded class n0")
    ax_a.set_title("Haigh n0 = N exp(-U/s)")
    ax_a.legend(frameon=False, loc="upper right")
    # Place contour labels in blank regions; short leaders point at the reference lines.
    ax_a.annotate(
        "n0 = 100",
        xy=(5.70, 100.0),
        xytext=(7.35, 380.0),
        fontsize=7,
        color="#1F1F1F",
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="-", color="#1F1F1F", lw=0.6),
        zorder=5,
    )
    ax_a.annotate(
        "n0 = 1",
        xy=(4.55, 1.0),
        xytext=(3.15, 0.42),
        fontsize=7,
        color="#1F1F1F",
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="-", color="#1F1F1F", lw=0.6),
        zorder=5,
    )

    for N in N_CLICK:
        ax_b.plot(US_GRID, rates[N], color=colours[N], lw=1.2,
                  marker=markers[N], ms=3.6, label="N = %d" % N)
    ax_b.set_xlim(1.7, 10.3)
    ymax_b = max(max(v) for v in rates.values()) * 1.18
    ax_b.set_ylim(-0.05 * ymax_b, ymax_b)
    ax_b.set_yticks([t for t in (0, 10, 20, 30, 40, 50, 60, 70, 80, 90) if t <= ymax_b])
    ax_b.set_xlabel("Scaled load U/s")
    ax_b.set_ylabel("Clicks per 1,000 generations")
    ax_b.set_title("Asexual click rate, s = 0.02")
    ax_b.legend(frameon=False, loc="upper left")

    ax_c.plot(R_GRID, rec_irr, color=bs.BLUE, lw=1.3, marker="o", ms=4.0)
    ax_c.set_xlim(-0.015, 0.220)
    ax_c.set_xticks([0.00, 0.05, 0.10, 0.15, 0.20])
    ymax_c = max(rec_irr) * 1.22 if max(rec_irr) > 0 else 1.0
    ax_c.set_ylim(-0.05 * ymax_c, ymax_c)
    ax_c.set_yticks([0.0, 2.5, 5.0, 7.5, 10.0, 12.5, 15.0, 17.5, 20.0])
    ax_c.set_xlabel("Recombination probability r")
    ax_c.set_ylabel("Irreversible clicks / 1,000 gen.")
    ax_c.set_title("Weak recombination, N = 1,200")
    ax_c.text(
        0.05, 0.93,
        "U = 0.12, s = 0.02\nn0 = %.2f" % (N_REC * np.exp(-U_REC / S_REC)),
        transform=ax_c.transAxes, fontsize=7, va="top", ha="left", color="#1F1F1F",
    )

    ax_a.text(-0.24, 1.05, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.24, 1.05, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_c.text(-0.26, 1.05, "c", transform=ax_c.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig11_5_haigh_recombination_transition")
    probs = bs.check(fig)
    print("pre-save check", probs)
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    svg = open(path + ".svg", encoding="utf-8").read()
    print("svg image tags", svg.count("<image"))
    print("svg dc:date", "<dc:date>" in svg)


if __name__ == "__main__":
    main()
