"""Figure 12.5: windowed D versus fd and fdM across admixture and diversity.

Usage: python -B fig12_5_d_versus_fd.py OUTDIR
Seed 20261126.

Derived-allele frequencies are simulated for ((P1, P2), P3), O under a
Wright-Fisher model. After the P1-P2 split, a fraction f of P2 haplotypes
is replaced by P3 haplotypes. Patterson's D, fd and fdM use the frequency
formulae of Durand et al. (2011), Martin et al. (2015) and Malinsky et al.
(2015, 2021). Panel (a) plots mean genome-wide D and fd against f for a
recent and an older P1-P2 split, each averaged over 20 replicates. Panel
(b) plots mean windowed D and fdM against SNPs per window after gene flow
with f = 0.25. Panel (c) plots the standard deviation of windowed D and
fdM under no gene flow. Panel (d) compares genome-wide D and fd under
random mating, persistent ancestral structure, and recent gene flow.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

SEED = 20261126
N_DIP = 60
MU = 3.0e-3
SAMPLE = 24
N_REP = 20
T_AFTER = 12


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


def wf_step(freq, two_n, rng, mu):
    nxt = rng.binomial(two_n, np.clip(freq, 0.0, 1.0)) / float(two_n)
    mut = rng.random(freq.size) < mu
    nxt = np.where(mut & (nxt < 0.5 / two_n), 1.0 / two_n, nxt)
    return nxt


def simulate(f_adm, t12, t123, n_sites, rng, structure=False):
    two_n = 2 * N_DIP
    panc = np.zeros(n_sites)
    for _ in range(300):
        panc = wf_step(panc, two_n, rng, MU)
    po = panc.copy()
    p123 = panc.copy()
    for _ in range(t123):
        po = wf_step(po, two_n, rng, MU)
        p123 = wf_step(p123, two_n, rng, MU)
    p3 = p123.copy()
    p12 = p123.copy()
    for _ in range(t12):
        po = wf_step(po, two_n, rng, MU)
        p3 = wf_step(p3, two_n, rng, MU)
        p12 = wf_step(p12, two_n, rng, MU)

    def haplotypes(p):
        return rng.random((SAMPLE, n_sites)) < p

    if structure:
        deme_a = panc.copy()
        deme_b = panc.copy()
        mig = 0.001
        po_s = panc.copy()
        for _ in range(t123 + t12):
            a_m = (1.0 - mig) * deme_a + mig * deme_b
            b_m = (1.0 - mig) * deme_b + mig * deme_a
            deme_a = wf_step(a_m, two_n, rng, MU)
            deme_b = wf_step(b_m, two_n, rng, MU)
            po_s = wf_step(po_s, two_n, rng, MU)
        h1 = haplotypes(deme_a)
        h2 = haplotypes(deme_b)
        h3 = haplotypes(deme_b)
        ho = haplotypes(po_s)
    else:
        h1 = haplotypes(p12)
        h2 = haplotypes(p12)
        h3 = haplotypes(p3)
        ho = haplotypes(po)
        n_rep = int(round(f_adm * SAMPLE))
        if n_rep:
            idx = rng.choice(SAMPLE, n_rep, replace=False)
            donor = haplotypes(p3)
            h2[idx] = donor[idx]

    p1 = h1.mean(axis=0)
    p2 = h2.mean(axis=0)
    p3 = h3.mean(axis=0)
    po = ho.mean(axis=0)
    for _ in range(T_AFTER):
        p1 = wf_step(p1, two_n, rng, MU)
        p2 = wf_step(p2, two_n, rng, MU)
        p3 = wf_step(p3, two_n, rng, MU)
        po = wf_step(po, two_n, rng, MU)

    def sample_freq(p):
        return rng.binomial(SAMPLE, np.clip(p, 0.0, 1.0)) / float(SAMPLE)

    return sample_freq(p1), sample_freq(p2), sample_freq(p3), sample_freq(po)


def site_scores(p1, p2, p3, po):
    abba = (1.0 - p1) * p2 * p3 * (1.0 - po)
    baba = p1 * (1.0 - p2) * p3 * (1.0 - po)
    s_num = abba - baba
    pd = np.where(p3 >= p2, p3, p2)
    s_den = (1.0 - p1) * pd * pd * (1.0 - po) - p1 * (1.0 - pd) * pd * (1.0 - po)
    pd_m = np.where(p1 >= p3, p1, p3)
    s_den_neg = -(((1.0 - pd_m) * p2 * pd_m * (1.0 - po)) - (pd_m * (1.0 - p2) * pd_m * (1.0 - po)))
    s_den_m = np.where(p2 >= p1, s_den, s_den_neg)
    mask = (p1 + p2 + p3 + po) > 0.0
    return mask, s_num, abba + baba, s_den, s_den_m


def genome_stats(p1, p2, p3, po):
    mask, s_num, s_d, s_den, s_den_m = site_scores(p1, p2, p3, po)
    num = float(s_num[mask].sum())
    den_d = float(s_d[mask].sum())
    den_f = float(s_den[mask].sum())
    den_m = float(s_den_m[mask].sum())
    d_stat = num / den_d if den_d > 0.0 else np.nan
    fd = num / den_f if den_f > 0.0 else np.nan
    fdm = num / den_m if den_m != 0.0 else np.nan
    return d_stat, fd, fdm, int(mask.sum())


def window_stats(p1, p2, p3, po, n_per):
    mask, s_num, s_d, s_den, s_den_m = site_scores(p1, p2, p3, po)
    idx = np.flatnonzero(mask)
    d_vals, fd_vals, fdm_vals = [], [], []
    for start in range(0, idx.size - n_per + 1, n_per):
        sl = idx[start:start + n_per]
        num = float(s_num[sl].sum())
        den_d = float(s_d[sl].sum())
        den_f = float(s_den[sl].sum())
        den_m = float(s_den_m[sl].sum())
        if den_d > 0.0:
            d_vals.append(num / den_d)
        if den_f > 0.0:
            fd_vals.append(num / den_f)
        if den_m != 0.0:
            fdm_vals.append(num / den_m)
    return np.asarray(d_vals), np.asarray(fd_vals), np.asarray(fdm_vals)


def mean_genome(f_adm, t12, t123, rng, structure=False, n_rep=N_REP, n_sites=8000):
    ds, fds, fdms = [], [], []
    for _ in range(n_rep):
        d_stat, fd, fdm, _n = genome_stats(*simulate(f_adm, t12, t123, n_sites, rng, structure))
        ds.append(d_stat)
        fds.append(fd)
        fdms.append(fdm)
    return float(np.mean(ds)), float(np.mean(fds)), float(np.mean(fdms))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.fonttype"] = "none"
    mpl.rcParams["svg.hashsalt"] = "fig12_5_d_versus_fd"
    rng = np.random.default_rng(SEED)

    fs = np.array([0.00, 0.05, 0.10, 0.15, 0.20, 0.30])
    d_recent, fd_recent, d_old, fd_old = [], [], [], []
    for f in fs:
        d_stat, fd, fdm = mean_genome(f, 60, 160, rng)
        d_recent.append(d_stat)
        fd_recent.append(fd)
        print("recent f=%.2f D=%.3f fd=%.3f fdM=%.3f" % (f, d_stat, fd, fdm))
    for f in fs:
        d_stat, fd, fdm = mean_genome(f, 140, 240, rng)
        d_old.append(d_stat)
        fd_old.append(fd)
        print("old f=%.2f D=%.3f fd=%.3f fdM=%.3f" % (f, d_stat, fd, fdm))

    win_sizes = [5, 8, 12, 20, 40, 80]
    # Pool windows from 4 independent genomes so small-window summaries are stable.
    gene_d = {w: [] for w in win_sizes}
    gene_fdm = {w: [] for w in win_sizes}
    null_d = {w: [] for w in win_sizes}
    null_fdm = {w: [] for w in win_sizes}
    gene_fd = {w: [] for w in win_sizes}
    for _ in range(4):
        pg = simulate(0.25, 60, 160, 16000, rng)
        pn = simulate(0.00, 60, 160, 16000, rng)
        gd, gfd, gfdm, gn = genome_stats(*pg)
        nd, nfd, nfdm, nn = genome_stats(*pn)
        print("gene genome D=%.3f fd=%.3f fdM=%.3f SNPs=%d" % (gd, gfd, gfdm, gn))
        print("null genome D=%.3f fd=%.3f fdM=%.3f SNPs=%d" % (nd, nfd, nfdm, nn))
        for w in win_sizes:
            dw, fw, mw = window_stats(*pg, w)
            gene_d[w].extend(dw.tolist())
            gene_fd[w].extend(fw.tolist())
            gene_fdm[w].extend(mw.tolist())
            dw, fw, mw = window_stats(*pn, w)
            null_d[w].extend(dw.tolist())
            null_fdm[w].extend(mw.tolist())

    mean_d, mean_fdm, mean_fd = [], [], []
    sd_d_null, sd_fdm_null = [], []
    frac_d_null, frac_fdm_null = [], []
    for w in win_sizes:
        mean_d.append(float(np.mean(gene_d[w])))
        mean_fd.append(float(np.mean(gene_fd[w])))
        mean_fdm.append(float(np.mean(gene_fdm[w])))
        sd_d_null.append(float(np.std(null_d[w], ddof=1)))
        sd_fdm_null.append(float(np.std(null_fdm[w], ddof=1)))
        frac_d_null.append(float(np.mean(np.asarray(null_d[w]) > 0.5)))
        frac_fdm_null.append(float(np.mean(np.asarray(null_fdm[w]) > 0.5)))
        print(
            "window SNPs=%d meanD=%.3f meanfd=%.3f meanfdM=%.3f "
            "sdDnull=%.3f sdfdMnull=%.3f fracDnull>0.5=%.3f fracfdMnull>0.5=%.3f "
            "minfd=%.3f maxfd=%.3f minfdM=%.3f maxfdM=%.3f"
            % (
                w, mean_d[-1], mean_fd[-1], mean_fdm[-1],
                sd_d_null[-1], sd_fdm_null[-1], frac_d_null[-1], frac_fdm_null[-1],
                float(np.min(gene_fd[w])), float(np.max(gene_fd[w])),
                float(np.min(gene_fdm[w])), float(np.max(gene_fdm[w])),
            )
        )

    d_null, fd_null, fdm_null = mean_genome(0.0, 60, 160, rng, structure=False)
    d_str, fd_str, fdm_str = mean_genome(0.0, 60, 160, rng, structure=True)
    d_gene, fd_gene, fdm_gene = mean_genome(0.25, 60, 160, rng, structure=False)
    print("null D=%.3f fd=%.3f fdM=%.3f" % (d_null, fd_null, fdm_null))
    print("structure D=%.3f fd=%.3f fdM=%.3f" % (d_str, fd_str, fdm_str))
    print("gene f=0.25 D=%.3f fd=%.3f fdM=%.3f" % (d_gene, fd_gene, fdm_gene))

    fig = plt.figure(figsize=(180 * bs.MM, 132 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.58, 0.40, 0.35])
    ax_b = fig.add_axes([0.58, 0.58, 0.38, 0.35])
    ax_c = fig.add_axes([0.08, 0.10, 0.40, 0.35])
    ax_d = fig.add_axes([0.58, 0.10, 0.38, 0.35])

    ax_a.plot(fs, d_recent, color=bs.BLUE, marker="o", ms=4.0, lw=1.3, label="D, recent split")
    ax_a.plot(fs, fd_recent, color=bs.ORANGE, marker="s", ms=4.0, lw=1.3, label="fd, recent split")
    ax_a.plot(fs, d_old, color=bs.BLUE, marker="o", ms=4.0, lw=1.1, ls="--", label="D, older split")
    ax_a.plot(fs, fd_old, color=bs.ORANGE, marker="s", ms=4.0, lw=1.1, ls="--", label="fd, older split")
    ax_a.axhline(0.0, color=bs.GREY_TXT, lw=0.6, ls=":")
    ax_a.set_xlim(-0.01, 0.31)
    ax_a.set_ylim(-0.08, 0.85)
    ax_a.set_xlabel("Admixture fraction f from P3 into P2")
    ax_a.set_ylabel("Mean genome-wide statistic")
    ax_a.legend(frameon=False, loc="upper left", fontsize=7)

    ax_b.plot(win_sizes, mean_d, color=bs.BLUE, marker="o", ms=4.0, lw=1.3, label="Mean windowed D")
    ax_b.plot(win_sizes, mean_fdm, color=bs.GREEN, marker="^", ms=4.0, lw=1.3, label="Mean windowed fdM")
    ax_b.set_xlabel("SNPs per window")
    ax_b.set_ylabel("Mean statistic, f = 0.25")
    ax_b.legend(frameon=False, loc="upper right", fontsize=7)
    ax_b.set_xlim(0, 86)

    ax_c.plot(win_sizes, sd_d_null, color=bs.BLUE, marker="o", ms=4.0, lw=1.3, label="SD of windowed D")
    ax_c.plot(win_sizes, sd_fdm_null, color=bs.GREEN, marker="^", ms=4.0, lw=1.3, label="SD of windowed fdM")
    ax_c.set_xlabel("SNPs per window")
    ax_c.set_ylabel("SD across windows, f = 0")
    ax_c.legend(frameon=False, loc="upper right", fontsize=7)
    ax_c.set_xlim(0, 86)

    labels = ["Random mating\nno gene flow", "Ancestral structure\nno recent gene flow", "Recent gene flow\nf = 0.25"]
    d_vals = [d_null, d_str, d_gene]
    fd_vals = [fd_null, fd_str, fd_gene]
    x = np.arange(3)
    wbar = 0.36
    ax_d.bar(x - wbar / 2.0, d_vals, width=wbar, color=bs.BLUE, label="D")
    ax_d.bar(x + wbar / 2.0, fd_vals, width=wbar, color=bs.ORANGE, label="fd")
    ax_d.axhline(0.0, color=bs.GREY_TXT, lw=0.6, ls=":")
    ax_d.set_xticks(x)
    ax_d.set_xticklabels(labels, fontsize=7)
    ax_d.set_ylabel("Mean genome-wide statistic")
    ax_d.legend(frameon=False, loc="upper left", fontsize=7)
    ymax = max(0.95, max(d_vals + fd_vals) + 0.16)
    ax_d.set_ylim(-0.08, ymax)
    for i, (dv, fv) in enumerate(zip(d_vals, fd_vals)):
        ax_d.text(i - wbar / 2.0, dv + 0.025, "%.2f" % dv, ha="center", va="bottom", fontsize=7)
        ax_d.text(i + wbar / 2.0, fv + 0.025, "%.2f" % fv, ha="center", va="bottom", fontsize=7)

    ax_a.text(-0.16, 1.06, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.16, 1.06, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_c.text(-0.16, 1.06, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_d.text(-0.16, 1.06, "d", transform=ax_d.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig12_5_d_versus_fd")
    bs.save(fig, path)
    strip_svg_date(path + ".svg")
    print("svg image tags", open(path + ".svg", encoding="utf-8").read().count("<image"))
    print("svg dc:date", "<dc:date>" in open(path + ".svg", encoding="utf-8").read())


if __name__ == "__main__":
    main()
