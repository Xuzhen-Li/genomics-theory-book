"""Chapter 12b figures: clines, cline width and a tension zone at a density trough.

Usage: python -B ch12b_clines_figures.py OUTDIR
Figure 12b.1 uses only values printed in the abstract of Mallet et al. (1990) Genetics 124:921-936: cline widths
at colour-pattern loci (H. erato 8.5-10.2 km, three loci; H. melpomene 11.7-13.4 km, four loci) and the
estimates s = 0.23 and sigma = 2.6 km (erato), s = 0.25 and sigma = 3.7 km (melpomene). Curves use the sigmoid
p(x) = (1 + tanh(2x / w)) / 2, whose maximum slope is 1 / w, with a common centre at 0 km.
Figure 12b.2 is a stepping-stone simulation (seed 20261126): 81 demes, haploid selection s = 0.01 favouring
allele A to the right of the centre and a to the left, nearest-neighbour migration m (so sigma^2 = m demes^2
per generation), reflecting ends. Deterministic equilibria for sigma / sqrt(s) = 2, 4 and 8 demes; with drift,
Wright-Fisher sampling of N = 10 haploids per deme for sigma / sqrt(s) = 4, 2000 generations of burn-in and
the mean over 20000 further generations.
Figure 12b.3 is a schematic; its curves are not fitted to data.
"""
import os, sys
import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()
rng = np.random.default_rng(20261126)


def tanh_cline(x, w, c=0.0):
    return 0.5 * (1 + np.tanh(2 * (x - c) / w))


def max_slope_width(x, p):
    return 1.0 / np.max(np.abs(np.diff(p) / np.diff(x)))


# Figure 12b.1: Heliconius cline widths (Mallet et al. 1990)
sp = [("H. erato", 8.5, 10.2, 2.6, 0.23, bs.BLUE), ("H. melpomene", 11.7, 13.4, 3.7, 0.25, bs.ORANGE)]
x = np.linspace(-30, 30, 1201)
fig = plt.figure(figsize=(160 * bs.MM, 66 * bs.MM))
a1 = fig.add_axes([0.08, 0.2, 0.44, 0.68])
a2 = fig.add_axes([0.66, 0.2, 0.31, 0.68])
for name, w0, w1, sig, s, col in sp:
    a1.fill_between(x, tanh_cline(x, w0), tanh_cline(x, w1), color=col, alpha=0.25, lw=0)
    a1.plot(x, tanh_cline(x, w0), color=col, lw=1.1, label="%s (%.1f-%.1f km)" % (name, w0, w1))
    a1.plot(x, tanh_cline(x, w1), color=col, lw=1.1, ls="--")
w = 10.2
a1.plot([-w / 2, w / 2], [0, 1], color="#333333", lw=0.7, ls=":")
a1.annotate("", xy=(-w / 2, 0.06), xytext=(w / 2, 0.06), arrowprops=dict(arrowstyle="<->", lw=0.6, color="#333333"))
a1.text(w / 2 + 1.2, 0.06, "width", va="center", fontsize=6.5, color="#333333")
a1.set_xlim(-30, 30); a1.set_ylim(-0.03, 1.12)
a1.set_xlabel("Distance from cline centre (km)"); a1.set_ylabel("Allele frequency")
a1.legend(frameon=False, loc="upper left", fontsize=6.5)
ratios = []
for i, (name, w0, w1, sig, s, col) in enumerate(sp):
    q = sig / np.sqrt(s)
    ratios += [w0 / q, w1 / q]
    a2.plot([q, q], [w0, w1], color=col, lw=2.2, solid_capstyle="butt")
    a2.text(q - 0.3, (w0 + w1) / 2, name, va="center", ha="right", fontsize=6.5, color="#000000", style="italic")
    print("%s sigma/sqrt(s) = %.2f km, width / (sigma/sqrt(s)) = %.2f-%.2f" % (name, q, w0 / q, w1 / q))
qq = np.linspace(0, 10, 2)
a2.plot(qq, min(ratios) * qq, color=bs.GREY_TXT, lw=0.6, ls=":")
a2.plot(qq, max(ratios) * qq, color=bs.GREY_TXT, lw=0.6, ls=":")
a2.text(0.5, 15.2, "dotted lines: width = %.1f and %.1f" % (min(ratios), max(ratios)), fontsize=6.5, color="#333333")
a2.text(0.5, 14.0, "times σ / √s", fontsize=6.5, color="#333333")
a2.set_xlim(0, 10); a2.set_ylim(0, 16.5)
a2.set_xlabel("σ / √s (km)"); a2.set_ylabel("Cline width (km)")
a1.text(-0.15, 1.04, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")
a2.text(-0.25, 1.04, "b", transform=a2.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig12b_1_heliconius_cline_widths"))

# Figure 12b.2: stepping-stone clines with and without drift
K, S = 81, 0.01
pos = np.arange(K) - K // 2
env = np.where(pos > 0, 1.0, np.where(pos < 0, -1.0, 0.0))


def step(p, m):
    f = 1 + S * env
    p = p * f / (p * f + (1 - p) * (2 - f))
    left = np.concatenate([p[:1], p[:-1]])
    right = np.concatenate([p[1:], p[-1:]])
    return (1 - m) * p + m / 2 * (left + right)


def equilibrium(m):
    p = np.where(pos > 0, 0.9, 0.1).astype(float)
    for _ in range(200000):
        q = step(p, m)
        if np.max(np.abs(q - p)) < 1e-12:
            return q
        p = q
    return p


fig = plt.figure(figsize=(160 * bs.MM, 66 * bs.MM))
a1 = fig.add_axes([0.08, 0.2, 0.40, 0.68])
a2 = fig.add_axes([0.58, 0.2, 0.40, 0.68])
for r, col in [(2, bs.BLUE), (4, bs.GREEN), (8, bs.ORANGE)]:
    pe = equilibrium(r * r * S)
    a1.plot(pos, pe, color=col, lw=1.3, label="σ / √s = %d demes" % r)
    print("deterministic r=%d width (1/max slope) = %.2f demes" % (r, max_slope_width(pos, pe)))
a1.set_xlim(-40, 40); a1.set_ylim(-0.03, 1.12)
a1.set_xlabel("Deme (habitat boundary at 0)"); a1.set_ylabel("Frequency of allele A")
a1.legend(frameon=False, loc="center right", fontsize=6.5)
r, N = 4, 10
m = r * r * S
pdet = equilibrium(m)
p = pdet.copy()
for _ in range(2000):
    p = rng.binomial(N, step(p, m)) / N
acc = np.zeros(K); n = 0
snap = None
for t in range(20000):
    p = rng.binomial(N, step(p, m)) / N
    acc += p; n += 1
    if t == 9999:
        snap = p.copy()
pmean = acc / n
a2.plot(pos, snap, color=bs.GREY_TXT, lw=0.7, marker="o", ms=1.5, label="one generation")
a2.plot(pos, pmean, color=bs.RED, lw=1.3, label="mean over time")
a2.plot(pos, pdet, color=bs.GREEN, lw=1.0, ls="--", label="deterministic")
wd, wm = max_slope_width(pos, pdet), max_slope_width(pos, pmean)
print("drift N=%d: deterministic width %.2f, mean-cline width %.2f demes" % (N, wd, wm))
a2.set_xlim(-40, 40); a2.set_ylim(-0.03, 1.12)
a2.set_xlabel("Deme (habitat boundary at 0)"); a2.set_ylabel("Frequency of allele A")
a2.legend(frameon=False, loc="upper left", fontsize=6.5)
a2.text(39, 0.05, "N = %d, σ / √s = %d" % (N, r), ha="right", fontsize=6.5, color="#333333")
a1.text(-0.15, 1.04, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")
a2.text(-0.15, 1.04, "b", transform=a2.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig12b_2_simulated_clines"))

# Figure 12b.3: schematic of a tension zone trapped at a density trough
x = np.linspace(-40, 40, 801)
dens = 1 - 0.45 * np.exp(-x ** 2 / (2 * 5.0 ** 2))
fig = plt.figure(figsize=(160 * bs.MM, 80 * bs.MM))
a1 = fig.add_axes([0.08, 0.62, 0.44, 0.30])
a2 = fig.add_axes([0.08, 0.13, 0.44, 0.40])
a3 = fig.add_axes([0, 0, 1, 1])
a1.fill_between(x, 0, dens, color=bs.GREY_LIGHT, lw=0)
a1.plot(x, dens, color=bs.PURPLE, lw=1.2)
a1.set_xlim(-40, 40); a1.set_ylim(0, 1.25); a1.set_xticks([]); a1.set_yticks([])
a1.set_ylabel("Density")
a1.text(-38, 1.08, "Density trough at the zone centre", fontsize=6.5, color="#333333")
a2.plot(x, tanh_cline(x, 6), color=bs.BLUE, lw=1.4, label="selected barrier locus")
linked = 0.85 * tanh_cline(x, 6) + 0.15 * tanh_cline(x, 30)
a2.plot(x, linked, color=bs.GREEN, lw=1.2, ls="--", label="neutral marker, tightly linked")
a2.plot(x, tanh_cline(x, 45), color=bs.ORANGE, lw=1.2, label="neutral marker, unlinked")
a2.set_xlim(-40, 40); a2.set_ylim(-0.03, 1.3); a2.set_xticks([]); a2.set_yticks([0, 0.5, 1])
a2.set_xlabel("Distance along a transect"); a2.set_ylabel("Allele frequency")
a2.legend(frameon=False, loc="upper left", fontsize=6.5)
a3.set_axis_off(); a3.set_xticks([]); a3.set_yticks([])
bs.panel(a3, 0.585, 0.66, 0.40, 0.27, "Tension zone", "Dispersal into the zone balances\nselection against hybrids; the zone\ncan move and can be trapped at a\nbarrier or density trough", fc=bs.BLUE_BG)
bs.panel(a3, 0.585, 0.36, 0.40, 0.27, "Hybrid sink", "Unfit hybrids lower density in the\nzone; physical barrier, density dip\nand linkage combine as a product", fc=bs.GREY_LIGHT)
bs.panel(a3, 0.585, 0.06, 0.40, 0.27, "Linked and unlinked markers", "A marker near a barrier locus keeps\na steep step; an unlinked marker\nrecombines away and spreads", fc=bs.RED_BG)
a1.text(-0.15, 1.04, "a", transform=a1.transAxes, fontsize=10, fontweight="bold", va="bottom")
a2.text(-0.15, 1.04, "b", transform=a2.transAxes, fontsize=10, fontweight="bold", va="bottom")
a3.text(0.575, 0.94, "c", transform=a3.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig12b_3_tension_zone_schematic"))
