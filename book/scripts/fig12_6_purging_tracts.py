"""Figure 12.6: purging of introgressed ancestry and tract-length decay.

Usage: python -B fig12_6_purging_tracts.py OUTDIR
Seed 20261126.

A haploid population of N = 400 chromosomes of L = 60 loci receives a
pulse of donor ancestry at frequency 0.25. Donor chromosomes carry six
fixed deleterious alleles (s = 0.04). In the adaptive runs, one donor
allele has advantage 0.08 and is not deleterious. Recombination is
uniform, with map length R morgans. Each generation the population is
resampled with fitness weights, then recombined. Panel (a) tracks mean
donor ancestry after a deleterious pulse. Panel (b) tracks mean tract
length. Panel (c) plots retained ancestry at generation 40 against R
under deleterious load and under adaptive introgression. Panel (d) tracks
the adaptive allele and background donor ancestry at R = 0.4.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

SEED = 20261126
N = 400
L = 60
F0 = 0.25
S_DEL = 0.04
S_ADP = 0.08
N_DEL = 6
T_MAX = 40
MAPS = (0.10, 0.40, 1.00, 2.00)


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


def mean_tract_length(ancestry):
    lengths = []
    for row in ancestry:
        run = 0
        for val in row:
            if val == 1:
                run += 1
            elif run:
                lengths.append(run)
                run = 0
        if run:
            lengths.append(run)
    if not lengths:
        return 0.0
    return float(np.mean(lengths))


def simulate(map_len, adaptive, rng):
    ancestry = np.zeros((N, L), dtype=np.int8)
    n_donor = int(round(F0 * N))
    ancestry[:n_donor, :] = 1
    rng.shuffle(ancestry, axis=0)

    del_sites = np.linspace(4, L - 5, N_DEL, dtype=int)
    adp_site = L // 2
    # Recipient chromosomes carry the ancestral allele 0 at selected sites.
    geno = ancestry.copy()

    # L = 60 loci leave L - 1 intervals. Dividing the map length by L - 1
    # makes the expected number of crossovers per chromosome equal to R.
    rec_prob = map_len / float(L - 1)
    anc_hist = []
    tract_hist = []
    adp_hist = []
    bg_hist = []

    for t in range(T_MAX + 1):
        donor_frac = float(ancestry.mean())
        anc_hist.append(donor_frac)
        tract_hist.append(mean_tract_length(ancestry))
        if adaptive:
            adp_hist.append(float(geno[:, adp_site].mean()))
            bg = ancestry.copy()
            # Background ancestry excludes the adaptive locus, so panel (d)
            # can separate the selected allele from the surrounding donor tract.
            bg[:, adp_site] = 0
            bg_hist.append(float(bg.mean()))
        if t == T_MAX:
            break

        n_del = geno[:, del_sites].sum(axis=1).astype(float)
        fitness = (1.0 - S_DEL) ** n_del
        if adaptive:
            fitness = fitness * np.where(geno[:, adp_site] == 1, 1.0 + S_ADP, 1.0)
        fitness = np.clip(fitness, 1e-12, None)
        probs = fitness / fitness.sum()
        # Selection acts on the first parent only. The mate is drawn uniformly,
        # so recombination still mixes a selected chromosome with a random one.
        parents = rng.choice(N, size=N, replace=True, p=probs)
        mates = rng.choice(N, size=N, replace=True)
        new_anc = np.empty_like(ancestry)
        new_geno = np.empty_like(geno)
        for i in range(N):
            a = ancestry[parents[i]].copy()
            g = geno[parents[i]].copy()
            b = ancestry[mates[i]]
            h = geno[mates[i]]
            switch = False
            for loc in range(L):
                if loc > 0 and rng.random() < rec_prob:
                    switch = not switch
                if switch:
                    a[loc] = b[loc]
                    g[loc] = h[loc]
            new_anc[i] = a
            new_geno[i] = g
        ancestry = new_anc
        geno = new_geno

    return {
        "ancestry": np.array(anc_hist),
        "tract": np.array(tract_hist),
        "adaptive": np.array(adp_hist) if adaptive else None,
        "background": np.array(bg_hist) if adaptive else None,
    }


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.fonttype"] = "none"
    mpl.rcParams["svg.hashsalt"] = "fig12_6_purging_tracts"
    rng = np.random.default_rng(SEED)

    colours = {0.10: bs.RED, 0.40: bs.ORANGE, 1.00: bs.BLUE, 2.00: bs.GREEN}
    markers = {0.10: "o", 0.40: "s", 1.00: "^", 2.00: "D"}
    del_runs = {}
    adp_runs = {}
    gens = np.arange(T_MAX + 1)
    for r in MAPS:
        del_runs[r] = simulate(r, adaptive=False, rng=rng)
        print(
            "deleterious R=%.2f ancestry t0=%.3f t10=%.3f t40=%.3f tract t0=%.2f t10=%.2f t40=%.2f"
            % (
                r,
                del_runs[r]["ancestry"][0],
                del_runs[r]["ancestry"][10],
                del_runs[r]["ancestry"][40],
                del_runs[r]["tract"][0],
                del_runs[r]["tract"][10],
                del_runs[r]["tract"][40],
            )
        )
    for r in MAPS:
        adp_runs[r] = simulate(r, adaptive=True, rng=rng)
        print(
            "adaptive R=%.2f ancestry t40=%.3f adaptive_allele t0=%.3f t40=%.3f background t40=%.3f"
            % (
                r,
                adp_runs[r]["ancestry"][40],
                adp_runs[r]["adaptive"][0],
                adp_runs[r]["adaptive"][40],
                adp_runs[r]["background"][40],
            )
        )

    fig = plt.figure(figsize=(180 * bs.MM, 128 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.58, 0.40, 0.36])
    ax_b = fig.add_axes([0.58, 0.58, 0.38, 0.36])
    ax_c = fig.add_axes([0.08, 0.10, 0.40, 0.36])
    ax_d = fig.add_axes([0.58, 0.10, 0.38, 0.36])

    for r in MAPS:
        ax_a.plot(gens, del_runs[r]["ancestry"], color=colours[r], lw=1.3,
                  marker=markers[r], ms=3.2, markevery=5, label="R = %.2f" % r)
        ax_b.plot(gens, del_runs[r]["tract"], color=colours[r], lw=1.3,
                  marker=markers[r], ms=3.2, markevery=5, label="R = %.2f" % r)
    ax_a.set_xlabel("Generations after admixture")
    ax_a.set_ylabel("Mean donor ancestry")
    ax_a.set_xlim(-1.2, 41.2)
    ax_a.set_xticks([0, 10, 20, 30, 40])
    ax_a.set_ylim(-0.015, 0.30)
    ax_a.set_yticks([0.00, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30])
    ax_a.legend(frameon=False, loc="upper right", fontsize=7, title="Map length")
    ax_b.set_xlabel("Generations after admixture")
    ax_b.set_ylabel("Mean donor tract length (loci)")
    ax_b.set_xlim(-1.2, 41.2)
    ax_b.set_xticks([0, 10, 20, 30, 40])
    ax_b.legend(frameon=False, loc="upper right", fontsize=7, title="Map length")

    maps = np.array(MAPS)
    del_final = np.array([del_runs[r]["ancestry"][40] for r in MAPS])
    adp_final = np.array([adp_runs[r]["ancestry"][40] for r in MAPS])
    ax_c.plot(maps, del_final, color=bs.RED, marker="o", ms=4.5, lw=1.3,
              label="Deleterious donor alleles")
    ax_c.plot(maps, adp_final, color=bs.GREEN, marker="s", ms=4.5, lw=1.3,
              label="Adaptive allele plus load")
    ax_c.set_xlabel("Map length R (morgans)")
    ax_c.set_ylabel("Donor ancestry at generation 40")
    ax_c.set_xlim(0.0, 2.15)
    ax_c.set_xticks([0.00, 0.50, 1.00, 1.50, 2.00])
    ax_c.set_ylim(-0.04, 0.28)
    ax_c.set_yticks([0.00, 0.05, 0.10, 0.15, 0.20, 0.25])
    ax_c.legend(frameon=False, loc="upper left", fontsize=7, borderaxespad=0.6)
    for r, y in zip(MAPS, del_final):
        print("panel c deleterious R=%.2f ancestry40=%.3f" % (r, y))
    for r, y in zip(MAPS, adp_final):
        print("panel c adaptive R=%.2f ancestry40=%.3f" % (r, y))

    adp = adp_runs[0.40]
    ax_d.plot(gens, adp["adaptive"], color=bs.GREEN, lw=1.4, marker="s", ms=3.2,
              markevery=5, label="Adaptive donor allele")
    ax_d.plot(gens, adp["background"], color=bs.ORANGE, lw=1.4, marker="o", ms=3.2,
              markevery=5, label="Background donor ancestry")
    ax_d.plot(gens, del_runs[0.40]["ancestry"], color=bs.RED, lw=1.2, ls="--",
              label="Donor ancestry, load only")
    ax_d.set_xlabel("Generations after admixture")
    ax_d.set_ylabel("Frequency or ancestry")
    ax_d.set_xlim(-1.2, 41.2)
    ax_d.set_xticks([0, 10, 20, 30, 40])
    ax_d.set_ylim(-0.04, 1.02)
    ax_d.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_d.legend(frameon=False, loc="upper left", fontsize=7)
    print(
        "panel d R=0.40 adaptive t0=%.3f t20=%.3f t40=%.3f background t40=%.3f load-only t40=%.3f"
        % (adp["adaptive"][0], adp["adaptive"][20], adp["adaptive"][40],
           adp["background"][40], del_runs[0.40]["ancestry"][40])
    )

    ax_a.text(-0.16, 1.05, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.16, 1.05, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_c.text(-0.16, 1.05, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_d.text(-0.16, 1.05, "d", transform=ax_d.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig12_6_purging_tracts")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    print("svg image tags", open(path + ".svg", encoding="utf-8").read().count("<image"))
    print("svg dc:date", "<dc:date>" in open(path + ".svg", encoding="utf-8").read())


if __name__ == "__main__":
    main()
