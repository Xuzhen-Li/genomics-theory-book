"""Figure 7.4: admixture LD decay and hotspot concentration of recombination.

Usage: python -B fig07_4_admixture_ld_lorenz.py OUTDIR
No random numbers.

Panel (a) follows two-locus disequilibrium after a 50:50 mixture of two
populations with allele-frequency differences delta_A = delta_B = 0.40.
The initial disequilibrium is
    D_0 = m (1-m) delta_A delta_B = 0.04
and decays as
    D_t = (1-r)^t D_0
for recombination fractions r = 0.001, 0.01, 0.05 and 0.50. After the mix,
both loci have frequency 0.50, so r^2_t = D_t^2 / (0.5*0.5*0.5*0.5).
The curves are the deterministic two-locus recursion, not a simulation.

Panel (b) draws Lorenz curves of cumulative recombination against
cumulative sequence. The uniform curve is the diagonal. The hotspot curve
uses a deterministic chromosome of 1,000 windows: 50 hotspot windows with
rate 20 and 950 background windows with rate 1, so 50% of recombination
falls in 5% of the sequence. That concentration is a computed illustration
of the hotspot pattern, not a replot of a published map.
"""
import os
import sys

import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import bookstyle as bs

M = 0.50
DELTA = 0.40
D0 = M * (1.0 - M) * DELTA * DELTA
P_MIX = 0.50
R2_DENOM = (P_MIX * (1.0 - P_MIX)) ** 2
N_WIN = 1000
N_HOT = 50
RATE_HOT = 20.0
RATE_BG = 1.0


def r2_from_d(d):
    return (d * d) / R2_DENOM


def lorenz_from_rates(rates):
    rates = np.sort(np.asarray(rates, dtype=float))
    cum_seq = np.concatenate([[0.0], np.arange(1, rates.size + 1) / float(rates.size)])
    total = rates.sum()
    cum_rec = np.concatenate([[0.0], np.cumsum(rates) / total])
    return cum_seq, cum_rec


def gini_from_lorenz(cum_seq, cum_rec):
    return 1.0 - 2.0 * float(np.trapezoid(cum_rec, cum_seq))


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
    mpl.rcParams["svg.hashsalt"] = "fig07_4_admixture_ld_lorenz"

    t = np.arange(0, 201)
    cases = [
        (0.001, bs.BLUE, "-", "r = 0.001"),
        (0.010, bs.ORANGE, "-", "r = 0.01"),
        (0.050, bs.GREEN, "--", "r = 0.05"),
        (0.500, bs.PURPLE, ":", "r = 0.50"),
    ]

    print("Figure 7.4a admixture LD, D0=%.4f r2_0=%.4f" % (D0, r2_from_d(D0)))
    fig = plt.figure(figsize=(186 * bs.MM, 82 * bs.MM))
    ax_a = fig.add_axes([0.08, 0.16, 0.40, 0.72])
    ax_b = fig.add_axes([0.60, 0.16, 0.34, 0.72])

    for r, col, ls, lab in cases:
        d_t = D0 * (1.0 - r) ** t
        r2_t = r2_from_d(d_t)
        ax_a.plot(t, r2_t, color=col, lw=1.5, ls=ls, label=lab)
        half_d = np.log(0.5) / np.log(1.0 - r) if r < 1.0 else 0.0
        half_r2 = np.log(0.5) / (2.0 * np.log(1.0 - r)) if r < 1.0 else 0.0
        print(
            "  %s  r2(t=0)=%.4f  r2(t=10)=%.4f  r2(t=50)=%.4f  r2(t=100)=%.4f  D half-life=%.1f  r2 half-life=%.1f"
            % (lab, float(r2_t[0]), float(r2_t[10]), float(r2_t[50]), float(r2_t[100]), half_d, half_r2)
        )

    ax_a.set_xlim(0, 200)
    ax_a.set_ylim(0.0, 0.030)
    ax_a.set_xticks([0, 50, 100, 150, 200])
    ax_a.set_yticks([0.0, 0.01, 0.02, 0.03])
    ax_a.set_xlabel("Generations after admixture")
    ax_a.set_ylabel(r"Admixture $r^{2}$")
    ax_a.legend(frameon=False, loc="upper right", fontsize=7, handlelength=2.4)

    rates = np.full(N_WIN, RATE_BG)
    rates[:N_HOT] = RATE_HOT
    seq_u, rec_u = lorenz_from_rates(np.ones(N_WIN))
    seq_h, rec_h = lorenz_from_rates(rates)
    gini_u = gini_from_lorenz(seq_u, rec_u)
    gini_h = gini_from_lorenz(seq_h, rec_h)
    hot_share = (N_HOT * RATE_HOT) / (N_HOT * RATE_HOT + (N_WIN - N_HOT) * RATE_BG)
    # Sequence is sorted from low to high rate, so the hotspot block is at the right.
    rec_at_95 = float(np.interp(0.95, seq_h, rec_h))
    print("Figure 7.4b Lorenz concentration")
    print("  hotspot windows %d / %d  rate ratio %.1f" % (N_HOT, N_WIN, RATE_HOT / RATE_BG))
    print("  recombination share in hotspots %.4f" % hot_share)
    print("  recombination share in the hottest 5%% of sequence %.4f" % (1.0 - rec_at_95))
    print("  Gini uniform %.4f  Gini hotspot %.4f" % (gini_u, gini_h))

    ax_b.plot(seq_u, rec_u, color=bs.GREY_TXT, lw=1.2, ls="--", label="uniform rates")
    ax_b.plot(seq_h, rec_h, color=bs.BLUE, lw=1.6, label="hotspot landscape")
    ax_b.plot([0.95, 0.95], [0.0, rec_at_95], color=bs.ORANGE, lw=0.8, ls=":")
    ax_b.plot([0.0, 0.95], [rec_at_95, rec_at_95], color=bs.ORANGE, lw=0.8, ls=":")
    ax_b.set_xlim(0.0, 1.0)
    ax_b.set_ylim(0.0, 1.02)
    ax_b.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_b.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_b.set_xlabel("Cumulative share of sequence")
    ax_b.set_ylabel("Cumulative share of recombination")
    ax_b.legend(frameon=False, loc="upper left", fontsize=7, handlelength=2.4)
    ax_b.text(
        0.08,
        0.62,
        "hottest 5%%:\n%.0f%% of crossovers" % (100.0 * (1.0 - rec_at_95)),
        fontsize=7,
        color="#222222",
        ha="left",
        va="bottom",
    )

    ax_a.text(-0.16, 1.04, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.18, 1.04, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig07_4_admixture_ld_lorenz")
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
