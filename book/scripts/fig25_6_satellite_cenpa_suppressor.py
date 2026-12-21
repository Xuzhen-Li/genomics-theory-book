"""Figure 25.6: satellite expansion, CENP-A occupancy, and suppressor restoration.

Usage: python -B fig25_6_satellite_cenpa_suppressor.py OUTDIR
Deterministic calculation, no random numbers.

This figure is a quantitative illustration. It is not a fit to a
published table. The only empirical numbers plotted are the mouse
minor-satellite fibre lengths already stated for this chapter:
stronger CF-1 fibres 30 +/- 13 um and weaker CHPO fibres 4.7 +/- 1.6 um
(Iwata-Otsubo et al. 2017). Those lengths are overlaid on the x-axis.
CENP-A occupancy is not taken from that paper.

Panel (a). Relative CENP-A occupancy follows the saturating model
    O(L) = L / (L + K)
with K = 8 um and L the satellite-array length in um. Occupancy rises
with array length and approaches 1.

Panel (b). If two homologues have occupancies O_D and O_d, the
illustrative transmission probability of the stronger homologue to the
egg is the occupancy share
    k = O_D / (O_D + O_d) = rho / (rho + 1)
where rho = O_D / O_d. Equal occupancy gives Mendelian k = 1/2.

Panel (c). A suppressor reduces the occupancy difference by a fraction r:
    rho_eff = 1 + (1 - r) (rho - 1)
    k(r) = rho_eff / (rho_eff + 1)
At r = 0 the drive is unchanged. At r = 1 the two homologues are equal
and k = 1/2.

Panel (d). Two satellite-change routes, both computed here.
Concerted homogenisation keeps array length fixed at 16 blocks and
raises within-array identity from I0 = 0.50 by
    I <- I + c (1 - I)
with c = 0.30 for 8 rounds, so every block ends at the same identity.
Layered expansion adds four layers of 4 blocks. The active core has
age 0 and identity 0.96; each older layer has identity
    0.96 * (0.85 ** age)
Layered expansion changes identity along the array without a drive
assay. Homogenisation equalises repeats without a drive assay.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

K_OCC = 8.0
CF1_MEAN = 30.0
CF1_SD = 13.0
CHPO_MEAN = 4.7
CHPO_SD = 1.6
RHO_PRINT = (1.0, 1.5, 2.0, 3.0, 6.0)
R_PRINT = (0.0, 0.5, 1.0)
N_BLOCKS = 16
I0 = 0.50
C_CONV = 0.30
N_ROUNDS = 8
LAYER_BLOCKS = 4
N_LAYERS = 4
I_CORE = 0.96
AGE_DECAY = 0.85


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


def occupancy(length):
    length = np.asarray(length, dtype=float)
    return length / (length + K_OCC)


def transmission(rho):
    rho = np.asarray(rho, dtype=float)
    return rho / (rho + 1.0)


def rho_after_suppressor(rho, r):
    return 1.0 + (1.0 - r) * (rho - 1.0)


def homogenise(n_rounds=N_ROUNDS):
    ident = I0
    hist = [ident]
    for _ in range(n_rounds):
        ident = ident + C_CONV * (1.0 - ident)
        hist.append(ident)
    return ident, hist


def layer_identity(age):
    return I_CORE * (AGE_DECAY ** age)


def save_figure(fig, path):
    probs = bs.check(fig)
    print("bookstyle.check", probs)
    if probs:
        raise SystemExit("figure check failed:\n  " + "\n  ".join(probs))
    fig.savefig(path + ".png", dpi=300)
    fig.savefig(path + ".svg", metadata={"Date": None})
    bs._PANELS.clear()
    print("saved", path)
    strip_svg_date(path + ".svg")
    svg = open(path + ".svg", encoding="utf-8").read()
    print("svg image tags", svg.count("<image"))
    print("svg dc:date", "dc:date" in svg)


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]
    mpl.rcParams["svg.fonttype"] = "none"
    mpl.rcParams["svg.hashsalt"] = "fig25_6_satellite_cenpa_suppressor"

    print("Figure 25.6 satellite expansion, CENP-A occupancy, and suppressor restoration")
    print("illustration only; not fitted to a published CENP-A table")
    print("panel a occupancy model O(L) = L / (L + K) with K=%.1f um" % K_OCC)
    print(
        "  published fibre lengths Iwata-Otsubo 2017: CF-1 %.1f +/- %.1f um; CHPO %.1f +/- %.1f um"
        % (CF1_MEAN, CF1_SD, CHPO_MEAN, CHPO_SD)
    )
    print("  fibre-length ratio CF-1/CHPO = %.6f" % (CF1_MEAN / CHPO_MEAN))
    for length in (CHPO_MEAN, 8.0, 16.0, CF1_MEAN, 40.0):
        print("  L=%.1f um  O=%.6f" % (length, float(occupancy(length))))
    o_chpo = float(occupancy(CHPO_MEAN))
    o_cf1 = float(occupancy(CF1_MEAN))
    print("  model occupancy ratio O(CF-1 mean)/O(CHPO mean) = %.6f" % (o_cf1 / o_chpo))
    print("  model k from that occupancy ratio = %.6f" % float(transmission(o_cf1 / o_chpo)))
    print("  CHPO SD endpoints um: %.1f to %.1f" % (CHPO_MEAN - CHPO_SD, CHPO_MEAN + CHPO_SD))
    print("  CF-1 SD endpoints um: %.1f to %.1f" % (CF1_MEAN - CF1_SD, CF1_MEAN + CF1_SD))

    print("panel b transmission k = rho / (rho + 1)")
    rho_grid = np.linspace(1.0, 6.0, 501)
    k_grid = transmission(rho_grid)
    for rho in RHO_PRINT:
        print("  rho=%.1f  k=%.6f" % (rho, float(transmission(rho))))

    print("panel c suppressor: rho_eff = 1 + (1-r)*(rho-1)")
    r_grid = np.linspace(0.0, 1.0, 501)
    rho_curves = (1.5, 2.0, 3.0)
    k_c = {}
    for rho in rho_curves:
        vals = transmission(rho_after_suppressor(rho, r_grid))
        k_c[rho] = vals
        print("  initial rho=%.1f" % rho)
        for r in R_PRINT:
            keff = float(transmission(rho_after_suppressor(rho, r)))
            print("    r=%.1f  rho_eff=%.6f  k=%.6f" % (r, rho_after_suppressor(rho, r), keff))

    ident_final, ident_hist = homogenise()
    print("panel d concerted homogenisation")
    print("  array length blocks=%d  I0=%.2f  c=%.2f  rounds=%d" % (N_BLOCKS, I0, C_CONV, N_ROUNDS))
    for n, ident in enumerate(ident_hist):
        print("  round %d  identity=%.6f" % (n, ident))
    print("  final identity=%.6f  length unchanged=%d" % (ident_final, N_BLOCKS))

    ages = []
    identities = []
    positions = np.arange(1, N_BLOCKS + 1)
    print("panel d layered expansion")
    print("  layers=%d  blocks_per_layer=%d  core identity=%.2f  decay=%.2f" % (
        N_LAYERS, LAYER_BLOCKS, I_CORE, AGE_DECAY
    ))
    # Distal older layers first; active core is the proximal youngest layer.
    for layer in range(N_LAYERS):
        age = N_LAYERS - 1 - layer
        ident = layer_identity(age)
        print(
            "  layer %d  age=%d  identity=%.6f  blocks %d-%d"
            % (layer + 1, age, ident, layer * LAYER_BLOCKS + 1, (layer + 1) * LAYER_BLOCKS)
        )
        for _ in range(LAYER_BLOCKS):
            ages.append(age)
            identities.append(ident)
    ages = np.asarray(ages)
    identities = np.asarray(identities)
    print("  layered mean identity=%.6f" % float(identities.mean()))
    print("  layered min identity=%.6f  max identity=%.6f" % (float(identities.min()), float(identities.max())))
    print("  homogenised identity at every block=%.6f" % ident_final)

    fig = plt.figure(figsize=(180 * bs.MM, 142 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.58, 0.38, 0.34])
    ax_b = fig.add_axes([0.60, 0.58, 0.36, 0.34])
    ax_c = fig.add_axes([0.10, 0.10, 0.38, 0.34])
    ax_d = fig.add_axes([0.60, 0.10, 0.36, 0.34])

    lengths = np.linspace(0.0, 50.0, 501)
    ax_a.plot(lengths, occupancy(lengths), color=bs.BLUE, lw=1.45, label="O(L) = L / (L + 8 um)")
    ax_a.errorbar(
        [CHPO_MEAN], [o_chpo], xerr=[CHPO_SD], fmt="o", ms=4.5,
        color=bs.ORANGE, ecolor=bs.ORANGE, elinewidth=0.9, capsize=2.5,
        label="CHPO 4.7 +/- 1.6 um; y = model O", zorder=4,
    )
    ax_a.errorbar(
        [CF1_MEAN], [o_cf1], xerr=[CF1_SD], fmt="s", ms=4.5,
        color=bs.RED, ecolor=bs.RED, elinewidth=0.9, capsize=2.5,
        label="CF-1 30 +/- 13 um; y = model O", zorder=4,
    )
    ax_a.set_xlim(-1.5, 52.0)
    ax_a.set_ylim(-0.03, 1.08)
    ax_a.set_xticks([0, 10, 20, 30, 40, 50])
    ax_a.set_xlabel("Satellite array length (um)")
    ax_a.set_ylabel("Relative CENP-A occupancy, model")
    ax_a.legend(
        frameon=False, loc="lower right", bbox_to_anchor=(0.99, 0.02),
        fontsize=6.5, handlelength=1.6,
    )

    ax_b.plot(rho_grid, k_grid, color=bs.BLUE, lw=1.45, label="k = rho / (rho + 1)")
    ax_b.plot(
        RHO_PRINT, [float(transmission(rho)) for rho in RHO_PRINT],
        linestyle="none", marker="o", ms=4.5, color=bs.RED, label="printed ratios",
    )
    ax_b.axhline(0.50, color="#333333", lw=0.7, ls=":", zorder=1)
    ax_b.set_xlim(0.75, 6.30)
    ax_b.set_ylim(0.46, 0.92)
    ax_b.set_xticks([1, 2, 3, 4, 5, 6])
    ax_b.set_xlabel("CENP-A occupancy ratio, rho")
    ax_b.set_ylabel("Transmission probability to the egg")
    ax_b.legend(
        frameon=False, loc="upper left", bbox_to_anchor=(0.02, 0.98),
        fontsize=7, handlelength=1.6,
    )

    cols_c = {1.5: bs.BLUE, 2.0: bs.ORANGE, 3.0: bs.GREEN}
    for rho in rho_curves:
        ax_c.plot(r_grid, k_c[rho], color=cols_c[rho], lw=1.35, label="initial rho = %.1f" % rho)
    ax_c.axhline(0.50, color="#333333", lw=0.7, ls=":", zorder=1)
    ax_c.set_xlim(-0.03, 1.03)
    ax_c.set_ylim(0.47, 0.80)
    ax_c.set_xticks([0.0, 0.25, 0.50, 0.75, 1.0])
    ax_c.set_xlabel("Suppressor fraction, r")
    ax_c.set_ylabel("Transmission probability to the egg")
    ax_c.legend(frameon=False, loc="upper right", fontsize=7, handlelength=1.6)

    ax_d.step(
        positions, np.full(N_BLOCKS, ident_final), where="mid",
        color=bs.BLUE, lw=1.45, label="homogenised identity",
    )
    ax_d.step(
        positions, identities, where="mid",
        color=bs.RED, lw=1.45, label="layered identity",
    )
    ax_d.set_xlim(0.4, 16.6)
    ax_d.set_ylim(0.28, 1.12)
    ax_d.set_xticks([1, 4, 8, 12, 16])
    ax_d.set_yticks([0.4, 0.6, 0.8, 1.0])
    ax_d.set_xlabel("Block position along the array")
    ax_d.set_ylabel("Within-array repeat identity")
    ax_d.legend(
        frameon=False, loc="lower left", bbox_to_anchor=(0.03, 0.03),
        fontsize=7, handlelength=1.6,
    )

    ax_a.text(-0.16, 1.06, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.16, 1.06, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_c.text(-0.16, 1.06, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_d.text(-0.16, 1.06, "d", transform=ax_d.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig25_6_satellite_cenpa_suppressor")
    save_figure(fig, path)


if __name__ == "__main__":
    main()
