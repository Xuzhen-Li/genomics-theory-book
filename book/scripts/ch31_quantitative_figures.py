"""Chapter 31 figures: the Price equation partition, deflection of the response by G, and predicted versus observed response.

Usage: python -B ch31_quantitative_figures.py OUTDIR
The output file names follow the figure numbers in the chapter: fig31_1 (Price equation),
fig31_2 (G matrix deflection), fig31_4 (predicted versus observed response).
Seed 20261126 throughout.
Figure 31.1 is a schematic of the Price equation (Price 1970, 1972). Panel a: 4,000 individuals with a standard
normal trait; relative fitness w/w-bar = 1 + 0.4 z, clipped at 0. Panel b: offspring trait = midparent trait
- 0.15 z + normal noise (s.d. 0.6), an illustrative transmission bias. Not data.
Figure 31.2 shows the geometry of Dz = G beta (Lande 1979; Lande and Arnold 1983) in standardised units: two
traits with unit additive genetic variance and correlation r = 0.7 or -0.7; ellipses enclose about 95% of the
additive genetic values (chi-square, 2 d.f.). Not data.
Figure 31.4 compares the response predicted by Dz = G beta with the observed change for five illustrative traits.
It is a schematic, not an empirical dataset; the observed values are illustrative.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from matplotlib.lines import Line2D
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()
rng = np.random.default_rng(20261126)


def arrow(ax, p0, p1, color, lw=1.6, ls="-", ms=9, zorder=5):
    a = FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=ms, color=color, lw=lw,
                        linestyle=ls, shrinkA=0, shrinkB=0, zorder=zorder)
    ax.add_patch(a)
    return a


def kde(x, w=None, grid=None, bw=0.28):
    w = np.ones_like(x) if w is None else w
    d = (grid[:, None] - x[None, :]) / bw
    k = np.exp(-0.5 * d ** 2) * w[None, :]
    return k.sum(1) / (w.sum() * bw * np.sqrt(2 * np.pi))


# ---------------------------------------------------------------- Figure 31.1
n = 4000
z = rng.normal(0, 1, n)
wr = np.clip(1.0 + 0.4 * z, 0.0, None)
zbar = z.mean()
zsel = np.sum(wr * z) / np.sum(wr)
zoff = z - 0.15 * z + rng.normal(0.0, 0.6, n)
zoffw = np.sum(wr * zoff) / np.sum(wr)
S = zsel - zbar
T = zoffw - zsel
tot = zoffw - zbar

grid = np.linspace(-3.8, 4.0, 400)
fig = plt.figure(figsize=(170 * bs.MM, 92 * bs.MM))
gs = fig.add_gridspec(2, 2, height_ratios=[3.6, 1.0], left=0.075, right=0.985, bottom=0.06, top=0.92,
                      wspace=0.20, hspace=0.62)
a1 = fig.add_subplot(gs[0, 0]); a2 = fig.add_subplot(gs[0, 1])
b1 = fig.add_subplot(gs[1, :]); b1.axis("off")

d_all = kde(z, grid=grid)
d_sel = kde(z, wr, grid=grid)
d_off = kde(zoff, wr, grid=grid)

a1.fill_between(grid, d_all, color=bs.GREY_LIGHT, zorder=1)
a1.plot(grid, d_all, color=bs.GREY_TXT, lw=1.2, zorder=2)
a1.plot(grid, d_sel, color=bs.ORANGE_TXT, lw=1.4, zorder=3)
a1.set_ylim(0, 0.66); a1.set_xlim(-3.8, 4.0)
a1.vlines(zbar, 0, 0.44, color="#333333", lw=0.8)
a1.vlines(zsel, 0, 0.44, color=bs.ORANGE_TXT, lw=0.8, ls="--")
arrow(a1, (zbar, 0.47), (zsel, 0.47), bs.ORANGE_TXT)
a1.text((zbar + zsel) / 2, 0.485, "S", ha="center", va="bottom", fontsize=8, color=bs.ORANGE_TXT, fontweight="bold")
a1.text(-3.65, 0.63, "solid line: mean of\nall parents", ha="left", va="top", fontsize=6.5, color="#333333")
a1.text(3.9, 0.63, "dashed line: mean of\nselected parents", ha="right", va="top", fontsize=6.5, color=bs.ORANGE_TXT)
a1.set_xlabel("Trait value z of parents")
a1.set_ylabel("Density")
h1 = [Line2D([], [], color=bs.GREY_TXT, lw=1.2), Line2D([], [], color=bs.ORANGE_TXT, lw=1.4)]
a1.legend(h1, ["all parents", "parents weighted by relative fitness"], loc="upper center", ncol=2,
          frameon=False, fontsize=6.5, bbox_to_anchor=(0.5, -0.24), handlelength=1.8, columnspacing=1.2)

a2.plot(grid, d_sel, color=bs.ORANGE_TXT, lw=1.4, ls="--")
a2.fill_between(grid, d_off, color=bs.BLUE_BG, zorder=1)
a2.plot(grid, d_off, color=bs.BLUE, lw=1.4, zorder=3)
a2.set_ylim(0, 0.66); a2.set_xlim(-3.8, 4.0)
a2.vlines(zsel, 0, 0.44, color=bs.ORANGE_TXT, lw=0.8, ls="--")
a2.vlines(zoffw, 0, 0.44, color=bs.BLUE, lw=0.8)
arrow(a2, (zsel, 0.47), (zoffw, 0.47), bs.BLUE)
a2.text((zsel + zoffw) / 2, 0.485, "transmission", ha="center", va="bottom", fontsize=7, color=bs.BLUE)
a2.text(3.9, 0.63, "dashed line: mean of\nselected parents", ha="right", va="top", fontsize=6.5, color=bs.ORANGE_TXT)
a2.text(-3.65, 0.63, "solid line: mean of\noffspring", ha="left", va="top", fontsize=6.5, color=bs.BLUE)
a2.set_xlabel("Trait value z")
a2.set_ylabel("Density (fitness-weighted)")
h2 = [Line2D([], [], color=bs.ORANGE_TXT, lw=1.4, ls="--"), Line2D([], [], color=bs.BLUE, lw=1.4)]
a2.legend(h2, ["selected parents", "their offspring"], loc="upper center", ncol=2,
          frameon=False, fontsize=6.5, bbox_to_anchor=(0.5, -0.24), handlelength=1.8, columnspacing=1.2)

b1.set_xlim(0, 1); b1.set_ylim(0, 1)
b1.text(0.5, 0.66, r"$\Delta\bar{z}\;=\;\mathrm{Cov}(w,\,z)/\bar{w}\;+\;\mathrm{E}(w\,\Delta z)/\bar{w}$",
        ha="center", va="center", fontsize=10)
b1.text(0.5, 0.16, "change in mean (%.2f)   =   selection term S (%.2f)   +   transmission term (%.2f)" % (tot, S, T),
        ha="center", va="center", fontsize=7.5)
for a, l in ((a1, "a"), (a2, "b")):
    a.text(-0.13, 1.03, l, transform=a.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig31_1_price_equation_partition"))


# ---------------------------------------------------------------- Figure 31.2
def ellipse_pts(G, k, m=300):
    vals, vecs = np.linalg.eigh(G)
    t = np.linspace(0, 2 * np.pi, m)
    return vecs @ np.diag(k * np.sqrt(vals)) @ np.vstack([np.cos(t), np.sin(t)])

fig, axes = plt.subplots(1, 2, figsize=(160 * bs.MM, 80 * bs.MM))
fig.subplots_adjust(left=0.07, right=0.98, bottom=0.13, top=0.90, wspace=0.25)
beta = np.array([1.0, 0.35]); beta = beta / np.linalg.norm(beta) * 1.2
for ax, r, lab in ((axes[0], 0.7, "Positive genetic covariance (r = 0.7)"),
                   (axes[1], -0.7, "Negative genetic covariance (r = −0.7)")):
    G = np.array([[1.0, r], [r, 1.0]])
    resp = G @ beta
    e = ellipse_pts(G, np.sqrt(5.991))
    ax.plot(e[0], e[1], color=bs.GREY_TXT, lw=1.0)
    ax.axhline(0, color=bs.GREY_BAND, lw=0.5, zorder=0)
    ax.axvline(0, color=bs.GREY_BAND, lw=0.5, zorder=0)
    arrow(ax, (0, 0), tuple(beta), bs.ORANGE_TXT, lw=1.8)
    arrow(ax, (0, 0), tuple(resp), bs.BLUE, lw=1.8)
    ax.set_xlim(-3.2, 3.2); ax.set_ylim(-3.0, 3.0)
    ax.set_aspect("equal")
    ax.set_xticks([-3, -2, -1, 0, 1, 2, 3]); ax.set_yticks([-3, -2, -1, 0, 1, 2, 3])
    ax.set_xlabel("Trait 1 (standardised)")
    ax.set_ylabel("Trait 2 (standardised)")
    ax.set_title(lab, fontsize=8)
    if r > 0:
        ax.text(beta[0] + 0.12, beta[1] - 0.10, "β", color=bs.ORANGE_TXT, fontsize=10, fontweight="bold", va="top")
        ax.text(resp[0] + 0.05, resp[1] + 0.15, "Δz̄ = Gβ", color=bs.BLUE, fontsize=8.5, fontweight="bold", va="bottom", ha="left")
    else:
        ax.text(beta[0] + 0.12, beta[1] + 0.08, "β", color=bs.ORANGE_TXT, fontsize=10, fontweight="bold", va="bottom")
        ax.text(resp[0] + 0.12, resp[1] - 0.10, "Δz̄ = Gβ", color=bs.BLUE, fontsize=8.5, fontweight="bold", va="top")
leg = [Line2D([], [], color=bs.GREY_TXT, lw=1.0),
       Line2D([], [], color=bs.ORANGE_TXT, lw=1.8),
       Line2D([], [], color=bs.BLUE, lw=1.8)]
fig.legend(leg, ["G: additive genetic covariance ellipse", "β: selection gradient", "Δz̄ = Gβ: response"],
           loc="lower center", ncol=3, frameon=False, fontsize=7, bbox_to_anchor=(0.52, -0.01))
fig.subplots_adjust(bottom=0.20)
for a, l in zip(axes, "ab"):
    a.text(-0.13, 1.03, l, transform=a.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig31_2_g_matrix_deflection"))


# ---------------------------------------------------------------- Figure 31.4
traits = ["Trait 1", "Trait 2", "Trait 3", "Trait 4", "Trait 5"]
pred = np.array([0.42, 0.30, -0.18, 0.25, 0.10])
obs_short = np.array([0.39, 0.33, -0.15, 0.21, 0.13])
obs_later = np.array([0.22, 0.47, 0.04, 0.09, 0.27])
y = np.arange(len(traits))[::-1]
h = 0.26
fig, axes = plt.subplots(1, 2, figsize=(160 * bs.MM, 74 * bs.MM), sharey=True)
fig.subplots_adjust(left=0.09, right=0.98, bottom=0.16, top=0.84, wspace=0.12)
for ax, obs, title in ((axes[0], obs_short, "Short term: observed close to Gβ"),
                       (axes[1], obs_later, "Later generations: observed departs from Gβ")):
    ax.barh(y + h / 2, pred, height=h, color=bs.BLUE, label="predicted, Δz̄ = Gβ")
    ax.barh(y - h / 2, obs, height=h, color=bs.ORANGE, label="observed change")
    ax.axvline(0, color="#333333", lw=0.6)
    ax.set_xlim(-0.35, 0.62)
    ax.set_xticks([-0.2, 0.0, 0.2, 0.4, 0.6])
    ax.set_xlabel("Change in trait mean (standardised)")
    ax.set_title(title, fontsize=8)
axes[0].set_yticks(y); axes[0].set_yticklabels(traits)
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", ncol=2, frameon=False, fontsize=7.5, bbox_to_anchor=(0.53, 1.0))
for a, l in zip(axes, "ab"):
    a.text(-0.08 if l == "a" else -0.04, 1.03, l, transform=a.transAxes, fontsize=10, fontweight="bold", va="bottom")
bs.save(fig, os.path.join(out, "fig31_4_predicted_vs_observed_response"))
