"""Figure 10.4: realised versus masked load under inbreeding, and purging.

Usage: python -B fig10_4_inbreeding_masked_load.py OUTDIR
No random numbers.

Equilibrium frequencies come from the same diploid mutation-selection
recursion as Figure 10.3: mutation A -> a at u = 1e-5 per gene copy,
fitnesses 1, 1 - h s, 1 - s, mutation then selection, iterated until the
maximum absolute change in q is below 1e-15. q-hat is the gamete frequency
after selection.

Under inbreeding coefficient F the genotype frequencies are
    f_AA = (1-F) p^2 + F p
    f_Aa = 2 (1-F) p q
    f_aa = (1-F) q^2 + F q
with p = 1 - q-hat. Realised load per locus is f_Aa h s + f_aa s.
Loads in panels (a) and (b) are multiplied by 5,000 loci, matching the
class size used for Figure 10.2.

Panel (a) plots realised load against F for a nearly recessive strongly
deleterious class (s = 0.5, h = 0.02) and a mildly deleterious additive
class (s = 0.002, h = 0.5). Additive load is independent of F. The
recessive class starts near the same Haldane-Muller load and rises as
homozygotes expose hidden alleles.

Panel (b) plots masked load at F = 0, defined as L(F=1) - L(F=0), against
dominance h for the same two s values. Masked load is the extra load that
complete inbreeding would expose. It falls to 0 at h = 0.5.

Panel (c) is a one-generation purging contrast. F jumps from 0 to 1 and
selection acts on the fully homozygous genotypes. The printed fraction is
the share of deleterious alleles removed: 1 for a recessive lethal
(s = 1, h = 0) and about s for a mildly deleterious additive allele
(s = 0.002, h = 0.5).
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

U = 1.0e-5
N_LOCI = 5000
TOL = 1.0e-15
MAXIT = 500000
CLASS_STRONG = ("strong, nearly recessive", 0.5, 0.02, bs.BLUE, "-")
CLASS_MILD = ("mild, additive", 0.002, 0.5, bs.ORANGE, "--")
F_PRINT = (0.0, 0.25, 0.5, 1.0)
H_PRINT = (0.0, 0.02, 0.1, 0.5)


def mutation_selection_step(q, u, s, h):
    q = np.asarray(q, dtype=float)
    h = np.asarray(h, dtype=float)
    q_m = q + u * (1.0 - q)
    p_m = 1.0 - q_m
    wbar = 1.0 - 2.0 * p_m * q_m * h * s - (q_m * q_m) * s
    q_next = q_m * (p_m * (1.0 - h * s) + q_m * (1.0 - s)) / wbar
    return q_next, wbar


def equilibrium_q(u, s, h, tol=TOL, maxit=MAXIT):
    """Return gametic q-hat at mutation-selection equilibrium."""
    h_arr = np.atleast_1d(np.asarray(h, dtype=float))
    s = float(s)
    q_rec = np.sqrt(u / s)
    q_add = np.where(h_arr > 0.0, u / (np.maximum(h_arr, 1.0e-16) * s), q_rec)
    q = np.minimum(np.minimum(q_add, q_rec), 0.45)
    q = np.clip(q, 0.0, 0.45)
    for n_iter in range(1, maxit + 1):
        q_next, _ = mutation_selection_step(q, u, s, h_arr)
        if np.max(np.abs(q_next - q)) < tol:
            q = q_next
            break
        q = q_next
    else:
        raise RuntimeError("equilibrium did not converge for s=%s" % s)
    if np.ndim(h) == 0:
        return float(q[0]), n_iter
    return q, n_iter


def realised_load_per_locus(q, s, h, F):
    q = np.asarray(q, dtype=float)
    p = 1.0 - q
    f_Aa = 2.0 * (1.0 - F) * p * q
    f_aa = (1.0 - F) * q * q + F * q
    return f_Aa * h * s + f_aa * s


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
    mpl.rcParams["svg.hashsalt"] = "fig10_4_inbreeding_masked_load"

    print("Figure 10.4 convention: load is per class of %d loci; u = %.0e per gene copy" % (N_LOCI, U))
    print("masked load at F=0 is L(F=1) - L(F=0)")

    fig = plt.figure(figsize=(186 * bs.MM, 78 * bs.MM))
    ax_a = fig.add_axes([0.07, 0.18, 0.27, 0.70])
    ax_b = fig.add_axes([0.42, 0.18, 0.27, 0.70])
    ax_c = fig.add_axes([0.78, 0.18, 0.18, 0.70])

    F_grid = np.linspace(0.0, 1.0, 401)
    print("Figure 10.4a realised load versus F")
    for lab, s, h, col, ls in (CLASS_MILD, CLASS_STRONG):
        q_hat, n_iter = equilibrium_q(U, s, h)
        load_F = N_LOCI * realised_load_per_locus(q_hat, s, h, F_grid)
        ax_a.plot(F_grid, load_F, color=col, lw=1.5, ls=ls, label=lab)
        print("  %s  s=%g h=%g  q-hat=%.6e  iterations=%d" % (lab, s, h, q_hat, n_iter))
        for F in F_PRINT:
            load_val = float(N_LOCI * realised_load_per_locus(q_hat, s, h, F))
            print("    F=%.2f  realised load=%.4f  per locus=%.6e" % (F, load_val, load_val / N_LOCI))

    ax_a.set_xlim(0.0, 1.0)
    ax_a.set_ylim(0.0, 2.70)
    ax_a.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_a.set_yticks([0.0, 0.5, 1.0, 1.5, 2.0, 2.5])
    ax_a.set_xlabel(r"Inbreeding coefficient $F$")
    ax_a.set_ylabel("Realised load (5,000 loci)")
    ax_a.legend(frameon=False, loc="upper left", fontsize=7, handlelength=2.4)

    h_grid = np.linspace(0.0, 0.5, 501)
    print("Figure 10.4b masked load at F=0 versus h")
    for lab, s, h_fixed, col, ls in (CLASS_MILD, CLASS_STRONG):
        q_hat, n_iter = equilibrium_q(U, s, h_grid)
        masked = N_LOCI * (
            realised_load_per_locus(q_hat, s, h_grid, 1.0)
            - realised_load_per_locus(q_hat, s, h_grid, 0.0)
        )
        ax_b.plot(h_grid, masked, color=col, lw=1.5, ls=ls, label="s = %g" % s)
        print("  s=%g  iterations=%d" % (s, n_iter))
        for h in H_PRINT:
            q_h, _ = equilibrium_q(U, s, h)
            masked_h = float(
                N_LOCI
                * (
                    realised_load_per_locus(q_h, s, h, 1.0)
                    - realised_load_per_locus(q_h, s, h, 0.0)
                )
            )
            print("    h=%.2f  q-hat=%.6e  masked load=%.4f" % (h, q_h, masked_h))

    ax_b.set_xlim(0.0, 0.5)
    ax_b.set_ylim(0.0, 12.5)
    ax_b.set_xticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5])
    ax_b.set_yticks([0.0, 2.5, 5.0, 7.5, 10.0, 12.5])
    ax_b.set_xlabel(r"Dominance $h$")
    ax_b.set_ylabel("Masked load (5,000 loci)")
    ax_b.legend(frameon=False, loc="upper right", fontsize=7, handlelength=2.4)

    print("Figure 10.4c one-generation purging after F jumps from 0 to 1")
    purge_cases = (
        ("recessive\nlethal", 1.0, 0.0, bs.BLUE),
        ("mild\nadditive", 0.002, 0.5, bs.ORANGE),
    )
    fractions = []
    labels = []
    colors = []
    for lab, s, h, col in purge_cases:
        q_hat, _ = equilibrium_q(U, s, h)
        # After F = 1 every copy of a is homozygous; selection then removes a share of those alleles.
        w_inbred = 1.0 - q_hat * s
        q_after = q_hat * (1.0 - s) / w_inbred
        frac = (q_hat - q_after) / q_hat
        fractions.append(frac)
        labels.append(lab)
        colors.append(col)
        print(
            "  %s  s=%g h=%g  q-hat=%.6e  q_after=%.6e  fraction removed=%.4f"
            % (lab.replace("\n", " "), s, h, q_hat, q_after, frac)
        )

    x_pos = np.arange(len(fractions))
    ax_c.scatter(x_pos, fractions, c=colors, s=28, zorder=3, edgecolors="#222222", linewidths=0.5)
    ax_c.set_xlim(-0.55, 1.55)
    ax_c.set_yscale("log")
    ax_c.set_ylim(1.0e-3, 2.0)
    ax_c.set_yticks([0.001, 0.01, 0.1, 1.0])
    ax_c.set_xticks(x_pos)
    ax_c.set_xticklabels(labels)
    ax_c.set_ylabel("Fraction of alleles removed")
    ax_c.text(0.0, 1.15, "%.4f" % fractions[0], ha="center", va="bottom", fontsize=7, color="#222222")
    ax_c.text(1.0, 0.0032, "%.4f" % fractions[1], ha="center", va="bottom", fontsize=7, color="#222222")

    ax_a.text(-0.22, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.22, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_c.text(-0.32, 1.04, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig10_4_inbreeding_masked_load")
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
