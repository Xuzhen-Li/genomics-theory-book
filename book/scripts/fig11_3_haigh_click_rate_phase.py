"""Figure 11.3: Haigh's least-loaded class and Muller ratchet click-rate regimes.

Usage: python -B fig11_3_haigh_click_rate_phase.py OUTDIR

Panel (a) plots Haigh's deterministic size of the least-loaded class,
n0 = N exp(-U/s), across population size N and the scaled mutation load U/s.
Contour labels sit on the exact contours n0 = 1, 10 and 100.
Panel (b) reports Wright-Fisher click rates from a haploid asexual simulation
(seed 20261126) at fixed U = 0.1 and s = 0.02, so n0 scales with N.
A click is a rise in the smallest number of deleterious mutations carried.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import bookstyle as bs

SEED = 20261126
U_SIM, S_SIM = 0.1, 0.02


def simulate_clicks(N, U, s, generations, rng):
    k = rng.poisson(U / s, N)
    clicks = 0
    last_min = int(k.min())
    for _ in range(generations):
        w = (1.0 - s) ** (k - k.min())
        parents = rng.choice(N, size=N, p=w / w.sum())
        k = k[parents] + rng.poisson(U, N)
        current = int(k.min())
        if current > last_min:
            clicks += current - last_min
            last_min = current
    return clicks


def contour_point(level, N):
    """Return (N, U/s) on the contour N exp(-U/s) = level."""
    return N, float(np.log(N / level))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    rng = np.random.default_rng(SEED)

    N_vals = np.logspace(2, 5, 120)
    us_vals = np.linspace(1.0, 12.0, 120)
    NN, UU = np.meshgrid(N_vals, us_vals)
    n0 = NN * np.exp(-UU)

    fig = plt.figure(figsize=(186 * bs.MM, 86 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.33, 0.70])
    ax_b = fig.add_axes([0.64, 0.16, 0.32, 0.70])

    filled = ax_a.contourf(
        N_vals, us_vals, n0,
        levels=np.logspace(-2, 5, 29),
        cmap="viridis",
        norm=LogNorm(vmin=1e-2, vmax=1e5),
        extend="both",
    )
    contours = ax_a.contour(
        N_vals, us_vals, n0, levels=[1, 10, 100],
        colors=["#FFFFFF", "#1F1F1F", "#1F1F1F"], linewidths=1.15,
    )
    ax_a.set_xscale("log")
    ax_a.set_xlim(N_vals[0], N_vals[-1])
    ax_a.set_ylim(us_vals[0], us_vals[-1])
    ax_a.set_xticks([1e2, 1e3, 1e4, 1e5])
    ax_a.set_xlabel("Population size N")
    ax_a.set_ylabel("Scaled load U/s")
    ax_a.set_title("Least-loaded class n0 = N exp(-U/s)")
    cax = fig.add_axes([0.425, 0.16, 0.014, 0.70])
    cbar = fig.colorbar(filled, cax=cax)
    cbar.set_label("n0", fontsize=7)
    cbar.ax.tick_params(labelsize=6)
    cbar.solids.set_rasterized(False)

    label_box = dict(facecolor="white", edgecolor="none", pad=0.7, alpha=0.92)
    for level, N, color in [(1, 400, "#1F1F1F"), (10, 2500, "#1F1F1F"), (100, 25000, "#1F1F1F")]:
        x, y = contour_point(level, N)
        ax_a.text(x, y, "n0 = %d" % level, color=color, fontsize=6.5,
                  ha="center", va="center", bbox=label_box, zorder=5)
        print("contour n0=%d label at N=%.0f U/s=%.3f check=%.3f" % (
            level, x, y, x * np.exp(-y)))

    Ns = [100, 300, 1000, 3000, 10000]
    generations = 2500
    n0_sim = []
    rates = []
    for N in Ns:
        clicks = simulate_clicks(N, U_SIM, S_SIM, generations, rng)
        n0_here = N * np.exp(-U_SIM / S_SIM)
        rate = 1000.0 * clicks / generations
        n0_sim.append(n0_here)
        rates.append(rate)
        print("N=%d n0=%.2f clicks=%d rate_per_1000=%.2f" % (N, n0_here, clicks, rate))

    ax_b.plot(n0_sim, rates, color=bs.BLUE, marker="o", ms=4.5, lw=1.2)
    ax_b.axvline(1.0, color=bs.RED, ls="--", lw=0.8)
    ax_b.axvline(100.0, color=bs.ORANGE, ls="--", lw=0.8)
    ymax = 55.0
    ax_b.set_ylim(0, ymax)
    ax_b.set_xlim(0.45, 120)
    ax_b.set_xscale("log")
    ax_b.set_xticks([1e0, 1e1, 1e2])
    ax_b.set_yticks([0, 10, 20, 30, 40, 50])
    ax_b.set_xlabel("Least-loaded class n0")
    ax_b.set_ylabel("Clicks per 1,000 generations")
    ax_b.set_title("Simulated click rate, U = 0.1, s = 0.02")
    ax_b.text(0.55, ymax * 0.90, "fast", color=bs.RED, fontsize=6.5, ha="left")
    ax_b.text(8.0, ymax * 0.90, "intermediate", color="#1F1F1F", fontsize=6.5, ha="left")
    ax_b.text(18.0, 20.0, "slow", color=bs.ORANGE_TXT, fontsize=6.5, ha="left")
    ax_b.text(
        0.97, 0.62,
        "N = 100, 300, 1,000,\n3,000 and 10,000",
        transform=ax_b.transAxes, fontsize=6.5, color="#1F1F1F",
        ha="right", va="center",
    )

    ax_a.text(-0.20, 1.05, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.18, 1.05, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    bs.save(fig, os.path.join(out, "fig11_3_haigh_click_rate_phase"))


if __name__ == "__main__":
    main()
