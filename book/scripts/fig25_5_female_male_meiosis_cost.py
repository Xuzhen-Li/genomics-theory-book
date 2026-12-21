"""Figure 25.5: female versus male meiosis and sex-specific homozygous costs.

Usage: python -B fig25_5_female_male_meiosis_cost.py OUTDIR
Deterministic calculation, no random numbers.

A driving allele D is transmitted to a fraction k of the eggs of
heterozygous females and to half of the sperm or pollen of heterozygous
males. Drive needs the egg / polar-body asymmetry: female meiosis keeps
one of four products, whereas male meiosis keeps four functional gametes.

Recursion. Let p_f and p_m be the frequency of D in eggs and in pollen
or sperm. Random mating gives zygote frequencies
    DD = p_f p_m
    Dd = p_f (1 - p_m) + p_m (1 - p_f)
    dd = (1 - p_f) (1 - p_m)
Homozygous DD females have fertility 1 - s_f and homozygous DD males
have fertility 1 - s_m. Heterozygotes and dd pay no cost. Then
    w_f = DD (1 - s_f) + Dd + dd
    w_m = DD (1 - s_m) + Dd + dd
    p_f' = [DD (1 - s_f) + Dd k] / w_f
    p_m' = [DD (1 - s_m) + Dd / 2] / w_m
The plotted frequency is the mean (p_f + p_m) / 2.

When D is rare the DD class is negligible, so any finite recessive cost
leaves the leading growth factor equal to k + 1/2. Invasion therefore
requires k > 1/2 and is not stopped by a homozygous male cost s_m < 1.
Homozygous costs can still hold D at an internal equilibrium.

Panel (a) compares Mendelian transmission 1/2 with a driver at
k = 0.58, the within-species Mimulus ratio of Fishman and Saunders 2008.
Panel (b) iterates the recursion from frequency 0.01 at k = 0.58.
Panel (c) settles the equilibrium against s_m at fixed s_f = 0.10.
Panel (d) settles the equilibrium against k. The 32-40% band is the
observed frequency of the 58:42 driver in wild Mimulus guttatus
(Fishman and Kelly 2015). The cost values are illustrative and were
not fitted to Mimulus data. Figure 25.2 already plots a shared
homozygous cost; this figure separates female and male meiosis and
sex-specific costs.
"""
import os
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import bookstyle as bs

K_MIM = 0.58
P0 = 0.01
GENS_TRAJ = 200
GENS_EQ = 20000
SF_B_FEMALE = 0.50
SM_B_MALE = 0.40
SF_C = 0.10
SF_D = 0.10
SM_D = 0.40
BAND_LO = 0.32
BAND_HI = 0.40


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


def step(pf, pm, k, sf, sm):
    dd = pf * pm
    dh = pf * (1.0 - pm) + pm * (1.0 - pf)
    nn = (1.0 - pf) * (1.0 - pm)
    wf = dd * (1.0 - sf) + dh + nn
    wm = dd * (1.0 - sm) + dh + nn
    pf_next = (dd * (1.0 - sf) + dh * k) / wf
    pm_next = (dd * (1.0 - sm) + dh * 0.5) / wm
    return pf_next, pm_next


def mean_p(pf, pm):
    return 0.5 * (pf + pm)


def trajectory(k, sf, sm, p0=P0, gens=GENS_TRAJ):
    pf = pm = float(p0)
    hist = [mean_p(pf, pm)]
    first = None
    for g in range(1, gens + 1):
        pf, pm = step(pf, pm, k, sf, sm)
        p = mean_p(pf, pm)
        hist.append(p)
        if first is None and p > 0.5:
            first = g
    return np.asarray(hist), first, pf, pm


def settle(k, sf, sm, p0=P0, gens=GENS_EQ):
    pf = pm = float(p0)
    for _ in range(gens):
        pf, pm = step(pf, pm, k, sf, sm)
    return mean_p(pf, pm), pf, pm


def rare_growth(k, sf, sm, p=1.0e-6):
    pf, pm = step(p, p, k, sf, sm)
    return mean_p(pf, pm) / p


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
    mpl.rcParams["svg.hashsalt"] = "fig25_5_female_male_meiosis_cost"

    print("Figure 25.5 female versus male meiosis and male fitness cost")
    print("model: recessive homozygous costs; Dd and dd fitness 1")
    print("recursion: pf' = [DD*(1-sf) + Dd*k] / wf ; pm' = [DD*(1-sm) + Dd*0.5] / wm")
    print("plotted frequency = (pf + pm) / 2")
    print("k Mimulus within-species Fishman and Saunders 2008: %.2f" % K_MIM)
    print("panel a transmission probabilities")
    print("  female meiosis products=4 egg=1 polar_bodies=3")
    print("  male meiosis products=4 functional_gametes=4")
    print("  Mendelian female egg P(D)=%.2f" % 0.50)
    print("  driver female egg P(D)=k=%.2f" % K_MIM)
    print("  Mendelian male gamete P(D)=%.2f" % 0.50)
    print("  driver male gamete P(D)=%.2f" % 0.50)
    print("  drive needs egg/polar-body asymmetry: yes")

    curves_b = (
        ("no cost", 0.0, 0.0, bs.BLUE, "-"),
        ("female cost only", SF_B_FEMALE, 0.0, bs.ORANGE, "--"),
        ("male cost only", 0.0, SM_B_MALE, bs.GREEN, "-."),
        ("both sexes", SF_B_FEMALE, SM_B_MALE, bs.RED, ":"),
    )
    print("panel b trajectories k=%.2f start=%.2f" % (K_MIM, P0))
    traj = {}
    for name, sf, sm, _col, _ls in curves_b:
        hist, first, pf, pm = trajectory(K_MIM, sf, sm)
        peq, pf_eq, pm_eq = settle(K_MIM, sf, sm)
        traj[name] = hist
        first_txt = "never" if first is None else str(first)
        print(
            "  %s sf=%.2f sm=%.2f first_gen_p>0.5=%s p_gen200=%.6f peq=%.6f pf_eq=%.6f pm_eq=%.6f"
            % (name, sf, sm, first_txt, hist[GENS_TRAJ], peq, pf_eq, pm_eq)
        )

    sm_grid = np.linspace(0.0, 1.0, 501)
    print("panel c equilibrium versus male homozygous cost; sf=%.2f" % SF_C)
    eq_c = {}
    for k in (0.55, 0.58, 0.65):
        vals = []
        for sm in sm_grid:
            p, _pf, _pm = settle(k, SF_C, float(sm))
            vals.append(p)
        eq_c[k] = np.asarray(vals)
        for sm in (0.0, 0.10, 0.20, 0.40, 0.60, 0.80, 1.00):
            idx = int(round(sm * 500))
            print("  k=%.2f sm=%.2f peq=%.6f" % (k, sm, eq_c[k][idx]))
        in_band = np.where((eq_c[k] >= BAND_LO) & (eq_c[k] <= BAND_HI))[0]
        if in_band.size:
            print(
                "  k=%.2f sm range with peq in observed 0.32-0.40 band: %.3f to %.3f"
                % (k, sm_grid[in_band[0]], sm_grid[in_band[-1]])
            )
        else:
            print("  k=%.2f peq never enters 0.32-0.40 on this grid" % k)

    k_grid = np.linspace(0.50, 0.70, 401)
    curves_d = (
        ("no cost", 0.0, 0.0, bs.BLUE, "-"),
        ("sf=0.10, sm=0", SF_D, 0.0, bs.ORANGE, "--"),
        ("sf=0, sm=0.40", 0.0, SM_D, bs.GREEN, "-."),
        ("sf=0.10, sm=0.40", SF_D, SM_D, bs.RED, ":"),
    )
    print("panel d equilibrium versus k; invasion threshold")
    print("  recessive costs: rare growth factor -> k + 0.5")
    print("  invasion threshold k = 0.500000 for every finite sf and sm < 1")
    print("  minimum male homozygous cost that prevents invasion: none for sm < 1")
    for k in (0.50, 0.55, 0.58, 0.65, 0.70):
        for sm in (0.0, 0.40, 0.99):
            growth = rare_growth(k, 0.10, sm)
            print("  rare growth k=%.2f sf=0.10 sm=%.2f factor=%.6f" % (k, sm, growth))
    eq_d = {}
    for name, sf, sm, _col, _ls in curves_d:
        vals = []
        for k in k_grid:
            p, _pf, _pm = settle(float(k), sf, sm)
            vals.append(p)
        eq_d[name] = np.asarray(vals)
        print("  curve %s sf=%.2f sm=%.2f" % (name, sf, sm))
        for k in (0.50, 0.55, 0.58, 0.65, 0.70):
            idx = int(round((k - 0.50) / 0.20 * 400))
            print("    k=%.2f peq=%.6f" % (k, eq_d[name][idx]))
        above = np.where(eq_d[name] > 0.5)[0]
        if above.size:
            print("    first k on grid with peq>0.5: %.4f" % k_grid[above[0]])
        else:
            print("    peq never exceeds 0.5 on k=0.50 to 0.70")

    fig = plt.figure(figsize=(180 * bs.MM, 142 * bs.MM))
    ax_a = fig.add_axes([0.10, 0.58, 0.38, 0.34])
    ax_b = fig.add_axes([0.60, 0.58, 0.36, 0.34])
    ax_c = fig.add_axes([0.10, 0.10, 0.38, 0.34])
    ax_d = fig.add_axes([0.60, 0.10, 0.36, 0.34])

    x = np.arange(2)
    width = 0.34
    mendel = [0.50, 0.50]
    driver = [K_MIM, 0.50]
    bars_m = ax_a.bar(
        x - width / 2.0, mendel, width=width, color=bs.BLUE, label="Mendelian 1/2",
        zorder=3,
    )
    bars_d = ax_a.bar(
        x + width / 2.0, driver, width=width, color=bs.ORANGE,
        label="Driver, k = 0.58 in eggs", zorder=3,
    )
    ax_a.axhline(0.50, color="#333333", lw=0.7, ls=":", zorder=2)
    ax_a.set_xlim(-0.55, 1.55)
    ax_a.set_ylim(0.0, 1.18)
    ax_a.set_xticks(x)
    ax_a.set_xticklabels(
        ["Female egg\n1 of 4 products", "Male gametes\n4 of 4 products"],
        fontsize=7,
    )
    ax_a.set_ylabel("Transmission probability of D")
    ax_a.set_yticks([0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0])
    for rect, val in zip(list(bars_m) + list(bars_d), mendel + driver):
        ax_a.text(
            rect.get_x() + rect.get_width() / 2.0, val + 0.025, "%.2f" % val,
            ha="center", va="bottom", fontsize=7, color="#000000",
        )
    ax_a.text(
        0.00, 1.03,
        "Drive needs the egg / polar-body asymmetry",
        transform=ax_a.transAxes, ha="left", va="bottom",
        fontsize=7, color="#000000",
    )
    ax_a.legend(
        frameon=False, loc="upper right", bbox_to_anchor=(0.99, 0.98),
        fontsize=7, handlelength=1.4,
    )

    gens = np.arange(0, GENS_TRAJ + 1)
    for name, _sf, _sm, col, ls in curves_b:
        ax_b.plot(gens, traj[name], color=col, ls=ls, lw=1.35, label=name)
    ax_b.axhline(0.50, color="#333333", lw=0.7, ls=":", zorder=1)
    ax_b.set_xlim(-4.0, 208.0)
    ax_b.set_ylim(-0.02, 1.55)
    ax_b.set_xticks([0, 50, 100, 150, 200])
    ax_b.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_b.set_xlabel("Generation")
    ax_b.set_ylabel("Frequency of driving allele D")
    ax_b.legend(
        frameon=False, loc="upper left", bbox_to_anchor=(0.02, 0.98),
        ncol=2, fontsize=6.5, handlelength=1.6, columnspacing=0.9,
        borderaxespad=0.2,
    )

    ax_c.axhspan(BAND_LO, BAND_HI, color=bs.GREY_LIGHT, lw=0, zorder=0)
    cols_c = {0.55: bs.GREY_TXT, 0.58: bs.BLUE, 0.65: bs.ORANGE}
    for k in (0.55, 0.58, 0.65):
        ax_c.plot(
            sm_grid, eq_c[k], color=cols_c[k], lw=1.35,
            label="k = %.2f" % k,
        )
    ax_c.set_xlim(-0.02, 1.02)
    ax_c.set_ylim(-0.02, 1.08)
    ax_c.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_c.set_xlabel("Male homozygous cost, s_m")
    ax_c.set_ylabel("Equilibrium frequency of D")
    ax_c.text(
        0.98, 0.54, "observed 32-40%", ha="right", va="bottom",
        fontsize=6.5, color="#000000",
    )
    ax_c.legend(frameon=False, loc="upper right", fontsize=7, handlelength=1.6)

    for name, _sf, _sm, col, ls in curves_d:
        ax_d.plot(k_grid, eq_d[name], color=col, ls=ls, lw=1.35, label=name)
    ax_d.axvline(0.50, color="#333333", lw=0.7, ls=":", zorder=1)
    ax_d.axhline(0.50, color="#333333", lw=0.6, ls=":", zorder=1)
    ax_d.set_xlim(0.488, 0.712)
    ax_d.set_ylim(-0.02, 1.08)
    ax_d.set_xticks([0.50, 0.55, 0.60, 0.65, 0.70])
    ax_d.set_xlabel("Transmission to the egg, k")
    ax_d.set_ylabel("Equilibrium frequency of D")
    ax_d.legend(
        frameon=False, loc="lower right", bbox_to_anchor=(0.98, 0.02),
        fontsize=6.5, handlelength=1.6, borderaxespad=0.15,
    )

    ax_a.text(-0.16, 1.06, "a", transform=ax_a.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_b.text(-0.16, 1.06, "b", transform=ax_b.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_c.text(-0.16, 1.06, "c", transform=ax_c.transAxes, fontsize=10, fontweight="bold", va="bottom")
    ax_d.text(-0.16, 1.06, "d", transform=ax_d.transAxes, fontsize=10, fontweight="bold", va="bottom")

    path = os.path.join(out, "fig25_5_female_male_meiosis_cost")
    save_figure(fig, path)


if __name__ == "__main__":
    main()
