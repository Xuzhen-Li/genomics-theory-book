"""Figure 9.6: spatial sweep footprints on the recombination-selection
axis r/s.

Usage: python -B fig09_6_spatial_rs_footprints.py OUTDIR
No random numbers. Curves are computed illustrations from documented
approximations, not empirical chromosome scans.

Diversity. After a completed hard sweep, a lineage remains on the
selected background with probability approximated by
    p_nr(r/s) = (4 N s)^{- r / s},
and pairwise diversity relative to the neutral baseline is
    pi / pi_0 = 1 - p_nr^2
(Maynard Smith and Haigh 1974; Kaplan, Hudson and Langley 1989;
Barton 1998; Kim and Nielsen 2004). Barton (1998) writes the
hitchhiking identity in the form h[r/s] (2 N s)^{-2 r/s}, with
h[r/s] -> 1 under tight linkage. The plotted curves use the 4 N s
parameterisation already used for Figure 9.4, with 4 N s = 1000
unless a panel varies that product.

Soft sweep. m equally frequent founding haplotypes share the
adaptive allele. Residual diversity is
    pi_soft / pi_0 = 1 - p_nr^2 / m,
with m = 3 in the plotted soft-sweep curves.

Soft shoulder. On the hard-sweep scan, windows with
0.25 < pi/pi_0 < 0.75 are marked as the shoulder, following the
argument of Schrider, Mendes, Hahn and Kern (2015) that
recombination on the flanks of a hard sweep can leave two or more
haplotypes at elevated frequency.

Haplotype statistics follow Garud and colleagues (2015). Hard-sweep
haplotypes are [p_nr, p_2, remainder split among 12 rare haplotypes]
with p_2 = min(2 p_nr (1 - p_nr), 1 - p_nr). Soft-sweep haplotypes
split p_nr equally among m = 3 leading haplotypes. Both sets are
blended toward an equal-frequency neutral haplotype set with weight
1 - p_nr^2.

Site-frequency spectra, sample n = 20, are schematic and are used
only to compute Tajima's D. Neutral unfolded expectation xi_i is
proportional to 1/i. The hard-sweep centre mixes a schematic
hitchhiking spectrum with the neutral spectrum using weight p_nr^2.
The soft-sweep centre uses 0.40 * hard-centre + 0.60 * neutral.
These spectra illustrate the expected skew; they are not coalescent
draws.

The x-axis is the dimensionless ratio r/s, from 0 to 0.20.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

os.environ["SOURCE_DATE_EPOCH"] = "1766102400"

FOUR_NS = 1000.0
N_SAMPLE = 20
M_SOFT = 3
N_RARE = 12
RS = np.linspace(0.0, 0.20, 401)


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


def p_nr(rs, four_ns=FOUR_NS):
    rs = np.asarray(rs, dtype=float)
    return four_ns ** (-rs)


def _neutral_haps():
    n_h = N_RARE + M_SOFT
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
    freqs = np.array([p, p2] + [rare] * N_RARE + [0.0] * (M_SOFT - 2), dtype=float)
    tot = freqs.sum()
    freqs = freqs / tot if tot > 0 else freqs
    return _blend_to_neutral(freqs, p)


def haplotype_freqs_soft(p):
    p = float(np.clip(p, 0.0, 1.0))
    lead = p / M_SOFT
    rest = max(0.0, 1.0 - p)
    rare = rest / N_RARE
    freqs = np.array([lead] * M_SOFT + [rare] * N_RARE, dtype=float)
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


def scan_hard(p):
    pi_ratio, d_vals, h12_vals, h2h1_vals = [], [], [], []
    for pj in p:
        w = pj ** 2
        xi = w * XI_HARD + (1.0 - w) * XI_NEU
        freqs = haplotype_freqs_hard(pj)
        _, h12, h2h1 = h_stats(freqs)
        pi_ratio.append(1.0 - pj ** 2)
        d_vals.append(tajima_d(xi, N_SAMPLE))
        h12_vals.append(h12)
        h2h1_vals.append(h2h1)
    return {
        "pi": np.array(pi_ratio),
        "D": np.array(d_vals),
        "H12": np.array(h12_vals),
        "H2H1": np.array(h2h1_vals),
    }


def scan_soft(p):
    pi_ratio, d_vals, h12_vals, h2h1_vals = [], [], [], []
    for pj in p:
        w = pj ** 2
        xi = w * XI_SOFT + (1.0 - w) * XI_NEU
        freqs = haplotype_freqs_soft(pj)
        _, h12, h2h1 = h_stats(freqs)
        pi_ratio.append(1.0 - (pj ** 2) / M_SOFT)
        d_vals.append(tajima_d(xi, N_SAMPLE))
        h12_vals.append(h12)
        h2h1_vals.append(h2h1)
    return {
        "pi": np.array(pi_ratio),
        "D": np.array(d_vals),
        "H12": np.array(h12_vals),
        "H2H1": np.array(h2h1_vals),
    }


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["svg.hashsalt"] = "fig09_6_spatial_rs_footprints"
    mpl.rcParams["pdf.fonttype"] = 42

    p = p_nr(RS)
    hard = scan_hard(p)
    soft = scan_soft(p)
    d_neu = tajima_d(XI_NEU, N_SAMPLE)
    _, h12_neu, h2h1_neu = h_stats(_neutral_haps())

    i0 = 0
    shoulder = np.where((hard["pi"] > 0.25) & (hard["pi"] < 0.75))[0]
    i_sh = int(shoulder[len(shoulder) // 2]) if len(shoulder) else 0
    i_far = int(np.argmin(np.abs(RS - 0.10)))

    print("Figure 9.6 illustrative scan: 4Ns=%.0f, m_soft=%d, n=%d" % (FOUR_NS, M_SOFT, N_SAMPLE))
    print("Neutral schematic: Tajima D %.4f, H12 %.4f, H2/H1 %.4f" % (d_neu, h12_neu, h2h1_neu))
    print(
        "Hard sweep at r/s=0: pi/pi0 %.4f, D %.4f, H12 %.4f, H2/H1 %.4f"
        % (hard["pi"][i0], hard["D"][i0], hard["H12"][i0], hard["H2H1"][i0])
    )
    print(
        "Soft sweep at r/s=0: pi/pi0 %.4f, D %.4f, H12 %.4f, H2/H1 %.4f"
        % (soft["pi"][i0], soft["D"][i0], soft["H12"][i0], soft["H2H1"][i0])
    )
    print(
        "Hard-sweep shoulder at r/s=%.4f: pi/pi0 %.4f, D %.4f, H12 %.4f, H2/H1 %.4f"
        % (RS[i_sh], hard["pi"][i_sh], hard["D"][i_sh], hard["H12"][i_sh], hard["H2H1"][i_sh])
    )
    print(
        "Hard sweep at r/s=%.2f: pi/pi0 %.4f, H12 %.4f, H2/H1 %.4f"
        % (RS[i_far], hard["pi"][i_far], hard["H12"][i_far], hard["H2H1"][i_far])
    )
    for four_ns in (100.0, 1000.0, 10000.0):
        p2 = p_nr(RS, four_ns)
        pi = 1.0 - p2 ** 2
        j = int(np.argmin(np.abs(RS - 0.05)))
        print("4Ns=%.0f at r/s=0.05: p_nr %.4f, pi/pi0 %.4f" % (four_ns, p2[j], pi[j]))

    fig = plt.figure(figsize=(160 * bs.MM, 182 * bs.MM))
    axes = [
        fig.add_axes([0.10, 0.735, 0.84, 0.195]),
        fig.add_axes([0.10, 0.425, 0.84, 0.195]),
        fig.add_axes([0.10, 0.075, 0.40, 0.195]),
        fig.add_axes([0.58, 0.075, 0.36, 0.195]),
    ]

    sh_mask = (hard["pi"] > 0.25) & (hard["pi"] < 0.75)

    def shade(ax):
        if np.any(sh_mask):
            ax.axvspan(RS[sh_mask][0], RS[sh_mask][-1], color=bs.GREY_LIGHT, lw=0, zorder=0)
        ax.axvline(0.0, color=bs.GREY_TXT, lw=0.6, ls=":")

    for ax, let in zip(axes, ["a", "b", "c", "d"]):
        shade(ax)
        ax.set_xlim(0.0, 0.20)
        ax.set_xticks([0.00, 0.05, 0.10, 0.15, 0.20])
        xpos = -0.08 if ax in axes[:2] else -0.16
        ax.text(xpos, 1.02, let, transform=ax.transAxes,
                fontsize=10, fontweight="bold", va="bottom")

    axes[0].plot(RS, hard["pi"], color=bs.RED, lw=1.4, label="Hard sweep")
    axes[0].plot(RS, soft["pi"], color=bs.BLUE, lw=1.4, label="Soft sweep, m = 3")
    for four_ns, col, ls in ((100.0, bs.ORANGE, "--"), (10000.0, bs.PURPLE, ":")):
        axes[0].plot(RS, 1.0 - p_nr(RS, four_ns) ** 2, color=col, lw=1.2, ls=ls,
                     label="Hard, 4Ns = %.0f" % four_ns)
    axes[0].axhline(1.0, color=bs.GREY_TXT, lw=0.6, ls="--")
    axes[0].set_ylim(0, 1.22)
    axes[0].set_yticks([0, 0.25, 0.5, 0.75, 1])
    axes[0].set_ylabel(r"Nucleotide diversity, $\pi/\pi_0$")
    axes[0].set_xlabel(r"Scaled recombination, $r/s$")
    axes[0].legend(frameon=False, loc="lower right", fontsize=7, ncol=2)

    axes[1].plot(RS, hard["D"], color=bs.RED, lw=1.4, label="Hard sweep")
    axes[1].plot(RS, soft["D"], color=bs.BLUE, lw=1.4, label="Soft sweep, m = 3")
    axes[1].axhline(d_neu, color=bs.GREY_TXT, lw=0.6, ls="--")
    axes[1].set_ylabel("Tajima's D")
    axes[1].set_xlabel(r"Scaled recombination, $r/s$")
    dmin = min(hard["D"].min(), soft["D"].min(), d_neu) - 0.15
    dmax = max(hard["D"].max(), soft["D"].max(), d_neu) + 0.25
    axes[1].set_ylim(dmin, dmax)
    axes[1].legend(frameon=False, loc="lower right", fontsize=7)

    axes[2].plot(RS, hard["H12"], color=bs.RED, lw=1.4, label="Hard H12")
    axes[2].plot(RS, soft["H12"], color=bs.BLUE, lw=1.4, label="Soft H12")
    axes[2].set_ylim(0, 1.22)
    axes[2].set_yticks([0, 0.25, 0.5, 0.75, 1])
    axes[2].set_ylabel("H12")
    axes[2].set_xlabel(r"Scaled recombination, $r/s$")
    axes[2].legend(frameon=False, loc="upper right", fontsize=7)

    axes[3].plot(RS, hard["H2H1"], color=bs.RED, lw=1.4, label="Hard H2/H1")
    axes[3].plot(RS, soft["H2H1"], color=bs.BLUE, lw=1.4, label="Soft H2/H1")
    axes[3].set_ylim(0, 1.22)
    axes[3].set_yticks([0, 0.25, 0.5, 0.75, 1])
    axes[3].set_ylabel("H2/H1")
    axes[3].set_xlabel(r"Scaled recombination, $r/s$")
    axes[3].legend(frameon=False, loc="upper right", fontsize=7)

    path = os.path.join(out, "fig09_6_spatial_rs_footprints")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    print("svg image tags", open(path + ".svg", encoding="utf-8").read().count("<image"))
    print("svg dc:date", "<dc:date>" in open(path + ".svg", encoding="utf-8").read())
    print("bookstyle.check", bs.check(fig))


if __name__ == "__main__":
    main()
