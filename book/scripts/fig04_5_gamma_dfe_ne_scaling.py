"""Figure 4.5: gamma DFE scaling of omega and piN/piS with Ne.

Usage: python -B fig04_5_gamma_dfe_ne_scaling.py OUTDIR
No random numbers.

Population-genetic conventions used here and in Figure 4.6:
- Diploid genic selection. A new mutation starts at frequency p = 1/(2 Ne).
- Kimura fixation probability
      u(s) = (1 - exp(-2 s)) / (1 - exp(-4 Ne s)),
  with the neutral limit u(0) = 1/(2 Ne).
- Relative substitution rate k/mu = 2 Ne u(s). When synonymous mutations
  are neutral this is the plotted omega.
- Nearly neutral window used in this chapter: |4 Ne s| < 1, i.e.
  |s| < 1/(4 Ne). The window is marked on panels (a) and (b).
- Deleterious effects are drawn from a gamma distribution of |s| with a
  fixed mean |s| = 1e-4. Shapes 0.15, 0.25 and 0.40 are illustrative,
  not fitted DFEs.
- Integrals use a dense log-spaced grid and the trapezoid rule. The
  truncated gamma density is renormalised after the raw integrated mass
  is printed.

Panel (a). Kimura relative fixation 2 Ne u versus deleterious |s| for
Ne = 1e4, 1e5 and 1e6. The effectively neutral window shifts to smaller
|s| as Ne rises.

Panel (b). Gamma densities of |s| on a log10 |s| axis, with vertical
lines at |s| = 1/(4 Ne) for Ne = 1e4 and 1e6.

Panel (c). DFE-averaged omega versus Ne. The log-log slope over
Ne = 1e4 to 1e6 is fitted and printed; it is compared with -beta and is
not assumed equal to -beta.

Panel (d). Equilibrium piN/piS versus Ne for the same DFEs.
Stationary frequency density for genic selection, scaled coefficient
gamma = 4 Ne s:
    Phi(x; gamma) = 2 / (x (1-x)) * (1 - exp(-gamma (1-x))) / (1 - exp(-gamma))
Neutral limit Phi(x; 0) = 2/x.
Pairwise heterozygosity is proportional to
    H = integral_0^1 2 x (1-x) Phi(x; gamma) dx.
The relative heterozygosity is h(s) = H(s)/H(0), so h(0) = 1.
With this density the integral reduces to
    h(gamma) = 2 * integral_0^1 R(x; gamma) dx,
    R(x; gamma) = (1 - exp(-gamma (1-x))) / (1 - exp(-gamma)),
and the closed form h = 2/(1-exp(-gamma)) - 2/gamma is used only as a
check. The reported h is the trapezoid integral on a cosine grid in
(eps, 1-eps). Then
    piN/piS = integral h(-|s|) f(|s|) d|s|
when synonymous sites are neutral and both classes have the same
mutation rate. The share of mutations with |4 Ne s| < 1 is also printed.
"""
import math
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

MEAN_S = 1.0e-4
SHAPES = (0.15, 0.25, 0.40)
SHAPE_STYLE = (
    (0.15, bs.BLUE, "shape 0.15"),
    (0.25, bs.ORANGE, "shape 0.25"),
    (0.40, bs.PURPLE, "shape 0.40"),
)
NE_FIX = ((1.0e4, bs.BLUE, "Ne = 10,000"), (1.0e5, bs.ORANGE, "Ne = 100,000"), (1.0e6, bs.GREEN, "Ne = 1e6"))
NE_PRINT = (1.0e3, 1.0e4, 1.0e5, 1.0e6, 1.0e7)
S_GRID = np.logspace(-16, -1, 12000)
X_EPS = 1.0e-8


def gamma_pdf(s, shape, mean):
    scale = mean / shape
    s = np.asarray(s, dtype=float)
    return (s ** (shape - 1.0) * np.exp(-s / scale)) / (math.gamma(shape) * scale ** shape)


def fixation_prob(s, n_e):
    """Kimura fixation probability of a new diploid mutation."""
    s = np.asarray(s, dtype=float)
    n_e = float(n_e)
    small = np.abs(s) < 1.0e-14
    two_s = 2.0 * s
    four_ns = 4.0 * n_e * s
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        u = (1.0 - np.exp(-two_s)) / (1.0 - np.exp(-four_ns))
    u = np.where(small, 1.0 / (2.0 * n_e), u)
    u = np.where(np.isfinite(u), u, np.where(s > 0.0, np.maximum(2.0 * s, 0.0), 0.0))
    return u


def relative_rate(s, n_e):
    return 2.0 * float(n_e) * fixation_prob(s, n_e)


def selection_ratio(x, gamma):
    """(1 - exp(-gamma (1-x))) / (1 - exp(-gamma)), stable for large |gamma|."""
    x = np.asarray(x, dtype=float)
    gamma = float(gamma)
    if abs(gamma) < 1.0e-12:
        return 1.0 - x
    if gamma < 0.0:
        a = -gamma
        # Exponents are <= 0 when a is large, so this does not overflow.
        return (np.exp(-a * x) - np.exp(-a)) / (-np.expm1(-a))
    return np.expm1(-gamma * (1.0 - x)) / np.expm1(-gamma)


def frequency_grid():
    t = np.linspace(0.0, 1.0, 8001)
    x = 0.5 * (1.0 - np.cos(np.pi * t))
    x = np.clip(x, X_EPS, 1.0 - X_EPS)
    return np.unique(x)


def relative_heterozygosity(gamma, x_grid):
    """h = H(s)/H(0) from the trapezoid integral of R(x; gamma)."""
    ratio = selection_ratio(x_grid, gamma)
    return float(2.0 * np.trapezoid(ratio, x_grid))


def relative_heterozygosity_many(gammas, x_grid):
    """Vectorised h(gamma) on the same frequency grid."""
    gammas = np.asarray(gammas, dtype=float)
    x = np.asarray(x_grid, dtype=float)
    out = np.empty(gammas.shape, dtype=float)
    # Neutral and weak selection: series, matching the scalar path.
    weak = np.abs(gammas) < 1.0e-12
    if np.any(weak):
        ratio = 1.0 - x
        out[weak] = float(2.0 * np.trapezoid(ratio, x))
    todo = np.where(~weak)[0]
    chunk = 250
    for start in range(0, len(todo), chunk):
        idx = todo[start:start + chunk]
        g = gammas[idx]
        # Broadcast R(x; gamma) for this chunk.
        gg = g[:, None]
        xx = x[None, :]
        ratio = np.empty((g.size, x.size), dtype=float)
        neg = g < 0.0
        pos = ~neg
        if np.any(neg):
            a = -gg[neg]
            ratio[neg] = (np.exp(-a * xx) - np.exp(-a)) / (-np.expm1(-a))
        if np.any(pos):
            gp = gg[pos]
            ratio[pos] = np.expm1(-gp * (1.0 - xx)) / np.expm1(-gp)
        # Trapezoid along frequency.
        dx = np.diff(x)
        integ = np.sum(0.5 * (ratio[:, 1:] + ratio[:, :-1]) * dx[None, :], axis=1)
        out[idx] = 2.0 * integ
    return out


def relative_heterozygosity_closed(gamma):
    """Closed form used only to check the numerical integral."""
    gamma = float(gamma)
    if abs(gamma) < 1.0e-6:
        return 1.0 + gamma / 6.0 + (gamma * gamma) / 60.0
    if gamma < 0.0:
        a = -gamma
        return float(-2.0 * np.exp(-a) / (-np.expm1(-a)) + 2.0 / a)
    return float(2.0 / (-np.expm1(-gamma)) - 2.0 / gamma)


def renormalised_pdf(shape, mean, s_grid):
    pdf = gamma_pdf(s_grid, shape, mean)
    mass = float(np.trapezoid(pdf, s_grid))
    if not np.isfinite(mass) or mass <= 0.0:
        raise SystemExit("gamma integral failed for shape %.2f" % shape)
    return pdf / mass, mass


def trap_weights_integral(y, x):
    return float(np.trapezoid(y, x))


def dfe_omega(pdf, s_grid, n_e):
    rates = relative_rate(-s_grid, n_e)
    return trap_weights_integral(rates * pdf, s_grid)


def dfe_pi_ratio(pdf, s_grid, n_e, x_grid, h_cache):
    key = float(n_e)
    cached = h_cache.get(key)
    if cached is None:
        gammas = -4.0 * key * s_grid
        cached = relative_heterozygosity_many(gammas, x_grid)
        h_cache[key] = cached
    return trap_weights_integral(cached * pdf, s_grid)


def nearly_neutral_share(pdf, s_grid, n_e):
    cutoff = 1.0 / (4.0 * float(n_e))
    if cutoff <= s_grid[0]:
        return 0.0
    if cutoff >= s_grid[-1]:
        return 1.0
    interior = s_grid < cutoff
    s_use = np.concatenate([s_grid[interior], [cutoff]])
    pdf_cut = float(np.interp(cutoff, s_grid, pdf))
    pdf_use = np.concatenate([pdf[interior], [pdf_cut]])
    return trap_weights_integral(pdf_use, s_use)


def loglog_slope(n_e, values):
    coeff = np.polyfit(np.log(n_e), np.log(values), 1)
    return float(coeff[0])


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
    mpl.rcParams["svg.hashsalt"] = "fig04_5_gamma_dfe_ne_scaling"

    x_grid = frequency_grid()
    # Check the numerical heterozygosity against the closed form.
    print("Figure 4.5 heterozygosity integral check, x in (%.1e, %.1e)" % (X_EPS, 1.0 - X_EPS))
    for gamma in (0.0, -0.1, -1.0, -4.0, -10.0, 1.0):
        h_num = relative_heterozygosity(gamma, x_grid)
        h_cls = relative_heterozygosity_closed(gamma)
        print("  gamma=%+.1f  h_num=%.8f  h_closed=%.8f  absdiff=%.3e" % (gamma, h_num, h_cls, abs(h_num - h_cls)))
        if abs(h_num - h_cls) > 5.0e-5:
            raise SystemExit("heterozygosity integral disagrees with closed form")

    pdfs = {}
    print("Figure 4.5 gamma DFE, mean |s| = %.1e" % MEAN_S)
    print("nearly neutral window |4 Ne s| < 1, i.e. |s| < 1/(4 Ne)")
    for shape, _col, _lab in SHAPE_STYLE:
        pdf, mass = renormalised_pdf(shape, MEAN_S, S_GRID)
        pdfs[shape] = pdf
        print("  shape %.2f raw integrated mass %.8f" % (shape, mass))

    fig = plt.figure(figsize=(176 * bs.MM, 152 * bs.MM))
    ax_a = fig.add_axes([0.09, 0.58, 0.38, 0.34])
    ax_b = fig.add_axes([0.60, 0.58, 0.36, 0.34])
    ax_c = fig.add_axes([0.09, 0.10, 0.38, 0.34])
    ax_d = fig.add_axes([0.60, 0.10, 0.36, 0.34])

    s_plot = np.logspace(-8, -2.2, 500)
    print("Figure 4.5a relative fixation 2 Ne u on the deleterious side")
    for n_e, col, lab in NE_FIX:
        rate = relative_rate(-s_plot, n_e)
        rate = np.where(rate > 0.0, rate, np.nan)
        ax_a.plot(s_plot, rate, color=col, lw=1.4, label=lab)
        boundary = 1.0 / (4.0 * n_e)
        ax_a.axvline(boundary, color=col, lw=0.7, ls=":", zorder=1)
        print(
            "  Ne=%.0e  window |s|<%.6e  2Ne u at |s|=1e-6: %.6e  at window: %.6f"
            % (
                n_e,
                boundary,
                float(relative_rate(-1.0e-6, n_e)),
                float(relative_rate(-boundary, n_e)),
            )
        )
    ax_a.set_xscale("log")
    ax_a.set_yscale("log")
    ax_a.set_xlim(1.0e-8, 3.0e-3)
    # Headroom above the neutral plateau keeps the legend off every curve.
    ax_a.set_ylim(1.0e-4, 8.0)
    ax_a.set_xticks([1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3])
    ax_a.set_xticklabels(["1e-8", "1e-7", "1e-6", "1e-5", "1e-4", "1e-3"])
    ax_a.set_yticks([1e-4, 1e-3, 1e-2, 1e-1, 1])
    ax_a.set_yticklabels(["0.0001", "0.001", "0.01", "0.1", "1"])
    ax_a.minorticks_off()
    ax_a.set_xlabel("Deleterious effect |s|")
    ax_a.set_ylabel("Relative fixation 2 Ne u")
    ax_a.legend(loc="upper right", frameon=False, fontsize=7, handlelength=2.0)
    # Above the panel, clear of every dotted Ne boundary and every curve.
    ax_a.text(
        0.0,
        1.02,
        "dotted: |s| = 1/(4 Ne)",
        transform=ax_a.transAxes,
        fontsize=7,
        color="#333333",
        ha="left",
        va="bottom",
    )

    print("Figure 4.5b gamma density boundaries")
    for shape, col, lab in SHAPE_STYLE:
        dens_log = pdfs[shape] * S_GRID * np.log(10.0)
        ax_b.plot(S_GRID, dens_log, color=col, lw=1.4, label=lab)
        print("  shape %.2f peak density on log10 |s| = %.6f" % (shape, float(np.max(dens_log))))
    for n_e, ls, lab in ((1.0e4, "--", "Ne = 10,000"), (1.0e6, ":", "Ne = 1e6")):
        boundary = 1.0 / (4.0 * n_e)
        ax_b.axvline(boundary, color="#333333", lw=0.8, ls=ls)
        print("  boundary |s|=1/(4Ne) at Ne=%.0e: %.6e" % (n_e, boundary))
    ax_b.plot([], [], color="#333333", lw=0.8, ls="--", label="Ne = 10,000 window")
    ax_b.plot([], [], color="#333333", lw=0.8, ls=":", label="Ne = 1e6 window")
    ax_b.set_xscale("log")
    ax_b.set_xlim(1.0e-8, 1.0e-2)
    ax_b.set_ylim(0.0, 0.78)
    ax_b.set_xticks([1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2])
    ax_b.set_xticklabels(["1e-8", "1e-7", "1e-6", "1e-5", "1e-4", "1e-3", "1e-2"])
    ax_b.set_yticks([0.0, 0.2, 0.4, 0.6])
    ax_b.minorticks_off()
    ax_b.set_xlabel("Deleterious effect |s|")
    ax_b.set_ylabel("Density on log10 |s|")
    # Upper right, with the handles starting right of the dashed Ne = 10,000 line.
    ax_b.legend(loc="upper right", bbox_to_anchor=(1.045, 1.0), frameon=False,
                fontsize=7, handlelength=1.2, handletextpad=0.5, borderaxespad=0.3)

    ne_curve = np.logspace(3, 7, 81)
    ne_fit = np.logspace(4, 6, 41)
    h_cache = {}
    print("Figure 4.5c DFE-averaged omega = mean of 2 Ne u")
    print("Figure 4.5d equilibrium piN/piS and nearly neutral share")
    for shape, col, lab in SHAPE_STYLE:
        pdf = pdfs[shape]
        omega_curve = np.array([dfe_omega(pdf, S_GRID, n_e) for n_e in ne_curve])
        pi_curve = np.array([dfe_pi_ratio(pdf, S_GRID, n_e, x_grid, h_cache) for n_e in ne_curve])
        ax_c.plot(ne_curve, omega_curve, color=col, lw=1.4, label=lab)
        ax_d.plot(ne_curve, pi_curve, color=col, lw=1.4, label=lab)
        for n_e in NE_PRINT:
            omega = dfe_omega(pdf, S_GRID, n_e)
            pi_ratio = dfe_pi_ratio(pdf, S_GRID, n_e, x_grid, h_cache)
            share = nearly_neutral_share(pdf, S_GRID, n_e)
            print(
                "  shape %.2f Ne=%.0e  omega=%.8f  piN/piS=%.8f  share_|4Ne s|<1=%.8f"
                % (shape, n_e, omega, pi_ratio, share)
            )
        omega_fit = np.array([dfe_omega(pdf, S_GRID, n_e) for n_e in ne_fit])
        pi_fit = np.array([dfe_pi_ratio(pdf, S_GRID, n_e, x_grid, h_cache) for n_e in ne_fit])
        slope_omega = loglog_slope(ne_fit, omega_fit)
        slope_pi = loglog_slope(ne_fit, pi_fit)
        print(
            "  shape %.2f log-log slope omega vs Ne over 1e4-1e6 = %.6f; -beta = %.6f; slope minus (-beta) = %.6f"
            % (shape, slope_omega, -shape, slope_omega - (-shape))
        )
        print(
            "  shape %.2f log-log slope piN/piS vs Ne over 1e4-1e6 = %.6f"
            % (shape, slope_pi)
        )

    ax_c.set_xscale("log")
    ax_c.set_yscale("log")
    ax_c.set_xlim(1.0e3, 1.0e7)
    ax_c.set_ylim(0.02, 1.2)
    ax_c.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7])
    ax_c.set_xticklabels(["1,000", "10,000", "100,000", "1e6", "1e7"])
    ax_c.set_yticks([0.03, 0.1, 0.3, 1.0])
    ax_c.set_yticklabels(["0.03", "0.1", "0.3", "1"])
    ax_c.minorticks_off()
    ax_c.set_xlabel("Effective population size Ne")
    ax_c.set_ylabel("DFE-averaged omega")
    ax_c.legend(loc="lower left", frameon=False, fontsize=7, handlelength=2.0)

    ax_d.set_xscale("log")
    ax_d.set_yscale("log")
    ax_d.set_xlim(1.0e3, 1.0e7)
    ax_d.set_ylim(0.03, 1.3)
    ax_d.set_xticks([1e3, 1e4, 1e5, 1e6, 1e7])
    ax_d.set_xticklabels(["1,000", "10,000", "100,000", "1e6", "1e7"])
    ax_d.set_yticks([0.03, 0.1, 0.3, 1.0])
    ax_d.set_yticklabels(["0.03", "0.1", "0.3", "1"])
    ax_d.minorticks_off()
    ax_d.set_xlabel("Effective population size Ne")
    ax_d.set_ylabel("Equilibrium piN/piS")
    ax_d.legend(loc="lower left", frameon=False, fontsize=7, handlelength=2.0)

    for ax, lab in ((ax_a, "a"), (ax_b, "b"), (ax_c, "c"), (ax_d, "d")):
        ax.text(-0.18, 1.04, lab, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig04_5_gamma_dfe_ne_scaling")
    save_deterministic(fig, path)


if __name__ == "__main__":
    main()
