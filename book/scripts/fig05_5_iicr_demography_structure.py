"""Figure 5.5: pairwise IICR under size change and under constant structure.

Usage: python -B fig05_5_iicr_demography_structure.py OUTDIR
No random numbers.

Time t runs into the past in units of 2 N_0 generations.
Panel (a) shows three relative-size histories:
  constant: N(t)/N_0 = 1
  bottleneck: N(t)/N_0 = 0.2 for 0.5 <= t < 1.0, and 1 otherwise
  growth: N(t)/N_0 = exp(-t), so the population was smaller in the past
For a panmictic population the pairwise inverse instantaneous coalescence
rate equals that relative size.

Panel (b) shows those three panmictic IICR curves and the pairwise IICR
of a two-deme island model of constant size. Each deme has the same size,
the scaled migration rate is M = 4 N m = 1, and the two sampled lineages
start in the same deme. In coalescent time a lineage migrates at rate M/2.
The IICR is 1 / P(both lineages in the same deme | not yet coalesced).
The island curve is computed here; it is not a replot of a published figure.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

T_MAX = 4.0
M_MIG = 1.0
BOTTLE_START = 0.5
BOTTLE_END = 1.0
BOTTLE_SIZE = 0.2


def relative_size(t, kind):
    t = np.asarray(t, dtype=float)
    if kind == "constant":
        return np.ones_like(t)
    if kind == "growth":
        return np.exp(-t)
    if kind == "bottleneck":
        size = np.ones_like(t)
        size[(t >= BOTTLE_START) & (t < BOTTLE_END)] = BOTTLE_SIZE
        return size
    raise ValueError(kind)


def island_iicr(times, migration=M_MIG, dt=1e-4):
    """Pairwise IICR for two lineages sampled in the same deme."""
    times = np.asarray(times, dtype=float)
    out = np.empty_like(times)
    u_s, u_d = 1.0, 0.0
    t = 0.0
    index = 0
    # Record t = 0 before stepping.
    while index < len(times) and times[index] <= 1e-12:
        out[index] = 1.0
        index += 1

    def deriv(s, d):
        return (-(1.0 + migration) * s + migration * d,
                migration * s - migration * d)

    while index < len(times):
        target = float(times[index])
        while t + 1e-15 < target:
            step = min(dt, target - t)
            k1 = deriv(u_s, u_d)
            k2 = deriv(u_s + 0.5 * step * k1[0], u_d + 0.5 * step * k1[1])
            k3 = deriv(u_s + 0.5 * step * k2[0], u_d + 0.5 * step * k2[1])
            k4 = deriv(u_s + step * k3[0], u_d + step * k3[1])
            u_s += step * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6.0
            u_d += step * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6.0
            t += step
        surv = u_s + u_d
        out[index] = surv / u_s
        index += 1
    return out


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig05_5_iicr_demography_structure"

    t = np.linspace(0.0, T_MAX, 401)
    # Step plots need the bottleneck edges exactly.
    t_step = np.unique(np.concatenate([
        t, [BOTTLE_START, BOTTLE_END, np.nextafter(BOTTLE_END, 0.0)]
    ]))
    t_step = t_step[(t_step >= 0.0) & (t_step <= T_MAX)]

    iicr_island = island_iicr(t)
    print("Figure 5.5 pairwise IICR")
    print("  bottleneck size %.2f from t=%.2f to t=%.2f" % (
        BOTTLE_SIZE, BOTTLE_START, BOTTLE_END))
    print("  growth N(t)/N0 = exp(-t)")
    print("  island M = %.2f, same-deme sample" % M_MIG)
    for tv in (0.0, 0.25, 0.5, 1.0, 2.0, 4.0):
        val = float(island_iicr(np.array([tv]))[0])
        print("  island IICR at t=%.2f: %.6f" % (tv, val))
    print("  growth size at t=1: %.6f" % float(np.exp(-1.0)))
    print("  growth size at t=2: %.6f" % float(np.exp(-2.0)))

    fig = plt.figure(figsize=(180 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.18, 0.40, 0.70])
    ax_b = fig.add_axes([0.58, 0.18, 0.38, 0.70])

    ax_a.plot(t_step, relative_size(t_step, "bottleneck"), color=bs.ORANGE, lw=1.4,
              label="bottleneck", zorder=3)
    ax_a.plot(t, relative_size(t, "constant"), color="#333333", lw=1.1, ls="--",
              label="constant", zorder=4)
    ax_a.plot(t, relative_size(t, "growth"), color=bs.BLUE, lw=1.4,
              label="growth, exp(-t)", zorder=3)
    ax_a.set_xlim(0, T_MAX)
    ax_a.set_ylim(0, 1.35)
    ax_a.set_xticks([0, 1, 2, 3, 4])
    ax_a.set_yticks([0, 0.2, 0.5, 1.0])
    ax_a.set_xlabel("Time before present (2 N_0 generations)")
    ax_a.set_ylabel("Relative population size, N(t) / N_0")
    ax_a.legend(frameon=False, loc="upper right", fontsize=7,
                handlelength=1.6, borderaxespad=0.2)

    ax_b.plot(t_step, relative_size(t_step, "bottleneck"), color=bs.ORANGE, lw=1.4,
              label="panmixia, bottleneck", zorder=3)
    ax_b.plot(t, relative_size(t, "constant"), color="#333333", lw=1.1, ls="--",
              label="panmixia, constant", zorder=4)
    ax_b.plot(t, relative_size(t, "growth"), color=bs.BLUE, lw=1.4,
              label="panmixia, growth", zorder=3)
    ax_b.plot(t, iicr_island, color=bs.GREEN, lw=1.5,
              label="two demes, constant size", zorder=4)
    ax_b.set_xlim(0, T_MAX)
    # Headroom keeps the four-line legend above the green plateau near 2.62.
    ax_b.set_ylim(0, 4.55)
    ax_b.set_xticks([0, 1, 2, 3, 4])
    ax_b.set_yticks([0, 1, 2, 3, 4])
    ax_b.set_xlabel("Time before present (2 N_0 generations)")
    ax_b.set_ylabel("Pairwise IICR")
    ax_b.legend(frameon=False, loc="upper left", fontsize=7,
                handlelength=1.6, borderaxespad=0.25)

    ax_a.text(-0.16, 1.04, "a", transform=ax_a.transAxes, fontsize=10,
              fontweight="bold", va="bottom")
    ax_b.text(-0.16, 1.04, "b", transform=ax_b.transAxes, fontsize=10,
              fontweight="bold", va="bottom")

    path = os.path.join(out, "fig05_5_iicr_demography_structure")
    probs = bs.check(fig)
    if probs:
        raise SystemExit("figure check failed for %s:\n  %s" % (path, "\n  ".join(probs)))
    fig.savefig(path + ".png", dpi=300)
    fig.savefig(path + ".svg", metadata={"Date": None})
    print("saved", path)


if __name__ == "__main__":
    main()
