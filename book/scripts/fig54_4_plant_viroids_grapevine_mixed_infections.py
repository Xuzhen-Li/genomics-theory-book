# FILE: fig54_4_plant_viroids_grapevine_mixed_infections.py
"""Figure 54.4: Plant viruses, viroids and mixed infections in clonally propagated Vitis.

Quantitative summary diagram grounded strictly in Chapter 54 values and cited
literature (refs. 17, 42, 60, 94, 101, 102, 103, 104, 105, 106, 107). Not raw
empirical data.
"""

import argparse
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from matplotlib import font_manager

MM = 1.0 / 25.4

# House palette (Nature-like, WCAG >= 4.5:1 verified text tones)
BLUE = "#1F72AE"
BLUE_TXT = "#165585"
BLUE_BG = "#DEE4F0"

ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
ORANGE_BG = "#FDF3E7"

GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
GREEN_BG = "#EDF8F4"

RED = "#CC312C"
RED_TXT = "#A1201C"
RED_BG = "#F6DEDE"

PURPLE = "#595594"
PURPLE_TXT = "#454178"
PURPLE_BG = "#EEEBF7"

DARK_TXT = "#1F1F1F"
GREY_TXT = "#595959"
GREY_BAND = "#BFBFBF"
GREY_BG = "#F2F2F2"
WHITE = "#FFFFFF"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _configure_style():
    plt.rcParams["font.family"] = ["Liberation Sans", "DejaVu Sans"]
    plt.rcParams["font.size"] = 7.0
    plt.rcParams["axes.titlesize"] = 8.0
    plt.rcParams["axes.labelsize"] = 8.0
    plt.rcParams["xtick.labelsize"] = 7.0
    plt.rcParams["ytick.labelsize"] = 7.0
    plt.rcParams["legend.fontsize"] = 6.5
    plt.rcParams["axes.linewidth"] = 0.5
    plt.rcParams["axes.grid"] = False
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["savefig.dpi"] = 300
    available = set(f.name for f in font_manager.fontManager.ttflist)
    if "Liberation Sans" in available:
        plt.rcParams["mathtext.fontset"] = "custom"
        plt.rcParams["mathtext.rm"] = "Liberation Sans"
        plt.rcParams["mathtext.it"] = "Liberation Sans:italic"
        plt.rcParams["mathtext.bf"] = "Liberation Sans:bold"
    else:
        plt.rcParams["mathtext.fontset"] = "dejavusans"


def _rel_luminance(rgb):
    r_c, g_c, b_c = rgb
    lin = []
    for ch in (r_c, g_c, b_c):
        if ch <= 0.03928:
            lin.append(ch / 12.92)
        else:
            lin.append(((ch + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = lin
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _blend_over(fg_rgba, bg_rgb):
    fr, fg, fb, fa = fg_rgba
    br, bg, bb = bg_rgb
    return (
        fr * fa + br * (1.0 - fa),
        fg * fa + bg * (1.0 - fa),
        fb * fa + bb * (1.0 - fa),
    )


def _contrast_ratio(fg_rgb, bg_rgb):
    l1 = _rel_luminance(fg_rgb)
    l2 = _rel_luminance(bg_rgb)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _estimate_bg_rgb(txt, bbox, renderer):
    bg = (1.0, 1.0, 1.0)
    ax = txt.axes
    if ax is not None:
        cx = 0.5 * (bbox.x0 + bbox.x1)
        cy = 0.5 * (bbox.y0 + bbox.y1)
        patches_sorted = sorted(ax.patches, key=lambda p: p.get_zorder())
        for patch in patches_sorted:
            if not patch.get_visible():
                continue
            if isinstance(patch, mpatches.FancyArrowPatch):
                continue
            if not patch.get_fill():
                continue
            fc = patch.get_facecolor()
            _, _, _, fa = fc
            if fa <= 0.01:
                continue
            pb = patch.get_window_extent(renderer=renderer)
            if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
                bg = _blend_over(fc, bg)
    bp = txt.get_bbox_patch()
    if bp is not None and bp.get_visible():
        fc = bp.get_facecolor()
        _, _, _, fa = fc
        if fa > 0.01:
            bg = _blend_over(fc, bg)
    return bg


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fx0, fy0, fx1, fy1 = fig.bbox.extents

    seen = set()
    entries = []

    def _add_text(txt, is_internal=False):
        tid = id(txt)
        if tid in seen:
            return
        seen.add(tid)
        if not txt.get_visible():
            return
        content = txt.get_text().strip()
        if not content:
            return
        bbox = txt.get_window_extent(renderer=renderer)
        if bbox.width <= 0.0 or bbox.height <= 0.0:
            return
        entries.append((txt, bbox, is_internal))

    for txt in fig.texts:
        _add_text(txt, is_internal=False)

    for ax in fig.axes:
        for txt in ax.texts:
            _add_text(txt, is_internal=bool(ax.axison))
        for txt in (ax.title, ax._left_title, ax._right_title, ax.xaxis.label, ax.yaxis.label):
            _add_text(txt, is_internal=False)
        if ax.axison:
            for tick in ax.xaxis.get_major_ticks():
                if tick.label1.get_visible():
                    _add_text(tick.label1, is_internal=False)
            for tick in ax.yaxis.get_major_ticks():
                if tick.label1.get_visible():
                    _add_text(tick.label1, is_internal=False)
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for txt in leg.get_texts():
                _add_text(txt, is_internal=False)
            _add_text(leg.get_title(), is_internal=False)

    errors = []
    for txt, bbox, is_internal in entries:
        label = txt.get_text().replace("\n", " / ")
        fs = txt.get_fontsize()
        if fs < 6.0:
            errors.append(f"Font size {fs:.2f} pt < 6.0 pt: {label!r}")

        bg_rgb = _estimate_bg_rgb(txt, bbox, renderer)
        fg_rgba = mcolors.to_rgba(txt.get_color(), alpha=txt.get_alpha())
        fg_rgb = _blend_over(fg_rgba, bg_rgb)
        cr = _contrast_ratio(fg_rgb, bg_rgb)
        if cr < 4.5:
            errors.append(f"WCAG contrast {cr:.2f} < 4.5: {label!r}")

        bx0, by0, bx1, by1 = bbox.extents
        if bx0 < fx0 + 2.0 or by0 < fy0 + 2.0 or bx1 > fx1 - 2.0 or by1 > fy1 - 2.0:
            errors.append(f"Text near/outside figure bounds: {label!r}")

        if is_internal and txt.axes is not None:
            ax0, ay0, ax1, ay1 = txt.axes.get_window_extent(renderer=renderer).extents
            if bx0 < ax0 + 1.0 or by0 < ay0 + 1.0 or bx1 > ax1 - 1.0 or by1 > ay1 - 1.0:
                errors.append(f"Internal annotation crosses axes frame: {label!r}")

    n_items = len(entries)
    for i in range(n_items):
        t1, b1, _ = entries[i]
        for j in range(i + 1, n_items):
            t2, b2, _ = entries[j]
            ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
            oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ox > 0.0 and oy > 0.0:
                s1 = t1.get_text().replace("\n", " / ")
                s2 = t2.get_text().replace("\n", " / ")
                errors.append(f"Text overlap ({ox:.1f}x{oy:.1f} px): {s1!r} vs {s2!r}")

    if errors:
        raise RuntimeError("check_and_save failed:\n" + "\n".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def _rounded_box(ax, x, y, w, h, fc, ec, lw=0.75, pad=1.0, zorder=2):
    box = mpatches.FancyBboxPatch(
        (x + pad, y + pad),
        w - 2.0 * pad,
        h - 2.0 * pad,
        boxstyle=f"round,pad={pad},rounding_size=2.0",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(box)
    return box


def build_figure(out_dir):
    _configure_style()
    fig = plt.figure(figsize=(160 * MM, 88 * MM), dpi=300)

    # Panel headers
    fig.text(0.015, 0.935, "a", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=DARK_TXT)
    fig.text(
        0.040,
        0.935,
        "Plant virus and viroid genome contrast",
        fontsize=7.9,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=DARK_TXT,
    )

    fig.text(0.515, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=DARK_TXT)
    fig.text(
        0.540,
        0.935,
        r"Mixed infections in clonally propagated $\mathit{Vitis}$",
        fontsize=7.9,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=DARK_TXT,
    )

    # =========================================================================
    # PANEL (a) top: Quantitative protein-encoding gene contrast (symlog scale)
    # =========================================================================
    ax_a1 = fig.add_axes((0.155, 0.455, 0.335, 0.435))
    ax_a1.spines["top"].set_visible(False)
    ax_a1.spines["right"].set_visible(False)
    ax_a1.set_xscale("symlog", linthresh=1.0, linscale=0.55)

    y_viroid = 3.0
    y_plant = 2.0
    y_pbcv = 1.0
    y_phyco = 0.0
    bh = 0.48

    # Viroids: 0 protein-encoding genes, ~250-400 nt (ref. 94)
    ax_a1.scatter((0.0,), (y_viroid,), s=22, facecolor=WHITE, edgecolor=RED_TXT, linewidth=1.15, clip_on=False, zorder=5)
    ax_a1.text(
        0.55,
        y_viroid,
        "0 coding (~250-400 nt RNA) " + _cite(94),
        fontsize=6.0,
        ha="left",
        va="center",
        color=RED_TXT,
        zorder=4,
    )

    # Higher-plant viruses: 4-10 protein-encoding genes (ref. 60)
    ax_a1.barh(y_plant, 6.0, left=4.0, height=bh, color=ORANGE, edgecolor=ORANGE_TXT, linewidth=0.65, zorder=3)
    ax_a1.plot((4.0, 4.0), (y_plant - 0.28, y_plant + 0.28), color=ORANGE_TXT, linewidth=1.0, zorder=4)
    ax_a1.plot((10.0, 10.0), (y_plant - 0.28, y_plant + 0.28), color=ORANGE_TXT, linewidth=1.0, zorder=4)
    ax_a1.text(
        14.0,
        y_plant,
        "4-10 genes " + _cite(60),
        fontsize=6.1,
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=4,
    )

    # Chlorovirus PBCV-1: >400 protein-encoding genes & 11 tRNAs (ref. 60)
    ax_a1.barh(y_pbcv, 400.0, left=0.0, height=bh, color=BLUE, edgecolor=BLUE_TXT, linewidth=0.65, zorder=3)
    ax_a1.text(
        1.5,
        y_pbcv,
        ">400 genes, 11 tRNAs " + _cite(60),
        fontsize=6.0,
        ha="left",
        va="center",
        color=WHITE,
        fontweight="bold",
        zorder=5,
    )

    # Algal phycodnaviruses: up to 600 protein-encoding genes (ref. 60)
    ax_a1.barh(y_phyco, 600.0, left=0.0, height=bh, color=PURPLE, edgecolor=PURPLE_TXT, linewidth=0.65, zorder=3)
    ax_a1.text(
        1.5,
        y_phyco,
        "Up to 600 genes " + _cite(60),
        fontsize=6.0,
        ha="left",
        va="center",
        color=WHITE,
        fontweight="bold",
        zorder=5,
    )

    ax_a1.set_xlim(0.0, 1100.0)
    ax_a1.set_ylim(-0.55, 3.55)
    ax_a1.spines["bottom"].set_bounds(0.0, 1000.0)
    ax_a1.set_xticks((0, 1, 10, 100, 1000))
    ax_a1.set_xticklabels(("0", "1", "10", "100", "1,000"))
    ax_a1.set_yticks((y_phyco, y_pbcv, y_plant, y_viroid))
    ax_a1.set_yticklabels(
        (
            "Algal\nphycodnaviruses",
            "Chlorovirus\nPBCV-1",
            "Higher-plant\nviruses",
            "Viroids",
        )
    )
    ax_a1.set_xlabel("Protein-encoding genes (symlog scale)", fontsize=7.3, labelpad=3.5, color=DARK_TXT)
    ax_a1.tick_params(axis="both", which="major", length=3.0, width=0.5, colors=DARK_TXT)
    ax_a1.tick_params(axis="x", which="minor", length=0.0)

    # =========================================================================
    # PANEL (a) bottom: Viroid replication & mutation biology (refs. 17, 42, 94)
    # =========================================================================
    ax_a2 = fig.add_axes((0.02, 0.03, 0.47, 0.315))
    ax_a2.set_xlim(0.0, 100.0)
    ax_a2.set_ylim(0.0, 100.0)
    ax_a2.axis("off")

    _rounded_box(ax_a2, 1.0, 2.0, 98.0, 96.0, fc="#FAFBFD", ec=GREY_BAND, lw=0.7, pad=1.2, zorder=1)
    ax_a2.text(
        4.0,
        87.0,
        "Viroid replication sites and mutation rate " + _cite(17, 42, 94),
        fontsize=6.6,
        fontweight="bold",
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=3,
    )

    _rounded_box(ax_a2, 3.5, 36.0, 44.5, 41.0, fc=BLUE_BG, ec=BLUE, lw=0.75, pad=0.9, zorder=2)
    ax_a2.text(25.75, 67.0, r"$\mathit{Pospiviroidae}$ " + _cite(17), fontsize=6.2, fontweight="bold", ha="center", va="center", color=BLUE_TXT, zorder=3)
    ax_a2.text(
        25.75,
        48.5,
        "Nuclear replication;\ncircular non-coding RNA",
        fontsize=6.0,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    _rounded_box(ax_a2, 52.0, 36.0, 44.5, 41.0, fc=GREEN_BG, ec=GREEN, lw=0.75, pad=0.9, zorder=2)
    ax_a2.text(74.25, 67.0, r"$\mathit{Avsunviroidae}$ " + _cite(17), fontsize=6.2, fontweight="bold", ha="center", va="center", color=GREEN_TXT, zorder=3)
    ax_a2.text(
        74.25,
        48.5,
        "Chloroplast replication;\nhammerhead ribozymes",
        fontsize=6.0,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    _rounded_box(ax_a2, 3.5, 7.0, 93.0, 23.0, fc=RED_BG, ec=RED, lw=0.65, pad=0.8, zorder=2)
    ax_a2.text(
        50.0,
        18.5,
        r"$\mathit{Chrysanthemum\ chlorotic\ mottle\ viroid}$: 1/400 per site " + _cite(42),
        fontsize=6.0,
        ha="center",
        va="center",
        color=RED_TXT,
        zorder=3,
    )

    # =========================================================================
    # PANEL (b): Mixed viral infections in clonally propagated Vitis
    # =========================================================================
    ax_b = fig.add_axes((0.515, 0.03, 0.465, 0.88))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    # Top context banner (refs. 101, 107)
    _rounded_box(ax_b, 1.0, 86.5, 98.0, 12.5, fc=GREY_BG, ec=GREY_BAND, lw=0.65, pad=0.8, zorder=1)
    ax_b.text(
        50.0,
        92.8,
        r"$\mathit{Vitis}$ & $\mathit{Prunus}$ screening: lab assays + indexing "
        + _cite(107)
        + "\nDivergent closterovirus GLRaVs drive leafroll disease "
        + _cite(101),
        fontsize=6.0,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    bar_x0 = 3.5
    bar_w = 24.5
    txt_x = 33.0

    # Card 1: GRBaV in US vines (refs. 102, 104)
    _rounded_box(ax_b, 1.0, 65.5, 98.0, 19.0, fc=RED_BG, ec=RED, lw=0.75, pad=0.9, zorder=1)
    ax_b.text(
        3.5,
        80.6,
        r"$\mathit{Grapevine\ red\ blotch}$-$\mathit{associated\ virus}$ (GRBaV) " + _cite(102, 104),
        fontsize=6.0,
        fontweight="bold",
        ha="left",
        va="center",
        color=RED_TXT,
        zorder=3,
    )
    ax_b.add_patch(mpatches.Rectangle((bar_x0, 71.2), bar_w, 4.3, facecolor=WHITE, edgecolor=RED, linewidth=0.6, zorder=2))
    ax_b.add_patch(mpatches.Rectangle((bar_x0, 71.2), bar_w * (42.0 / 113.0), 4.3, facecolor=RED, edgecolor="none", zorder=3))
    ax_b.text(bar_x0 + 0.5 * bar_w, 68.0, "42 / 113 vines", fontsize=6.0, fontweight="bold", ha="center", va="center", color=RED_TXT, zorder=3)
    ax_b.text(
        txt_x,
        72.0,
        r"Putative $\mathit{Geminiviridae}$; no vector " + _cite(102) + "\nUS CA 2008; 2 clades, clade 1 recomb. " + _cite(104),
        fontsize=6.0,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.20,
        zorder=3,
    )

    # Card 2: Declining Syrah virome (ref. 106)
    _rounded_box(ax_b, 1.0, 44.5, 98.0, 19.0, fc=BLUE_BG, ec=BLUE, lw=0.75, pad=0.9, zorder=1)
    ax_b.text(3.5, 59.6, "Declining Syrah mixed infection " + _cite(106), fontsize=6.1, fontweight="bold", ha="left", va="center", color=BLUE_TXT, zorder=3)
    ax_b.add_patch(mpatches.Rectangle((bar_x0, 50.2), bar_w, 4.3, facecolor=WHITE, edgecolor=BLUE, linewidth=0.6, zorder=2))
    for dec_idx in range(4):
        seg_x = bar_x0 + dec_idx * (bar_w / 4.0)
        alpha_v = 0.28 + 0.22 * dec_idx
        ax_b.add_patch(mpatches.Rectangle((seg_x, 50.2), bar_w / 4.0, 4.3, facecolor=BLUE, edgecolor=WHITE, linewidth=0.4, alpha=alpha_v, zorder=3))
    ax_b.text(bar_x0 + 0.5 * bar_w, 47.0, r"~10$^4$-fold span", fontsize=6.0, fontweight="bold", ha="center", va="center", color=BLUE_TXT, zorder=3)
    ax_b.text(
        txt_x,
        51.0,
        "7 RNA viral genomes (~10,000-fold);\nnovel marafivirus (also leafhoppers)",
        fontsize=6.0,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.20,
        zorder=3,
    )

    # Card 3: 44 pooled South African vines (ref. 105)
    _rounded_box(ax_b, 1.0, 23.5, 98.0, 19.0, fc=PURPLE_BG, ec=PURPLE, lw=0.75, pad=0.9, zorder=1)
    ax_b.text(3.5, 38.6, "44 pooled South African vines " + _cite(105), fontsize=6.1, fontweight="bold", ha="left", va="center", color=PURPLE_TXT, zorder=3)
    ax_b.add_patch(mpatches.Rectangle((bar_x0, 29.2), bar_w, 4.3, facecolor=WHITE, edgecolor=PURPLE, linewidth=0.6, zorder=2))
    ax_b.add_patch(mpatches.Rectangle((bar_x0, 29.2), bar_w * 0.59, 4.3, facecolor=PURPLE, edgecolor="none", zorder=3))
    ax_b.text(bar_x0 + 0.5 * bar_w, 26.0, "GLRaV-3: 59%", fontsize=6.0, fontweight="bold", ha="center", va="center", color=PURPLE_TXT, zorder=3)
    ax_b.text(
        txt_x,
        30.0,
        "4 viral pathogens plus mycoviruses;\nGLRaV-3 accounts for 59% of reads",
        fontsize=6.0,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.20,
        zorder=3,
    )

    # Card 4: 11 Tannat berry libraries (ref. 103)
    _rounded_box(ax_b, 1.0, 1.5, 98.0, 20.0, fc=GREEN_BG, ec=GREEN, lw=0.75, pad=0.9, zorder=1)
    ax_b.text(3.5, 17.6, "11 Tannat berry libraries " + _cite(103), fontsize=6.1, fontweight="bold", ha="left", va="center", color=GREEN_TXT, zorder=3)
    ax_b.add_patch(mpatches.Rectangle((bar_x0, 11.4), bar_w, 2.4, facecolor=WHITE, edgecolor=GREEN, linewidth=0.5, zorder=2))
    ax_b.add_patch(mpatches.Rectangle((bar_x0, 11.4), bar_w * (0.2 / 10.0), 2.4, facecolor=GREEN_TXT, edgecolor="none", zorder=3))
    ax_b.add_patch(mpatches.Rectangle((bar_x0, 7.6), bar_w, 2.4, facecolor=WHITE, edgecolor=GREEN, linewidth=0.5, zorder=2))
    ax_b.add_patch(mpatches.Rectangle((bar_x0, 7.6), bar_w * (8.8 / 10.0), 2.4, facecolor=GREEN, edgecolor="none", zorder=3))
    ax_b.text(bar_x0 + 0.5 * bar_w, 4.4, "0.2% vs 8.8%", fontsize=6.0, fontweight="bold", ha="center", va="center", color=GREEN_TXT, zorder=3)
    ax_b.text(
        txt_x,
        9.4,
        "8 viruses + 2 viroids (0.2% seed to\n8.8% skin reads); European origin?",
        fontsize=6.0,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.20,
        zorder=3,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig54_4_plant_viroids_grapevine_mixed_infections")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 54.4 for Chapter 54.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()