"""Chapter 32 figures: allele surfing and expansion load, metapopulation patch occupancy, and core-to-margin signatures.

Usage: python -B ch32_colonisation_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig32_1 (allele surfing and expansion load),
fig32_2 (patch-occupancy dynamics), fig32_3 (core-to-margin signatures and Baker's law).
Seed 20261126 throughout.
Figure 32.1 is an individual-based simulation drawn for this book. Panel a: a one-dimensional chain of 60 demes,
each holding 50 haploid individuals. The range starts with the first 5 demes occupied; every 20 generations the
next deme is colonised by 5 founders drawn from the deme behind it, and the simulation continues for 300
generations after the last deme is colonised. Every generation, each individual in an occupied deme is replaced
by an individual from a neighbouring occupied deme with probability 0.05. New mutations are recorded and labelled
by where they arose: in the deme at the advancing front, or behind the front. Half of them are neutral and half
are mildly deleterious (relative fitness 1 - 0.03 per copy, applied during reproduction). Each point is one
mutation that is still present at the end; the y axis is its frequency among all individuals at the end of the
simulation. The random seed of panel a is 5. Panel b: mean number of deleterious alleles per individual in the
core (first third of the range), the middle and the margin (last third), for the expanding range and for a
stationary range of 60 demes after 3,000 generations, with the same mutation rate, selection and
nearest-neighbour migration. Both ranges start without deleterious alleles. Not data.
Figure 32.2 shows the Levins metapopulation model. Panel a: equilibrium occupied fraction p* = 1 - e/c against
the extinction-to-colonisation ratio e/c; the metapopulation persists only for e/c < 1. Panel b: a schematic
patch network with patches of different area; filled patches are occupied, open patches are empty but suitable,
a cross marks a local extinction, and arrows show recolonisation routes from nearby occupied patches. Not data.
Figure 32.3 is a schematic with illustrative values. Panel a: nucleotide diversity and the ratio of deleterious
to synonymous derived alleles from the core to the margin of a range. Panel b: proportions of self-compatible
and self-incompatible lineages among long-distance colonisers and in source regions. Not an empirical dataset.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle
from matplotlib.lines import Line2D
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()

SEED = 20261126
S_DEL, MU_DEL = 0.03, 0.05


def expanding(n_demes=60, K=50, founders=5, step=20, u_track=0.25, tail=300, seed=SEED, mig=0.05):
    rng = np.random.default_rng(seed)
    demes = [[([], 0) for _ in range(K)] for _ in range(n_demes)]
    muts = []
    occupied = 5
    total = (n_demes - 5) * step + tail
    for g in range(total):
        for d in range(occupied):
            inds = demes[d]
            if rng.random() < u_track:
                i = int(rng.integers(K))
                front = d >= occupied - 1 and occupied < n_demes
                dele = rng.random() < 0.5
                muts.append({"g": g, "front": front, "del": dele})
                tr, dl = inds[i]
                # a mildly deleterious tracked mutation adds one deleterious allele to its carrier
                inds[i] = (tr + [len(muts) - 1], dl + (1 if dele else 0))
            new = [(tr, dl + rng.poisson(MU_DEL)) for tr, dl in inds]
            w = np.array([(1 - S_DEL) ** dl for _, dl in new])
            w = w / w.sum()
            par = rng.choice(K, size=K, p=w)
            demes[d] = [new[p] for p in par]
        # nearest-neighbour migration among occupied demes, as in stationary()
        snap = [list(demes[d]) for d in range(occupied)]
        for d in range(occupied):
            for i in range(K):
                if rng.random() < mig:
                    nb = d + rng.choice([-1, 1])
                    if 0 <= nb < occupied:
                        demes[d][i] = snap[nb][rng.integers(K)]
        if occupied < n_demes and g > 0 and g % step == 0:
            src = demes[occupied - 1]
            pick = rng.choice(K, size=founders, replace=False)
            f = [src[p] for p in pick]
            demes[occupied] = [f[i] for i in rng.integers(founders, size=K)]
            occupied += 1
    cnt = np.zeros(len(muts))
    where = [[] for _ in muts]
    for d in range(occupied):
        for tr, dl in demes[d]:
            for m in tr:
                cnt[m] += 1
                where[m].append(d)
    freq = cnt / (occupied * K)
    load = np.array([np.mean([dl for _, dl in demes[d]]) for d in range(occupied)])
    return muts, freq, load


def stationary(n_demes=60, K=50, gens=3000, mig=0.05, seed=SEED + 1):
    rng = np.random.default_rng(seed)
    dl = [rng.poisson(MU_DEL / S_DEL, size=K) for _ in range(n_demes)]
    for g in range(gens):
        new = []
        for d in range(n_demes):
            x = dl[d] + rng.poisson(MU_DEL, size=K)
            w = (1 - S_DEL) ** x
            w = w / w.sum()
            new.append(x[rng.choice(K, size=K, p=w)])
        for d in range(n_demes):
            for i in range(K):
                if rng.random() < mig:
                    nb = d + rng.choice([-1, 1])
                    if 0 <= nb < n_demes:
                        new[d][i] = new[nb][rng.integers(K)]
        dl = new
    return np.array([x.mean() for x in dl])


# ---------------------------------------------------------------- Figure 32.1
muts, freq, load_exp = expanding(seed=5)
load_stat = stationary()

fig, (a1, a2) = plt.subplots(1, 2, figsize=(160 * bs.MM, 74 * bs.MM))
fig.subplots_adjust(left=0.075, right=0.985, bottom=0.17, top=0.86, wspace=0.34)

order = [("behind", False), ("front", True)]
for i, m in enumerate(muts):
    f = freq[i]
    if f <= 0:
        continue
    if not m["front"]:
        if f > 0:
            a1.plot(m["g"], f, ".", ms=2.4, color="#8A8A8A", zorder=2)
    elif m["del"]:
        a1.plot(m["g"], f, "s", ms=3.2, color=bs.ORANGE, mec="none", alpha=0.9, zorder=3)
    else:
        a1.plot(m["g"], f, "o", ms=3.4, color=bs.BLUE, mec="none", alpha=0.9, zorder=4)
a1.set_xlabel("Generation in which the mutation arose")
a1.set_ylabel("Final frequency in the whole range")
a1.set_ylim(-0.02, 1.02)
a1.set_xlim(left=-20)
a1.set_title("Mutations arising during expansion", fontsize=8)
h = [Line2D([], [], marker="o", ls="", color=bs.BLUE, ms=4),
     Line2D([], [], marker="s", ls="", color=bs.ORANGE, ms=4),
     Line2D([], [], marker=".", ls="", color="#8A8A8A", ms=5)]
a1.legend(h, ["neutral, at the front", "mildly deleterious, at the front", "behind the front"],
          loc="upper right", frameon=False, fontsize=6.5, handletextpad=0.3)

n = len(load_exp)
def thirds(v):
    n = len(v)
    return [v[: n // 3].mean(), v[n // 3: 2 * n // 3].mean(), v[2 * n // 3:].mean()]
le, ls_ = thirds(load_exp), thirds(load_stat)
x = np.arange(3)
w = 0.36
a2.bar(x - w / 2, le, width=w, color=bs.ORANGE, label="expanding range")
a2.bar(x + w / 2, ls_, width=w, color="#BDBDBD", label="stationary range")
a2.set_xticks(x)
a2.set_xticklabels(["core", "middle", "margin"])
a2.set_ylabel("Deleterious alleles per individual")
a2.set_xlabel("Position along the range")
a2.set_title("Deleterious load at the end", fontsize=8)
a2.legend(frameon=False, fontsize=6.5, loc="upper left")
a2.set_ylim(0, max(le + ls_) * 1.3)
for a, l in ((a1, "a"), (a2, "b")):
    a.text(-0.13, 1.04, l, transform=a.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig32_1_allele_surfing_expansion_load"))
print("fig32_1 load expanding", np.round(le, 2), "stationary", np.round(ls_, 2))
front_neu = [freq[i] for i, m in enumerate(muts) if m["front"] and not m["del"]]
print("front neutral: n", len(front_neu), "surviving", int(np.sum(np.array(front_neu) > 0)), "max", round(float(np.max(front_neu)), 3))


# ---------------------------------------------------------------- Figure 32.2
fig = plt.figure(figsize=(160 * bs.MM, 74 * bs.MM))
a1 = fig.add_axes([0.085, 0.17, 0.37, 0.68])
a2 = fig.add_axes([0.52, 0.06, 0.47, 0.86])
ratio = np.linspace(0, 1.5, 301)
pstar = np.where(ratio < 1, 1 - ratio, 0.0)
a1.plot(ratio, pstar, color=bs.BLUE, lw=1.6)
a1.axvline(1.0, color=bs.GREY_TXT, lw=0.7, ls="--")
a1.set_xlim(0, 1.5)
a1.set_ylim(0, 1.05)
a1.set_xticks([0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5])
a1.set_xlabel("Extinction-to-colonisation ratio e/c")
a1.set_ylabel("Occupied fraction p* = 1 − e/c")
a1.set_title("Levins equilibrium", fontsize=8)
a1.text(0.06, 0.12, "persists", fontsize=7, color=bs.BLUE)
a1.text(1.05, 0.12, "collapses", fontsize=7, color=bs.GREY_TXT)
a1.text(0.97, 1.0, "e/c = 1", fontsize=6.5, color=bs.GREY_TXT, ha="right", va="top")

a2.set_xlim(0, 10)
a2.set_ylim(0, 8)
a2.set_aspect("equal")
a2.set_xticks([])
a2.set_yticks([])
a2.axis("off")
a2.set_title("Patch network (schematic)", fontsize=8, pad=2)
patches = [  # x, y, radius, occupied
    (1.6, 6.2, 0.75, True), (4.2, 6.8, 0.5, False), (6.6, 6.3, 0.9, True),
    (8.8, 5.2, 0.45, False), (2.6, 3.8, 0.55, False), (5.0, 4.4, 0.7, True),
    (7.6, 3.2, 0.6, True), (1.4, 1.5, 0.5, True), (4.4, 1.6, 0.85, False),
    (8.6, 1.2, 0.55, False),
]
circles = []
for x0, y0, r0, occ in patches:
    c = Circle((x0, y0), r0, fc=bs.GREEN if occ else "#FFFFFF",
               ec=bs.GREEN_TXT if occ else "#555555", lw=0.8, zorder=3)
    a2.add_patch(c)
    circles.append(c)
# local extinction at patch index 4 (2.6, 3.8): mark with a cross
a2.plot([2.6 - 0.28, 2.6 + 0.28], [3.8 - 0.28, 3.8 + 0.28], color=bs.RED, lw=1.2, zorder=4)
a2.plot([2.6 - 0.28, 2.6 + 0.28], [3.8 + 0.28, 3.8 - 0.28], color=bs.RED, lw=1.2, zorder=4)

def route(i, j, rad=0.2):
    # clip each route at the outer edge of its source and target patch circles,
    # and draw it above the circles so that every arrowhead is visible
    p = patches[i][:2]
    q = patches[j][:2]
    a2.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=9, color=bs.BLUE,
                                 lw=0.9, connectionstyle="arc3,rad=%s" % rad,
                                 patchA=circles[i], patchB=circles[j],
                                 shrinkA=1, shrinkB=1, zorder=5))

# recolonisation routes into empty patches from nearby occupied patches (patch indices)
route(0, 1, 0.15)
route(2, 1, 0.15)
route(2, 3, -0.15)
route(5, 4, -0.15)
route(7, 8, 0.15)
route(6, 9, 0.15)
route(6, 8, 0.12)

handles = [
    Line2D([], [], marker="o", ls="", mfc=bs.GREEN, mec=bs.GREEN_TXT, ms=7),
    Line2D([], [], marker="o", ls="", mfc="#FFFFFF", mec="#555555", ms=7),
    Line2D([], [], marker="x", ls="", color=bs.RED, ms=6, mew=1.2),
    Line2D([], [], color=bs.BLUE, lw=0.9, marker=">", ms=4),
]
a2.legend(handles, ["occupied patch", "empty suitable patch", "local extinction", "recolonisation route"],
          loc="lower center", bbox_to_anchor=(0.5, -0.08), ncol=2, frameon=False, fontsize=6.5,
          handletextpad=0.4, columnspacing=1.0)
a1.text(-0.16, 1.04, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")
a2.text(-0.02, 1.0, "b", transform=a2.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig32_2_patch_occupancy_metapopulation"))

# ---------------------------------------------------------------- Figure 32.3
fig, (b1, b2) = plt.subplots(1, 2, figsize=(160 * bs.MM, 72 * bs.MM))
fig.subplots_adjust(left=0.075, right=0.92, bottom=0.27, top=0.86, wspace=0.55)
d = np.linspace(0, 1, 60)
pi = 0.0042 - 0.0022 * d + 0.00008 * np.sin(9 * d)
ratio_ds = 0.9 + 0.7 * d + 0.03 * np.cos(7 * d)
b1.plot(d, pi * 1000, color=bs.BLUE, lw=1.6)
b1.set_xlabel("Distance from core to margin")
b1.set_ylabel("Nucleotide diversity π (×0.001)", color=bs.BLUE)
b1.tick_params(axis="y", colors=bs.BLUE)
b1.set_xticks([0, 0.5, 1.0])
b1.set_xticklabels(["core", "", "margin"])
b1.set_ylim(1.5, 4.8)
b1r = b1.twinx()
b1r.plot(d, ratio_ds, color=bs.ORANGE_TXT, lw=1.6, ls="--")
b1r.set_ylabel("Deleterious / synonymous alleles", color=bs.ORANGE_TXT)
b1r.tick_params(axis="y", colors=bs.ORANGE_TXT)
b1r.set_ylim(0.6, 2.0)
b1r.spines["right"].set_visible(True)
b1.set_title("Core-to-margin signatures", fontsize=8)
b1.text(0.04, 4.25, "nucleotide diversity", color=bs.BLUE, fontsize=6.5, ha="left", va="center")
b1.text(0.05, 2.05, "deleterious / synonymous\n(dashed, right axis)", color=bs.ORANGE_TXT, fontsize=6.5, ha="left", va="center")

labels = ["long-distance\ncolonisers", "source\nregions"]
sc = [0.78, 0.42]
si = [0.22, 0.58]
xb = np.arange(2)
b2.bar(xb, sc, width=0.6, color=bs.GREEN, label="self-compatible")
b2.bar(xb, si, width=0.6, bottom=sc, color="#D9D9D9", label="self-incompatible", edgecolor="#777777", lw=0.5)
b2.set_xticks(xb)
b2.set_xticklabels(labels)
b2.set_ylabel("Proportion of lineages")
b2.set_ylim(0, 1.0)
b2.set_title("Baker's law", fontsize=8)
b2.legend(frameon=False, fontsize=6.5, loc="upper center", bbox_to_anchor=(0.5, -0.24), ncol=2)
for xi, (s1, s2) in enumerate(zip(sc, si)):
    b2.text(xi, s1 / 2, "%d%%" % round(s1 * 100), ha="center", va="center", fontsize=7, color="#000000")
    b2.text(xi, s1 + s2 / 2, "%d%%" % round(s2 * 100), ha="center", va="center", fontsize=7, color="#222222")
for a, l in ((b1, "a"), (b2, "b")):
    a.text(-0.16, 1.04, l, transform=a.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig32_3_core_to_margin_baker_law"))
