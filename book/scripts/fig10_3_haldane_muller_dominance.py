"""Figure 10.3: Haldane-Muller mutation load versus dominance.

Usage: python -B fig10_3_haldane_muller_dominance.py OUTDIR
No random numbers.

Diploid locus with mutation A -> a at rate u = 1e-5 per gene copy and
fitnesses 1, 1 - h s, 1 - s. Each generation applies mutation first, then
selection:

    q_m = q + u (1 - q)
    w   = 1 - 2 (1 - q_m) q_m h s - q_m^2 s
    q'  = q_m [(1 - q_m)(1 - h s) + q_m (1 - s)] / w

The recursion is iterated from a mutation-selection guess until the
maximum absolute change in q is below 1e-15. Equilibrium frequency q-hat
is the gamete frequency after selection. Mutation load is
L = 1 - mean fitness of the post-mutation zygotes.

Load is reported as L/u, not L/(2u). With u the per-copy mutation rate,
the Haldane-Muller result for h not near 0 is L/u ≈ 2, and the completely
recessive limit is L/u ≈ 1.

Panel (a) plots L/u against dominance h for s = 0.001, 0.01, 0.1 and 1.
For h away from 0 the curves sit near 2, nearly independent of s. Near
h = 0 the load falls toward the recessive limit L/u ≈ 1.

Panel (b) plots q-hat against h for the same s values. As h leaves 0,
q-hat shifts from the recessive approximation sqrt(u/s) toward u/(h s).
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

U = 1.0e-5
S_VALUES = (0.001, 0.01, 0.1, 1.0)
H_PRINT = (0.0, 0.02, 0.1, 0.5)
TOL = 1.0e-15
MAXIT = 500000
CURVES = (
    (0.001, bs.BLUE, "-", "s = 0.001"),
    (0.010, bs.ORANGE, "--", "s = 0.01"),
    (0.100, bs.GREEN, "-.", "s = 0.1"),
    (1.000, bs.PURPLE, ":", "s = 1"),
)


def mutation_selection_step(q, u, s, h):
    q = np.asarray(q, dtype=float)
    h = np.asarray(h, dtype=float)
    q_m = q + u * (1.0 - q)
    p_m = 1.0 - q_m
    wbar = 1.0 - 2.0 * p_m * q_m * h * s - (q_m * q_m) * s
    q_next = q_m * (p_m * (1.0 - h * s) + q_m * (1.0 - s)) / wbar
    return q_next, wbar


def equilibrium_q_and_load(u, s, h, tol=TOL, maxit=MAXIT):
    """Return gametic q-hat and post-mutation load L at mutation-selection equilibrium."""
    h_arr = np.atleast_1d(np.asarray(h, dtype=float))
    s = float(s)
    q_rec = np.sqrt(u / s)
    q_add = np.where(h_arr > 0.0, u / (np.maximum(h_arr, 1.0e-16) * s), q_rec)
    q = np.minimum(np.minimum(q_add, q_rec), 0.45)
    q = np.clip(q, 0.0, 0.45)
    wbar = np.ones_like(q)
    for n_iter in range(1, maxit + 1):
        q_next, wbar = mutation_selection_step(q, u, s, h_arr)
        if np.max(np.abs(q_next - q)) < tol:
            q = q_next
            break
        q = q_next
    else:
        raise RuntimeError("equilibrium did not converge for s=%s" % s)
    # Recompute load from the converged gamete frequency.
    q_m = q + u * (1.0 - q)
    p_m = 1.0 - q_m
    load = 2.0 * p_m * q_m * h_arr * s + (q_m * q_m) * s
    if np.ndim(h) == 0:
        return float(q[0]), float(load[0]), n_iter
    return q, load, n_iter


def save_deterministic(fig, path_noext):
    probs = bs.check(fig)
    if probs:
        raise SystemExit("figure check failed for %s:\n  %s" % (path_noext, "\n  ".join(probs)))
    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path_noext)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.hashsalt"] = "fig10_3_haldane_muller_dominance"

    h_grid = np.linspace(0.0, 0.5, 501)
    print("Figure 10.3 convention: load reported as L/u, with u = %.0e per gene copy" % U)
    print("Haldane-Muller plateau L/u ≈ 2; completely recessive limit L/u ≈ 1")

    fig = plt.figure(figsize=(186 * bs.MM, 84 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.58, 0.16, 0.38, 0.72])

    print("Figure 10.3a-b equilibrium load/u and q-hat")
    for s, col, ls, lab in CURVES:
        q_hat, load, n_iter = equilibrium_q_and_load(U, s, h_grid)
        ax_a.plot(h_grid, load / U, color=col, lw=1.5, ls=ls, label=lab)
        ax_b.plot(h_grid, q_hat, color=col, lw=1.5, ls=ls, label=lab)
        print("  s=%g  iterations=%d" % (s, n_iter))
        for h in H_PRINT:
            q_h, load_h, _ = equilibrium_q_and_load(U, s, h)
            print(
                "    h=%.2f  load/u=%.4f  q-hat=%.4f  q-hat_exact=%.6e"
                % (h, load_h / U, q_h, q_h)
            )

    ax_a.axhline(2.0, color=bs.GREY_TXT, lw=0.6, ls=":")
    ax_a.axhline(1.0, color=bs.GREY_TXT, lw=0.6, ls=":")
    ax_a.set_xlim(0.0, 0.5)
    ax_a.set_ylim(0.85, 2.20)
    ax_a.set_xticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax_a.set_yticks([1.0, 1.25, 1.5, 1.75, 2.0])
    ax_a.set_xlabel(r"Dominance $h$")
    ax_a.set_ylabel(r"Equilibrium load $L/u$")
    ax_a.legend(
        frameon=False,
        loc="center right",
        bbox_to_anchor=(0.98, 0.46),
        fontsize=7,
        handlelength=2.4,
        borderaxespad=0.2,
    )
    ax_a.text(0.28, 2.06, r"$L/u \approx 2$", fontsize=7, color="#222222", ha="left", va="bottom")
    ax_a.text(0.18, 0.90, r"$L/u \approx 1$", fontsize=7, color="#222222", ha="left", va="bottom")

    ax_b.set_xlim(0.0, 0.5)
    ax_b.set_yscale("log")
    ax_b.set_ylim(5.0e-6, 0.90)
    ax_b.set_xticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax_b.set_xlabel(r"Dominance $h$")
    ax_b.set_ylabel(r"Equilibrium frequency $\hat{q}$")
    ax_b.legend(
        frameon=False,
        loc="upper right",
        bbox_to_anchor=(0.97, 0.99),
        fontsize=7,
        handlelength=2.4,
        borderaxespad=0.15,
    )
    ax_b.text(0.04, 0.20, r"near $h=0$: $\hat{q}\approx\sqrt{u/s}$", fontsize=7, color="#222222", ha="left", va="bottom")
    ax_b.text(0.24, 1.15e-3, r"larger $h$: $\hat{q}\approx u/(h s)$", fontsize=7, color="#222222", ha="left", va="center")

    ax_a.text(-0.16, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.18, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig10_3_haldane_muller_dominance")
    save_deterministic(fig, path)
    svg = path + ".svg"
    text = open(svg, encoding="utf-8").read()
    n_img = text.count("<image")
    print("svg image count", n_img)
    print("bookstyle.check", bs.check(fig))
    if n_img:
        raise SystemExit("SVG is not pure vector")
    if "<dc:date>" in text:
        raise SystemExit("SVG still contains a date")


if __name__ == "__main__":
    main()
