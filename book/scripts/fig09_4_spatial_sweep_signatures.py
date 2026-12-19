"""Figure 9.4: illustrative spatial scans for a hard sweep, a soft sweep, and a
soft shoulder.

Usage: python -B fig09_4_spatial_sweep_signatures.py OUTDIR
No random numbers. Curves are computed from a documented hitchhiking
approximation plus a schematic haplotype and site-frequency model. They are
illustrative, not empirical data and not a published genome scan.

Diversity trough. After a complete hard sweep, Maynard Smith and Haigh (1974)
reduce heterozygosity at a linked neutral site. With conditioning on fixation,
a standard approximation is
    p_hh(r) = (4 N s)^{- r / s},
    pi(r) / pi_0 = 1 - p_hh(r)^2,
where r is the recombination fraction to the selected site and p_hh is the
frequency of chromosomes that never recombined off the selected background
(Kim and Nielsen 2004; Maynard Smith and Haigh 1974). Illustrative parameters:
s = 0.01, 4 N s = 1000 (same scaled selection strength used in Schrider,
Mendes, Kern and colleagues 2015 simulation examples), recombination
1 cM/Mb so r = 10^{-8} per bp. Distances are plotted in kb on either side of
the target.

Soft sweep. Two equally frequent founding haplotypes share the adaptive
allele (illustrative standing-variation or recurrent-origin case). Residual
diversity at distance r is
    pi_soft / pi_0 = 1 - p_hh(r)^2 / m,   m = 2,
so the trough is shallower than the hard-sweep trough of the same s.

Soft shoulder. Schrider, Mendes, Kern and colleagues (2015) showed that
windows flanking a hard sweep recover diversity and carry two or more
haplotypes at elevated frequency, producing summary statistics that can
resemble a soft sweep. The hard-sweep scan is therefore annotated with
shoulder bands where 0.25 < pi/pi_0 < 0.75. A second haplotype is given
frequency p_2 = min(2 p_hh (1 - p_hh), 1 - p_hh) on the hard-sweep scan,
which peaks at intermediate p_hh, matching the shoulder argument that
recombination during the sojourn links more than one haplotype to the
adaptive allele.

Haplotype statistics. Garud and colleagues (2015): H1 is the sum of squared
haplotype frequencies, H12 squares the sum of the two commonest haplotypes
before adding the rest, and H2/H1 drops the most common haplotype from H1.
Hard-sweep haplotypes: [p_hh, p_2, remainder split equally among 12 rare
haplotypes]. Soft-sweep haplotypes: two leading haplotypes each p_hh/2,
remainder split among 12 rare haplotypes. Both are blended toward an equal-
frequency neutral haplotype set with weight 1 - p_hh^2 so that far-flanking
windows return toward the neutral baseline.

Site-frequency spectra, sample n = 20, used only to compute Tajima's D and
Fay and Wu's H. Neutral unfolded expectation xi_i proportional to 1/i.
Hard-sweep centre: mixture with weight p_hh^2 of a schematic hitchhiking
spectrum (excess singletons and high-frequency derived alleles) and the
neutral spectrum. Soft-sweep centre: the same distance weight applied to a
milder hitchhiking spectrum, 0.40 * hard-centre + 0.60 * neutral, so Tajima's
D and Fay and Wu's H stay negative but weaker than in a hard sweep. Fay and
Wu's H is pi - theta_H with theta_H = sum_i 2 i^2 xi_i / (n (n-1)). Tajima's
D uses the standard sample-size constants. These spectra are schematic
illustrations of the expected skew, not simulated coalescent draws.

The figure is labelled computed / illustrative.
"""
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import bookstyle as bs

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
bs.setup()

S = 0.01
FOUR_NS = 1000.0
R_PER_BP = 1e-8
N_SAMPLE = 20
M_SOFT = 2
N_RARE = 12
KB = np.linspace(-250, 250, 501)
R = np.abs(KB) * 1000.0 * R_PER_BP


def p_hh(r):
    return FOUR_NS ** (-r / S)


def _neutral_haps():
    n_h = N_RARE + 2
    return np.ones(n_h, dtype=float) / n_h


def _blend_to_neutral(freqs, p):
    w = float(np.clip(p, 0.0, 1.0)) ** 2
    mixed = w * freqs + (1.0 - w) * _neutral_haps()
    return mixed / mixed.sum()


def haplotype_freqs_hard(p):
    p = float(np.clip(p, 0.0, 1.0))
    p2 = min(2.0 * p * (1.0 - p), 1.0 - p)
    rest = max(0.0, 1.0 - p - p2)
    rare = rest / N_RARE
    freqs = np.array([p, p2] + [rare] * N_RARE, dtype=float)
    tot = freqs.sum()
    freqs = freqs / tot if tot > 0 else freqs
    return _blend_to_neutral(freqs, p)


def haplotype_freqs_soft(p):
    p = float(np.clip(p, 0.0, 1.0))
    lead = 0.5 * p
    rest = max(0.0, 1.0 - p)
    rare = rest / N_RARE
    freqs = np.array([lead, lead] + [rare] * N_RARE, dtype=float)
    tot = freqs.sum()
    freqs = freqs / tot if tot > 0 else freqs
    return _blend_to_neutral(freqs, p)


def h_stats(freqs):
    f = np.sort(freqs)[::-1]
    h1 = float(np.sum(f ** 2))
    h12 = float((f[0] + f[1]) ** 2 + np.sum(f[2:] ** 2))
    h2 = float(np.sum(f[1:] ** 2))
    return h1, h12, (h2 / h1 if h1 > 0 else 0.0)


def neutral_sfs(n):
    i = np.arange(1, n)
    xi = 1.0 / i
    return xi / xi.sum()


def hard_center_sfs(n):
    i = np.arange(1, n)
    xi = np.zeros(n - 1)
    xi[0] = 0.55
    xi[-1] = 0.25
    xi[-2] = 0.08
    mid = (i > 1) & (i < n - 2)
    xi[mid] = 0.12 / mid.sum()
    return xi / xi.sum()


def soft_center_sfs(n):
    return 0.40 * hard_center_sfs(n) + 0.60 * neutral_sfs(n)


XI_NEU = neutral_sfs(N_SAMPLE)
XI_HARD = hard_center_sfs(N_SAMPLE)
XI_SOFT = soft_center_sfs(N_SAMPLE)


def tajima_d(xi, n):
    i = np.arange(1, n)
    s = float(np.sum(xi))
    if s <= 0:
        return 0.0
    pi = float(np.sum(2.0 * i * (n - i) / (n * (n - 1.0)) * xi))
    a1 = np.sum(1.0 / np.arange(1, n))
    a2 = np.sum(1.0 / np.arange(1, n) ** 2)
    b1 = (n + 1.0) / (3.0 * (n - 1.0))
    b2 = 2.0 * (n * n + n + 3.0) / (9.0 * n * (n - 1.0))
    c1 = b1 - 1.0 / a1
    c2 = b2 - (n + 2.0) / (a1 * n) + a2 / (a1 * a1)
    e1 = c1 / a1
    e2 = c2 / (a1 * a1 + a2)
    denom = np.sqrt(max(e1 * s + e2 * s * (s - 1.0), 1e-16))
    return (pi - s / a1) / denom


def fay_wu_h(xi, n):
    i = np.arange(1, n)
    pi = float(np.sum(2.0 * i * (n - i) / (n * (n - 1.0)) * xi))
    theta_h = float(np.sum(2.0 * i * i / (n * (n - 1.0)) * xi))
    return pi - theta_h


def scan_stats(p, kind):
    pi_ratio = []
    d_vals = []
    h_vals = []
    h12_vals = []
    h2h1_vals = []
    for pj in p:
        if kind == "hard":
            w = pj ** 2
            xi = w * XI_HARD + (1.0 - w) * XI_NEU
            freqs = haplotype_freqs_hard(pj)
            pi_ratio.append(1.0 - pj ** 2)
        else:
            w = pj ** 2
            xi = w * XI_SOFT + (1.0 - w) * XI_NEU
            freqs = haplotype_freqs_soft(pj)
            pi_ratio.append(1.0 - (pj ** 2) / M_SOFT)
        _, h12, h2h1 = h_stats(freqs)
        d_vals.append(tajima_d(xi, N_SAMPLE))
        h_vals.append(fay_wu_h(xi, N_SAMPLE))
        h12_vals.append(h12)
        h2h1_vals.append(h2h1)
    return {
        "pi": np.array(pi_ratio),
        "D": np.array(d_vals),
        "H": np.array(h_vals),
        "H12": np.array(h12_vals),
        "H2H1": np.array(h2h1_vals),
    }


p = p_hh(R)
hard = scan_stats(p, "hard")
soft = scan_stats(p, "soft")

# Neutral reference values from the schematic neutral SFS and a flat haplotype mix.
xi_n = XI_NEU
d_neu = tajima_d(xi_n, N_SAMPLE)
h_neu = fay_wu_h(xi_n, N_SAMPLE)
neu_freqs = _neutral_haps()
_, h12_neu, h2h1_neu = h_stats(neu_freqs)

i0 = int(np.argmin(np.abs(KB)))
# Shoulder: first position to the right of the target with 0.25 < pi/pi0 < 0.75
shoulder_idx = np.where((KB > 0) & (hard["pi"] > 0.25) & (hard["pi"] < 0.75))[0]
i_sh = int(shoulder_idx[len(shoulder_idx) // 2]) if len(shoulder_idx) else i0

print("Figure 9.4 illustrative scan parameters: s=%.3f, 4Ns=%.0f, r=%.1e per bp, n=%d, m_soft=%d"
      % (S, FOUR_NS, R_PER_BP, N_SAMPLE, M_SOFT))
print("Neutral schematic: Tajima D %.3f, Fay-Wu H %.3f, H12 %.3f, H2/H1 %.3f"
      % (d_neu, h_neu, h12_neu, h2h1_neu))
print("Hard sweep at target (0 kb): pi/pi0 %.3f, D %.3f, H %.3f, H12 %.3f, H2/H1 %.3f"
      % (hard["pi"][i0], hard["D"][i0], hard["H"][i0], hard["H12"][i0], hard["H2H1"][i0]))
print("Soft sweep at target (0 kb): pi/pi0 %.3f, D %.3f, H %.3f, H12 %.3f, H2/H1 %.3f"
      % (soft["pi"][i0], soft["D"][i0], soft["H"][i0], soft["H12"][i0], soft["H2H1"][i0]))
print("Hard-sweep shoulder at %.1f kb: pi/pi0 %.3f, D %.3f, H %.3f, H12 %.3f, H2/H1 %.3f"
      % (KB[i_sh], hard["pi"][i_sh], hard["D"][i_sh], hard["H"][i_sh], hard["H12"][i_sh], hard["H2H1"][i_sh]))
print("Hard sweep at 200 kb: pi/pi0 %.3f, H12 %.3f, H2/H1 %.3f"
      % (hard["pi"][-1], hard["H12"][-1], hard["H2H1"][-1]))

fig = plt.figure(figsize=(160 * bs.MM, 168 * bs.MM))
axes = [
    fig.add_axes([0.11, 0.76, 0.84, 0.18]),
    fig.add_axes([0.11, 0.54, 0.84, 0.18]),
    fig.add_axes([0.11, 0.32, 0.84, 0.18]),
    fig.add_axes([0.11, 0.10, 0.84, 0.18]),
]
letters = ["a", "b", "c", "d"]
ylabels = [
    "Nucleotide diversity, $\\pi$ / $\\pi_0$",
    "Tajima's D",
    "Fay and Wu's H",
    "Haplotype homozygosity",
]

# Shoulder bands from the hard-sweep diversity recovery.
sh_mask = (hard["pi"] > 0.25) & (hard["pi"] < 0.75)
# split left and right of target
left = sh_mask & (KB < 0)
right = sh_mask & (KB > 0)


def shade_shoulders(ax):
    if np.any(left):
        ax.axvspan(KB[left][0], KB[left][-1], color=bs.GREY_LIGHT, lw=0, zorder=0)
    if np.any(right):
        ax.axvspan(KB[right][0], KB[right][-1], color=bs.GREY_LIGHT, lw=0, zorder=0)
    ax.axvline(0, color=bs.GREY_TXT, lw=0.6, ls=":")


for ax, let in zip(axes, letters):
    shade_shoulders(ax)
    ax.set_xlim(-250, 250)
    ax.set_xticks([-200, -100, 0, 100, 200])
    ax.text(-0.10, 1.04, let, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

axes[0].plot(KB, hard["pi"], color=bs.RED, lw=1.4, label="Hard sweep")
axes[0].plot(KB, soft["pi"], color=bs.BLUE, lw=1.4, label="Soft sweep")
axes[0].axhline(1.0, color=bs.GREY_TXT, lw=0.6, ls="--")
axes[0].set_ylim(0, 1.18)
axes[0].set_yticks([0, 0.25, 0.5, 0.75, 1])
axes[0].set_ylabel(ylabels[0])
axes[0].legend(frameon=False, loc="lower right", fontsize=7)
axes[0].text(0.02, 0.08, "grey bands: soft shoulder of the hard sweep", transform=axes[0].transAxes,
             fontsize=6.5, ha="left", va="bottom")

axes[1].plot(KB, hard["D"], color=bs.RED, lw=1.4, label="Hard sweep")
axes[1].plot(KB, soft["D"], color=bs.BLUE, lw=1.4, label="Soft sweep")
axes[1].axhline(d_neu, color=bs.GREY_TXT, lw=0.6, ls="--")
axes[1].set_ylabel(ylabels[1])
dmin = min(hard["D"].min(), soft["D"].min(), d_neu) - 0.15
dmax = max(hard["D"].max(), soft["D"].max(), d_neu) + 0.25
axes[1].set_ylim(dmin, dmax)
axes[1].legend(frameon=False, loc="lower right", fontsize=7)

axes[2].plot(KB, hard["H"], color=bs.RED, lw=1.4, label="Hard sweep")
axes[2].plot(KB, soft["H"], color=bs.BLUE, lw=1.4, label="Soft sweep")
axes[2].axhline(h_neu, color=bs.GREY_TXT, lw=0.6, ls="--")
axes[2].set_ylabel(ylabels[2])
hmin = min(hard["H"].min(), soft["H"].min(), h_neu) - 0.08
hmax = max(hard["H"].max(), soft["H"].max(), h_neu) + 0.12
axes[2].set_ylim(hmin, hmax)
axes[2].legend(frameon=False, loc="lower right", fontsize=7)

axes[3].plot(KB, hard["H12"], color=bs.RED, lw=1.4, label="Hard H12")
axes[3].plot(KB, soft["H12"], color=bs.BLUE, lw=1.4, label="Soft H12")
axes[3].plot(KB, hard["H2H1"], color=bs.RED, lw=1.2, ls="--", label="Hard H2/H1")
axes[3].plot(KB, soft["H2H1"], color=bs.BLUE, lw=1.2, ls="--", label="Soft H2/H1")
axes[3].set_ylim(0, 1.48)
axes[3].set_yticks([0, 0.25, 0.5, 0.75, 1])
axes[3].set_ylabel(ylabels[3])
axes[3].set_xlabel("Distance from selected site (kb); computed / illustrative, not empirical data")
axes[3].legend(frameon=False, loc="upper center", ncol=4, fontsize=6.5,
               bbox_to_anchor=(0.50, 0.99))

fig.text(
    0.11,
    0.965,
    "Computed hitchhiking scans (s = 0.01, 4Ns = 1000); not a published dataset",
    fontsize=7,
    ha="left",
    va="top",
)

bs.save(fig, os.path.join(out, "fig09_4_spatial_sweep_signatures"))
