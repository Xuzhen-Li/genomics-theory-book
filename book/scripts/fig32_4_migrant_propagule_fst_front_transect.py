"""Figure 32.4: colonisation mode and FST, and a core-to-front expansion transect.

Usage: python -B fig32_4_migrant_propagule_fst_front_transect.py OUTDIR

Seed 20261126. Panel a is the closed-form island model of Wade and McCauley
(1988, Evolution 42:995-1005), not empirical data. Panel b is a small
individual-based simulation drawn for this book, not empirical data.

Panel a. Equilibrium FST versus founder number K under the migrant-pool and
propagule-pool models of Wade and McCauley (1988), Model I. Local deme size
N = 100 adults, migration rate m = 0.04 so that Nm = 4 and 2Nm = 8, and local
extinction probability e0 = 0.05 per generation. L = (1 - 1/(2N)) (1 - m)^2.
The static island value with no extinction is FST = 1 / (2N (1 - L)).
Migrant pool (their equation 6):
    FST = [1 + e0 (N/K - 1)] / {2N [1 - L (1 - e0)]}.
Propagule pool (their equation 15), with c = e0 / (2K):
    FST = [c + (1 - c)/(2N)] / [1 - L (1 - c)].
Under the migrant pool, FST falls below the static island value once K exceeds
about 2Nm. Under the propagule pool, FST stays above the static value for every
K shown. The curves are the published model, labelled as a model.

Panel b. One-dimensional range expansion of 40 demes, each holding K = 50
haploid individuals. The range starts with 6 occupied demes. Every 12
generations the next deme is founded by 4 individuals drawn from the deme
behind it, and the simulation continues for 8 generations after the last deme
is colonised. Nearest-neighbour migration occurs at rate 0.04. Neutral
diversity is tracked at 80 biallelic loci with mutation rate 0.0016 per
generation; nucleotide diversity in a deme is the mean of 2p(1-p) across those
loci. Mildly deleterious mutations arise at rate 0.035 per individual per
generation and reduce fitness by a factor 1 - 0.02 per copy. When 10 demes
are occupied, a neutral surfing allele is introduced as 12 copies in the
then-front deme. Three independent streams are spawned from SeedSequence
(20261126): demography, neutral mutation, and deleterious mutation. The
plotted transect is the state at the end of that single run.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import bookstyle as bs

SEED = 20261126

# Wade and McCauley (1988) Model I parameters for panel a.
N_DEME = 100
NM = 4.0
M_RATE = NM / N_DEME
E0 = 0.05

# Expansion-simulation parameters for panel b.
N_DEMES = 40
K_DEME = 50
FOUNDERS = 4
STEP = 12
START_OCC = 6
TAIL = 8
N_LOCI = 80
MU_NEU = 0.0016
MU_DEL = 0.035
S_DEL = 0.02
MIG = 0.04
INTRO_AT_OCC = 10
INTRO_COPIES = 12


def wade_L(n_deme, m_rate):
    return (1.0 - 1.0 / (2.0 * n_deme)) * (1.0 - m_rate) ** 2


def fst_static(n_deme, m_rate):
    L = wade_L(n_deme, m_rate)
    return 1.0 / (2.0 * n_deme * (1.0 - L))


def fst_migrant_pool(n_deme, m_rate, founders, e0):
    L = wade_L(n_deme, m_rate)
    return (1.0 + e0 * (n_deme / founders - 1.0)) / (2.0 * n_deme * (1.0 - L * (1.0 - e0)))


def fst_propagule_pool(n_deme, m_rate, founders, e0):
    L = wade_L(n_deme, m_rate)
    c = e0 / (2.0 * founders)
    return (c + (1.0 - c) / (2.0 * n_deme)) / (1.0 - L * (1.0 - c))


def simulate_expansion(seed=SEED):
    ss = np.random.SeedSequence(seed)
    rng_demo, rng_neu, rng_del = [np.random.default_rng(s) for s in ss.spawn(3)]
    occupied = START_OCC
    geno = rng_neu.integers(0, 2, size=(N_DEMES, K_DEME, N_LOCI), dtype=np.int8)
    load = np.zeros((N_DEMES, K_DEME), dtype=np.int16)
    load[:START_OCC] = rng_del.poisson(MU_DEL / S_DEL, size=(START_OCC, K_DEME)).astype(np.int16)
    surf = np.zeros((N_DEMES, K_DEME), dtype=np.int8)
    introduced = False
    intro_deme = None
    total = (N_DEMES - START_OCC) * STEP + TAIL
    for g in range(total):
        mut = rng_neu.random((occupied, K_DEME, N_LOCI)) < MU_NEU
        geno[:occupied] = np.where(mut, 1 - geno[:occupied], geno[:occupied])
        for d in range(occupied):
            load[d] = load[d] + rng_del.poisson(MU_DEL, size=K_DEME)
            w = (1.0 - S_DEL) ** load[d].astype(float)
            w = w / w.sum()
            par = rng_demo.choice(K_DEME, size=K_DEME, p=w)
            geno[d] = geno[d, par]
            load[d] = load[d, par]
            surf[d] = surf[d, par]
        snap_g = geno[:occupied].copy()
        snap_l = load[:occupied].copy()
        snap_s = surf[:occupied].copy()
        for d in range(occupied):
            movers = rng_demo.random(K_DEME) < MIG
            for i in np.where(movers)[0]:
                nb = d + int(rng_demo.choice([-1, 1]))
                if 0 <= nb < occupied:
                    j = int(rng_demo.integers(K_DEME))
                    geno[d, i] = snap_g[nb, j]
                    load[d, i] = snap_l[nb, j]
                    surf[d, i] = snap_s[nb, j]
        if occupied < N_DEMES and g > 0 and g % STEP == 0:
            src = occupied - 1
            pick = rng_demo.choice(K_DEME, size=FOUNDERS, replace=False)
            idx = rng_demo.integers(FOUNDERS, size=K_DEME)
            geno[occupied] = geno[src, pick][idx]
            load[occupied] = load[src, pick][idx]
            surf[occupied] = surf[src, pick][idx]
            occupied += 1
            if (not introduced) and occupied >= INTRO_AT_OCC:
                surf[occupied - 1, :INTRO_COPIES] = 1
                introduced = True
                intro_deme = occupied - 1
    pi = np.array([
        float(np.mean(2.0 * geno[d].mean(0) * (1.0 - geno[d].mean(0))))
        for d in range(occupied)
    ])
    sf = np.array([float(surf[d].mean()) for d in range(occupied)])
    ld = np.array([float(load[d].mean()) for d in range(occupied)])
    return pi, sf, ld, intro_deme


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python -B fig32_4_migrant_propagule_fst_front_transect.py OUTDIR")
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()

    k_vals = np.arange(2, 33)
    fst_mp = np.array([fst_migrant_pool(N_DEME, M_RATE, k, E0) for k in k_vals])
    fst_pp = np.array([fst_propagule_pool(N_DEME, M_RATE, k, E0) for k in k_vals])
    fst_0 = fst_static(N_DEME, M_RATE)
    pi, sf, ld, intro_deme = simulate_expansion(SEED)
    deme = np.arange(len(pi))

    fig = plt.figure(figsize=(160 * bs.MM, 100 * bs.MM))
    ax_a = fig.add_axes([0.078, 0.130, 0.375, 0.745])
    ax_b1 = fig.add_axes([0.640, 0.675, 0.330, 0.200])
    ax_b2 = fig.add_axes([0.640, 0.415, 0.330, 0.200])
    ax_b3 = fig.add_axes([0.640, 0.155, 0.330, 0.200])

    ax_a.axhline(fst_0, color=bs.GREY_TXT, lw=0.9, ls="--", zorder=1)
    ax_a.axvline(2.0 * NM, color=bs.GREY_TXT, lw=0.8, ls=":", zorder=1)
    ax_a.plot(k_vals, fst_pp, color=bs.ORANGE, lw=1.6, zorder=3)
    ax_a.plot(k_vals, fst_mp, color=bs.BLUE, lw=1.6, zorder=4)
    ax_a.set_xlim(1.5, 32.5)
    ax_a.set_ylim(0.03, 0.205)
    ax_a.set_xlabel("Founder number K")
    ax_a.set_ylabel("Equilibrium FST")
    ax_a.set_title("Colonisation mode and FST", fontsize=8)
    ax_a.text(2.0 * NM + 0.45, 0.198, "K = 2Nm", fontsize=6.5, color=bs.GREY_TXT, ha="left", va="top")
    ax_a.text(21.5, fst_0 - 0.0065, "no extinction", fontsize=6.5, color=bs.GREY_TXT, ha="left", va="top")
    handles = [
        Line2D([], [], color=bs.BLUE, lw=1.6),
        Line2D([], [], color=bs.ORANGE, lw=1.6),
        Line2D([], [], color=bs.GREY_TXT, lw=0.9, ls="--"),
    ]
    ax_a.legend(handles, ["migrant pool", "propagule pool", "static island"],
                loc="upper right", frameon=False, fontsize=6.5, handlelength=1.6)

    traces = (
        (ax_b1, pi, bs.BLUE, "Nucleotide diversity π", (0.00, 0.42)),
        (ax_b2, sf, bs.GREEN, "Surfing allele frequency", (-0.06, 1.18)),
        (ax_b3, ld, bs.ORANGE, "Deleterious alleles", (0.0, 13.8)),
    )
    for ax, y, color, ylab, ylim in traces:
        ax.plot(deme, y, color=color, lw=1.4)
        ax.axvline(intro_deme, color=bs.GREY_TXT, lw=0.7, ls=":")
        ax.set_xlim(-0.6, len(pi) - 0.4)
        ax.set_ylim(*ylim)
        ax.set_ylabel(ylab, fontsize=7)
        ax.set_xticks([0, 39])
    ax_b1.set_xticklabels([])
    ax_b2.set_xticklabels([])
    ax_b3.set_xticklabels(["core", "front"])
    ax_b3.set_xlabel("Position along the expanding range")
    ax_b1.set_title("Core-to-front transect", fontsize=8)
    # Keep the note in the open band under the frequency plateau, clear of the dotted line.
    ax_b2.text(20.5, 0.28, "allele introduced\nat dotted line", fontsize=6.5,
               color=bs.GREY_TXT, ha="left", va="center", linespacing=1.15)

    ax_a.text(-0.16, 1.05, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b1.text(-0.16, 1.16, "b", transform=ax_b1.transAxes, fontsize=10, fontweight="bold", va="bottom")

    stem = os.path.join(out, "fig32_4_migrant_propagule_fst_front_transect")
    bs.save(fig, stem)
    print("panel a static FST", round(fst_0, 4),
          "migrant K=4", round(float(fst_migrant_pool(N_DEME, M_RATE, 4, E0)), 4),
          "migrant K=16", round(float(fst_migrant_pool(N_DEME, M_RATE, 16, E0)), 4),
          "propagule K=4", round(float(fst_propagule_pool(N_DEME, M_RATE, 4, E0)), 4))
    print("panel b intro deme", intro_deme,
          "pi core/front", round(float(pi[:6].mean()), 3), round(float(pi[-6:].mean()), 3),
          "surf core/front", round(float(sf[:8].mean()), 3), round(float(sf[-6:].mean()), 3),
          "load core/front", round(float(ld[:6].mean()), 2), round(float(ld[-6:].mean()), 2))


if __name__ == "__main__":
    main()
