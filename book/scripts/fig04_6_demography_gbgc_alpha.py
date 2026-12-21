"""Figure 4.6: demography, gBGC and adaptive substitutions as confounds.

Usage: python -B fig04_6_demography_gbgc_alpha.py OUTDIR
No random numbers. This is a computed illustration, not a fit to data.

Population-genetic conventions shared with Figure 4.5:
- Diploid genic selection. A new mutation starts at frequency p = 1/(2 Ne).
- Kimura fixation probability
      u(s) = (1 - exp(-2 s)) / (1 - exp(-4 Ne s)),
  with the neutral limit u(0) = 1/(2 Ne).
- Relative substitution rate k/mu = 2 Ne u(s). When synonymous mutations
  are neutral this is omega.
- Nearly neutral window used in this chapter: |4 Ne s| < 1, i.e.
  |s| < 1/(4 Ne).
- Deleterious effects follow a gamma distribution of |s|. Figure 4.5 uses
  mean |s| = 1e-4. This figure uses a stated mean |s| = 1e-3 so that
  4 Ne |s| is order 1 at the smaller Ne values required by the exact
  count recursion below. Shape 0.25 is illustrative, not a fitted DFE.

Panel (a). Piecewise-constant demographic history, in generations:
ancestral Ne = 1,000 at equilibrium; bottleneck Ne = 200 for 1,000
generations; expansion to Ne = 2,000, followed for 4,000 generations.
Mutation rate mu = 1e-8 per site per generation, equal for the
nonsynonymous and synonymous classes.

Panel (b). Transient piN/piS from an exact expected site-frequency
spectrum under discrete Wright-Fisher sampling.
- The state is the expected number of sites at each derived allele count
  1, ..., 2 Ne - 1.
- Each generation, genic selection maps frequency x to
  x(1+s)/(1 + x s), then the count is resampled as Binomial(2 Ne, x').
- New mutations enter at count 1 at rate 2 Ne mu per site.
- An instantaneous change of Ne is a binomial resampling of the expected
  spectrum from 2 Ne_old chromosomes to 2 Ne_new chromosomes.
- The nonsynonymous class averages the expected heterozygosity over the
  gamma DFE. The synonymous class is neutral.
- Pairwise diversity is sum_k xi_k * 2 x_k (1 - x_k).
The recursion is deterministic: it tracks expectations, not replicate
populations. It has no linkage, dominance or sequencing noise.
Equilibrium piN/piS at each Ne is printed from the stationary
heterozygosity integral used in Figure 4.5.

Panel (c). GC-biased gene conversion treated as a fixation bias
mathematically analogous to selection, scaled coefficient B = 4 Ne b.
The plotted curve is the Kimura formula with s replaced by the
conversion bias b. This is the standard population-genetic analogy and
an illustration, not a fitted conversion rate. A second curve adds a
stated deleterious effect s = -1/(4 Ne), so the net coefficient is s+b.

Panel (d). Observed omega = omega_nonadaptive + omega_adaptive.
omega_nonadaptive is the DFE-averaged nearly neutral rate from the
Figure 4.5 calculation at a stated Ne and shape. Adaptive contributions
0, 0.05, 0.10 and 0.20 are added. The adaptive fraction is
alpha = omega_adaptive / omega_observed, which is not the same quantity
as omega. A lineage with efficient purifying selection can still have
the higher observed dN/dS when its adaptive contribution is larger.
"""
import math
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

MU = 1.0e-8
SHAPE = 0.25
MEAN_S = 1.0e-3
NE_ANC = 1000
NE_BOT = 200
NE_EXP = 2000
T_BOT = 1000
T_EXP = 4000
BURN = 200
N_DFE = 24
GBGC_NE = 10000
S_DEL_GBGC = -1.0 / (4.0 * GBGC_NE)
ADAPTIVE = (0.0, 0.05, 0.10, 0.20)
# Figure 4.5 conventions for the two illustrative lineages in panel (d).
MEAN_S_OMEGA = 1.0e-4
SHAPE_OMEGA = 0.40
NE_EFFICIENT = 1.0e7
NE_LESS = 1.0e5


def gamma_pdf(s, shape, mean):
    scale = mean / shape
    s = np.asarray(s, dtype=float)
    return (s ** (shape - 1.0) * np.exp(-s / scale)) / (math.gamma(shape) * scale ** shape)


def fixation_prob(s, n_e):
    s = np.asarray(s, dtype=float)
    n_e = float(n_e)
    small = np.abs(s) < 1.0e-14
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        u = (1.0 - np.exp(-2.0 * s)) / (1.0 - np.exp(-4.0 * n_e * s))
    u = np.where(small, 1.0 / (2.0 * n_e), u)
    u = np.where(np.isfinite(u), u, np.where(s > 0.0, np.maximum(2.0 * s, 0.0), 0.0))
    return u


def relative_rate(s, n_e):
    return 2.0 * float(n_e) * fixation_prob(s, n_e)


def selection_ratio(x, gamma):
    x = np.asarray(x, dtype=float)
    gamma = float(gamma)
    if abs(gamma) < 1.0e-12:
        return 1.0 - x
    if gamma < 0.0:
        a = -gamma
        return (np.exp(-a * x) - np.exp(-a)) / (-np.expm1(-a))
    return np.expm1(-gamma * (1.0 - x)) / np.expm1(-gamma)


def relative_heterozygosity_closed(gamma):
    gamma = float(gamma)
    if abs(gamma) < 1.0e-6:
        return 1.0 + gamma / 6.0 + (gamma * gamma) / 60.0
    if gamma < 0.0:
        a = -gamma
        return float(-2.0 * np.exp(-a) / (-np.expm1(-a)) + 2.0 / a)
    return float(2.0 / (-np.expm1(-gamma)) - 2.0 / gamma)


def equilibrium_pi_ratio(shape, mean, n_e, s_grid):
    pdf = gamma_pdf(s_grid, shape, mean)
    mass = float(np.trapezoid(pdf, s_grid))
    pdf = pdf / mass
    hs = np.array([relative_heterozygosity_closed(-4.0 * n_e * float(s)) for s in s_grid])
    return float(np.trapezoid(hs * pdf, s_grid)), mass


def dfe_omega(shape, mean, n_e, s_grid):
    pdf = gamma_pdf(s_grid, shape, mean)
    mass = float(np.trapezoid(pdf, s_grid))
    pdf = pdf / mass
    rates = relative_rate(-s_grid, n_e)
    return float(np.trapezoid(rates * pdf, s_grid)), mass


def dfe_nodes(shape, mean, n_nodes):
    s = np.logspace(-12, -1.0, n_nodes)
    pdf = gamma_pdf(s, shape, mean)
    raw = float(np.trapezoid(pdf, s))
    dens = pdf / raw
    weights = np.empty_like(s)
    weights[1:-1] = 0.5 * (s[2:] - s[:-2])
    weights[0] = 0.5 * (s[1] - s[0])
    weights[-1] = 0.5 * (s[-1] - s[-2])
    weights = dens * weights
    weights = weights / weights.sum()
    return s, weights, raw


def logfact_table(n):
    return np.concatenate([[0.0], np.cumsum(np.log(np.arange(1.0, n + 1)))])


def build_transition(n, s):
    """P[i-1, j-1] = Prob(count j | count i) after selection and sampling."""
    logfact = logfact_table(n)
    parents = np.arange(1, n)
    x = parents / float(n)
    if abs(s) < 1.0e-18:
        p = x
    else:
        p = x * (1.0 + s) / (1.0 + x * s)
    p = np.clip(p, 1.0e-15, 1.0 - 1.0e-15)
    k = np.arange(n + 1)
    log_c = logfact[n] - logfact[k] - logfact[n - k]
    log_pmf = (
        log_c[None, :]
        + k[None, :] * np.log(p)[:, None]
        + (n - k)[None, :] * np.log(1.0 - p)[:, None]
    )
    log_pmf -= log_pmf.max(axis=1, keepdims=True)
    pmf = np.exp(log_pmf)
    pmf /= pmf.sum(axis=1, keepdims=True)
    return pmf[:, 1:n]


def stationary_mass(n, s, mu):
    """Expected infinite-sites counts from the Sawyer-Hartl density."""
    n_e = n / 2.0
    theta = 4.0 * n_e * mu
    k = np.arange(1, n)
    x = k / float(n)
    gamma = 4.0 * n_e * s
    ratio = selection_ratio(x, gamma)
    dens = theta / (x * (1.0 - x)) * ratio
    return dens / float(n)


def pi_from_counts(mass, n):
    k = np.arange(1, n)
    x = k / float(n)
    return float(np.sum(mass * 2.0 * x * (1.0 - x)))


def resample(mass, n_from, n_to):
    if n_from == n_to:
        return mass.copy()
    logfact = logfact_table(n_to)
    k = np.arange(n_to + 1)
    log_c = logfact[n_to] - logfact[k] - logfact[n_to - k]
    out = np.zeros(n_to - 1)
    p_old = np.arange(1, n_from) / float(n_from)
    block = 256
    for start in range(0, p_old.size, block):
        pb = np.clip(p_old[start:start + block], 1.0e-15, 1.0 - 1.0e-15)
        log_pmf = (
            log_c[None, :]
            + k[None, :] * np.log(pb)[:, None]
            + (n_to - k)[None, :] * np.log(1.0 - pb)[:, None]
        )
        log_pmf -= log_pmf.max(axis=1, keepdims=True)
        pmf = np.exp(log_pmf)
        pmf /= pmf.sum(axis=1, keepdims=True)
        out += mass[start:start + block] @ pmf[:, 1:n_to]
    return out


def class_trajectory(s, mu):
    """Expected pi through burn-in, bottleneck and expansion."""
    n = 2 * NE_ANC
    mass = stationary_mass(n, s, mu)
    trans = build_transition(n, s)
    influx = 2.0 * NE_ANC * mu
    for _ in range(BURN):
        mass = mass @ trans
        mass[0] += influx
    pi = [pi_from_counts(mass, n)]

    mass = resample(mass, n, 2 * NE_BOT)
    n = 2 * NE_BOT
    trans = build_transition(n, s)
    influx = 2.0 * NE_BOT * mu
    for _ in range(T_BOT):
        mass = mass @ trans
        mass[0] += influx
        pi.append(pi_from_counts(mass, n))

    mass = resample(mass, n, 2 * NE_EXP)
    n = 2 * NE_EXP
    trans = build_transition(n, s)
    influx = 2.0 * NE_EXP * mu
    for _ in range(T_EXP):
        mass = mass @ trans
        mass[0] += influx
        pi.append(pi_from_counts(mass, n))
    return np.array(pi)


def strip_svg_date(path):
    text = open(path, encoding="utf-8").read()
    while "<dc:date>" in text:
        start = text.index("<dc:date>")
        end = text.index("</dc:date>") + len("</dc:date>")
        text = text[:start] + text[end:]
    if "<image" in text:
        raise SystemExit("SVG is not pure vector: " + path)
    if "<dc:date>" in text or "dc:date" in text:
        raise SystemExit("SVG still contains dc:date: " + path)
    open(path, "w", encoding="utf-8").write(text)


def save_deterministic(fig, path_noext):
    probs = bs.check(fig)
    print("bookstyle.check", probs)
    if probs:
        raise SystemExit("figure check failed for %s:\n  %s" % (path_noext, "\n  ".join(probs)))
    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path_noext)
    strip_svg_date(path_noext + ".svg")
    text = open(path_noext + ".svg", encoding="utf-8").read()
    print("svg image count", text.count("<image"))
    print("svg dc:date absent", "dc:date" not in text)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig04_6_demography_gbgc_alpha"

    s_dense = np.logspace(-16, -1, 12000)
    print("Figure 4.6 demographic history, generations")
    print("  ancestral Ne=%d, equilibrium before the bottleneck" % NE_ANC)
    print("  bottleneck Ne=%d for %d generations" % (NE_BOT, T_BOT))
    print("  expansion Ne=%d, followed for %d generations" % (NE_EXP, T_EXP))
    print("  mutation rate mu=%.1e per site per generation" % MU)
    print("  gamma DFE shape %.2f, mean |s|=%.1e" % (SHAPE, MEAN_S))
    print("  nearly neutral window |4 Ne s| < 1")
    print("  recursion: expected Wright-Fisher site-frequency spectrum on allele counts")

    nodes, weights, raw_nodes = dfe_nodes(SHAPE, MEAN_S, N_DFE)
    print("  demographic DFE nodes %d, node-grid raw mass %.8f" % (N_DFE, raw_nodes))
    for n_e in (NE_BOT, NE_ANC, NE_EXP):
        eq, mass = equilibrium_pi_ratio(SHAPE, MEAN_S, float(n_e), s_dense)
        print(
            "  equilibrium piN/piS at Ne=%d: %.8f; dense raw gamma mass %.8f"
            % (n_e, eq, mass)
        )

    print("Figure 4.6b computing expected spectra")
    pi_s = class_trajectory(0.0, MU)
    pi_n = np.zeros_like(pi_s)
    for s_abs, weight in zip(nodes, weights):
        pi_n += weight * class_trajectory(-float(s_abs), MU)
    ratio = pi_n / pi_s
    ratio_anc = float(ratio[0])

    def report(label, idx):
        print(
            "  %s  piN=%.8e  piS=%.8e  piN/piS=%.8f  relative_to_ancestral=%.8f"
            % (label, pi_n[idx], pi_s[idx], ratio[idx], ratio[idx] / ratio_anc)
        )

    report("before bottleneck", 0)
    for gen in (50, 200, 500, 1000):
        report("bottleneck generation %d" % gen, gen)
    for gen in (50, 200, 500, 1000, 2000, 4000):
        report("after expansion generation %d" % gen, T_BOT + gen)
    rec = ratio[T_BOT:]
    print(
        "  recovery ratio max %.8f at generation %d; end ratio %.8f"
        % (float(rec.max()), int(rec.argmax()), float(ratio[-1]))
    )
    print(
        "  bottleneck ratio start %.8f end %.8f; direction: %s"
        % (
            float(ratio[0]),
            float(ratio[T_BOT]),
            "rose" if ratio[T_BOT] > ratio[0] else "fell",
        )
    )

    print("Figure 4.6c gBGC Kimura analogy, Ne=%d" % GBGC_NE)
    print("  s replaced by conversion bias b; B = 4 Ne b")
    print("  deleterious comparison uses s=%.6e, net coefficient s+b" % S_DEL_GBGC)
    b_print = []
    for b_scaled in (0.0, 0.5, 1.0, 2.0, 4.0):
        b = b_scaled / (4.0 * GBGC_NE)
        rate_neu = float(relative_rate(b, GBGC_NE))
        rate_del = float(relative_rate(S_DEL_GBGC + b, GBGC_NE))
        u_ws = float(fixation_prob(b, GBGC_NE))
        u_sw = float(fixation_prob(-b, GBGC_NE))
        gc_frac = u_ws / (u_ws + u_sw)
        b_print.append(b_scaled)
        print(
            "  B=%.1f  b=%.6e  2Ne u neutral W>S=%.8f  2Ne u deleterious W>S=%.8f  GC substitution fraction=%.8f"
            % (b_scaled, b, rate_neu, rate_del, gc_frac)
        )

    omega_eff, mass_omega = dfe_omega(SHAPE_OMEGA, MEAN_S_OMEGA, NE_EFFICIENT, s_dense)
    omega_less, _mass2 = dfe_omega(SHAPE_OMEGA, MEAN_S_OMEGA, NE_LESS, s_dense)
    print("Figure 4.6d observed omega = omega_nonadaptive + omega_adaptive")
    print(
        "  omega grid raw gamma mass %.8f; shape %.2f; mean |s|=%.1e"
        % (mass_omega, SHAPE_OMEGA, MEAN_S_OMEGA)
    )
    print("  efficient purifying selection: Ne=%.0e  omega_nonadaptive=%.8f" % (NE_EFFICIENT, omega_eff))
    print("  less efficient purifying selection: Ne=%.0e  omega_nonadaptive=%.8f" % (NE_LESS, omega_less))
    for omega_a in ADAPTIVE:
        obs_eff = omega_eff + omega_a
        obs_less = omega_less + omega_a
        alpha_eff = omega_a / obs_eff
        alpha_less = omega_a / obs_less
        print(
            "  omega_adaptive=%.2f  efficient omega_obs=%.8f alpha=%.8f; less-efficient omega_obs=%.8f alpha=%.8f"
            % (omega_a, obs_eff, alpha_eff, obs_less, alpha_less)
        )
    # Crossing illustration: efficient lineage with the largest adaptive contribution
    # versus the less efficient lineage with no adaptive contribution.
    obs_eff_hi = omega_eff + ADAPTIVE[-1]
    obs_less_lo = omega_less + ADAPTIVE[0]
    print(
        "  efficient Ne=%.0e with omega_adaptive=%.2f has omega_obs=%.8f; less-efficient Ne=%.0e with omega_adaptive=0 has omega_obs=%.8f; difference=%.8f"
        % (NE_EFFICIENT, ADAPTIVE[-1], obs_eff_hi, NE_LESS, obs_less_lo, obs_eff_hi - obs_less_lo)
    )

    fig = plt.figure(figsize=(176 * bs.MM, 152 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.58, 0.38, 0.34])
    ax_b = fig.add_axes([0.60, 0.58, 0.36, 0.34])
    ax_c = fig.add_axes([0.09, 0.10, 0.38, 0.34])
    ax_d = fig.add_axes([0.60, 0.10, 0.36, 0.34])

    # Panel a: history. Time 0 is the start of the bottleneck.
    t_hist = np.array([-400.0, 0.0, 0.0, float(T_BOT), float(T_BOT), float(T_BOT + T_EXP)])
    n_hist = np.array([NE_ANC, NE_ANC, NE_BOT, NE_BOT, NE_EXP, NE_EXP], dtype=float)
    ax_a.plot(t_hist, n_hist, color=bs.BLUE, lw=1.5)
    ax_a.set_xlim(-400, T_BOT + T_EXP)
    ax_a.set_ylim(0, 3000)
    ax_a.set_xticks([0, 1000, 2000, 3000, 4000, 5000])
    ax_a.set_yticks([0, 200, 1000, 2000])
    ax_a.set_yticklabels(["0", "200", "1,000", "2,000"])
    ax_a.set_xlabel("Generations from start of bottleneck")
    ax_a.set_ylabel("Effective population size Ne")
    # Epoch names sit in the empty upper-left corner, clear of the step.
    ax_a.text(-340, 2680, "ancestral Ne = 1,000", fontsize=7, ha="left", va="bottom", color="#333333")
    ax_a.text(-340, 2420, "bottleneck Ne = 200", fontsize=7, ha="left", va="bottom", color="#333333")
    ax_a.text(-340, 2160, "expansion Ne = 2,000", fontsize=7, ha="left", va="bottom", color="#333333")

    # Panel b: relative piN/piS. Index 0 is the pre-bottleneck state, plotted at t=0.
    t_ratio = np.arange(0, T_BOT + T_EXP + 1)
    rel = ratio / ratio_anc
    ax_b.axvspan(0, T_BOT, color=bs.GREY_LIGHT, lw=0, zorder=0)
    ax_b.plot(t_ratio, rel, color=bs.RED, lw=1.4, label="piN/piS relative to ancestral")
    eq_bot, _ = equilibrium_pi_ratio(SHAPE, MEAN_S, float(NE_BOT), s_dense)
    eq_exp, _ = equilibrium_pi_ratio(SHAPE, MEAN_S, float(NE_EXP), s_dense)
    eq_anc, _ = equilibrium_pi_ratio(SHAPE, MEAN_S, float(NE_ANC), s_dense)
    ax_b.axhline(eq_bot / eq_anc, color=bs.ORANGE, lw=0.8, ls="--", label="bottleneck Ne equilibrium")
    ax_b.axhline(eq_exp / eq_anc, color=bs.GREEN, lw=0.8, ls=":", label="expansion Ne equilibrium")
    ax_b.set_xlim(0, T_BOT + T_EXP)
    # Headroom above the bottleneck-equilibrium line keeps the legend off the curves.
    ax_b.set_ylim(0.78, 1.62)
    ax_b.set_xticks([0, 1000, 2000, 3000, 4000, 5000])
    ax_b.set_xlabel("Generations from start of bottleneck")
    ax_b.set_ylabel("piN/piS relative to ancestral")
    ax_b.legend(loc="upper right", frameon=False, fontsize=7, handlelength=2.0)

    b_grid = np.linspace(0.0, 4.0, 161)
    b_vals = b_grid / (4.0 * GBGC_NE)
    rate_neu = relative_rate(b_vals, GBGC_NE)
    rate_del = relative_rate(S_DEL_GBGC + b_vals, GBGC_NE)
    ax_c.plot(b_grid, rate_neu, color=bs.BLUE, lw=1.4, label="neutral W to S")
    ax_c.plot(b_grid, rate_del, color=bs.ORANGE, lw=1.4, ls="--", label="deleterious W to S")
    ax_c.axhline(1.0, color=bs.GREY_TXT, lw=0.7, ls=":")
    ax_c.set_xlim(0.0, 4.0)
    ax_c.set_ylim(0.0, 4.8)
    ax_c.set_xticks([0, 1, 2, 3, 4])
    ax_c.set_xlabel("Scaled conversion bias B = 4 Ne b")
    ax_c.set_ylabel("Relative fixation 2 Ne u")
    ax_c.legend(loc="upper left", frameon=False, fontsize=7, handlelength=2.0)
    ax_c.text(0.15, 0.18, "Ne = 10,000", fontsize=7, color="#333333", ha="left")

    ax_d.plot(
        ADAPTIVE,
        [omega_eff + a for a in ADAPTIVE],
        color=bs.GREEN,
        lw=1.4,
        marker="o",
        ms=4.0,
        label="Ne = 1e7, purifying",
    )
    ax_d.plot(
        ADAPTIVE,
        [omega_less + a for a in ADAPTIVE],
        color=bs.PURPLE,
        lw=1.4,
        marker="s",
        ms=4.0,
        label="Ne = 100,000, purifying",
    )
    ax_d.set_xlim(-0.01, 0.23)
    ax_d.set_ylim(0.0, 0.78)
    ax_d.set_xticks(list(ADAPTIVE))
    ax_d.set_xlabel("Adaptive contribution omega_adaptive")
    ax_d.set_ylabel("Observed dN/dS, omega_obs")
    ax_d.legend(loc="upper left", frameon=False, fontsize=7, handlelength=2.0)

    for ax, lab in ((ax_a, "a"), (ax_b, "b"), (ax_c, "c"), (ax_d, "d")):
        ax.text(-0.18, 1.04, lab, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig04_6_demography_gbgc_alpha")
    save_deterministic(fig, path)


if __name__ == "__main__":
    main()
