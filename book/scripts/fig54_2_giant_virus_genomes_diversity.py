# FILE: fig54_2_giant_virus_genomes_diversity.py
"""Figure 54.2: Giant-virus genomes, gene content and global diversity.

Quantitative summary figure grounded strictly in Chapter 54 values and cited
literature (refs. 5, 50, 51, 52, 53, 83). Not raw empirical data.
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


def _rounded_box(ax, x, y, w, h, fc, ec, lw=0.75, pad=1.2, zorder=2):
    box = mpatches.FancyBboxPatch(
        (x + pad, y + pad),
        w - 2.0 * pad,
        h - 2.0 * pad,
        boxstyle=f"round,pad={pad},rounding_size=2.2",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        zorder=zorder,
    )
    ax.add_patch(box)
    return box


def build_figure(out_dir):
    _configure_style()
    fig = plt.figure(figsize=(160 * MM, 84 * MM), dpi=300)

    # Panel headers (generous margin under Liberation Sans and DejaVu Sans)
    fig.text(0.015, 0.930, "a", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=DARK_TXT)
    fig.text(
        0.040,
        0.930,
        "Giant-virus genome size and coding content",
        fontsize=8.0,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=DARK_TXT,
    )

    fig.text(0.535, 0.930, "b", fontsize=10.0, fontweight="bold", va="bottom", ha="left", color=DARK_TXT)
    fig.text(
        0.560,
        0.930,
        "Translation repertoire and global diversity",
        fontsize=8.0,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=DARK_TXT,
    )

    # =========================================================================
    # PANEL (a): Genome size comparison (Mb)
    # =========================================================================
    ax_a = fig.add_axes((0.155, 0.145, 0.355, 0.745))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    y_nonmimi = 2.35
    y_mimi = 1.25
    y_pando = 0.05
    bar_h = 0.36
    white_mask = dict(facecolor=WHITE, edgecolor="none", pad=1.2)

    # Reference line at 1.0 Mb
    ax_a.axvline(1.0, color=GREY_BAND, linewidth=0.7, linestyle="--", zorder=1)
    ax_a.text(1.04, 2.75, "1.0 Mb", fontsize=6.0, ha="left", va="top", color=GREY_TXT, zorder=3)

    # 1. Non-Mimiviridae NCLDVs: 100-400 kb (0.10-0.40 Mb) range bar (ref. 53)
    ax_a.barh(
        y_nonmimi,
        0.30,
        left=0.10,
        height=bar_h,
        color=PURPLE,
        edgecolor=PURPLE_TXT,
        linewidth=0.6,
        zorder=3,
    )
    ax_a.plot((0.10, 0.10), (y_nonmimi - 0.22, y_nonmimi + 0.22), color=PURPLE_TXT, linewidth=1.0, zorder=4)
    ax_a.plot((0.40, 0.40), (y_nonmimi - 0.22, y_nonmimi + 0.22), color=PURPLE_TXT, linewidth=1.0, zorder=4)
    ax_a.text(
        0.48,
        y_nonmimi,
        "100-400 kb " + _cite(53) + "\n~50 ancestral genes",
        fontsize=6.2,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.20,
        bbox=white_mask,
        zorder=4,
    )

    # 2. Mimivirus: 1,181,404 bp (1.181404 Mb) (ref. 5)
    mimi_mb = 1.181404
    ax_a.barh(
        y_mimi,
        mimi_mb,
        left=0.0,
        height=bar_h,
        color=BLUE,
        edgecolor=BLUE_TXT,
        linewidth=0.6,
        zorder=3,
    )
    ax_a.text(
        mimi_mb + 0.08,
        y_mimi + 0.02,
        "1,181,404 bp " + _cite(5) + "\n1,262 ORFs (10% known)\n6 tRNAs, 4 aaRS",
        fontsize=6.1,
        ha="left",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=4,
    )

    # 3. Pandoraviruses: up to 2.5 Mb (ref. 52) or 2.8 Mb (ref. 51)
    ax_a.barh(
        y_pando,
        2.50,
        left=0.0,
        height=bar_h,
        color=ORANGE,
        edgecolor=ORANGE_TXT,
        linewidth=0.6,
        zorder=3,
    )
    ax_a.barh(
        y_pando,
        0.30,
        left=2.50,
        height=bar_h,
        color="#FAD4AD",
        edgecolor=ORANGE_TXT,
        linewidth=0.6,
        hatch="///",
        zorder=3,
    )
    ax_a.text(
        0.06,
        y_pando + 0.28,
        "Up to 2.5 Mb " + _cite(52) + " or 2.8 Mb " + _cite(51) + "\nLack capsid & translation genes " + _cite(52),
        fontsize=6.1,
        ha="left",
        va="bottom",
        color=DARK_TXT,
        linespacing=1.18,
        bbox=white_mask,
        zorder=4,
    )

    ax_a.set_xlim(0.0, 3.12)
    ax_a.set_ylim(-0.42, 2.86)
    ax_a.spines["bottom"].set_bounds(0.0, 3.0)
    ax_a.set_xticks((0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0))
    ax_a.set_yticks((y_pando, y_mimi, y_nonmimi))
    ax_a.set_yticklabels(
        (
            "Pandoraviruses",
            "Mimivirus\n(400 nm)",
            r"Non-$\it{Mimiviridae}$" + "\nNCLDVs",
        )
    )
    ax_a.set_xlabel("Genome size (Mb)", fontsize=7.8, labelpad=4.0, color=DARK_TXT)
    ax_a.tick_params(axis="both", which="major", length=3.0, width=0.5, colors=DARK_TXT)

    # =========================================================================
    # PANEL (b) top: Aminoacyl-tRNA synthetase (aaRS) repertoire
    # =========================================================================
    ax_b1 = fig.add_axes((0.675, 0.545, 0.305, 0.345))
    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)

    y_klos = 2.0
    y_mimi_b = 1.0
    y_pando_b = 0.0
    bh_b = 0.48

    ax_b1.axvline(20.0, color=GREY_BAND, linewidth=0.7, linestyle="--", zorder=1)

    ax_b1.barh(y_klos, 20.0, height=bh_b, color=GREEN, edgecolor=GREEN_TXT, linewidth=0.6, zorder=3)
    ax_b1.text(20.8, y_klos, "20/20 " + _cite(50), fontsize=6.2, fontweight="bold", ha="left", va="center", color=GREEN_TXT, zorder=4)

    ax_b1.barh(y_mimi_b, 4.0, height=bh_b, color=BLUE, edgecolor=BLUE_TXT, linewidth=0.6, zorder=3)
    ax_b1.text(4.8, y_mimi_b, "4 (+ 6 tRNAs) " + _cite(5), fontsize=6.2, ha="left", va="center", color=DARK_TXT, zorder=4)

    ax_b1.scatter((0.0,), (y_pando_b,), s=20, facecolor=WHITE, edgecolor=ORANGE_TXT, linewidth=1.1, clip_on=False, zorder=5)
    ax_b1.text(1.2, y_pando_b, "0 (no translation) " + _cite(52), fontsize=6.1, ha="left", va="center", color=ORANGE_TXT, zorder=4)

    ax_b1.set_xlim(0.0, 29.8)
    ax_b1.set_ylim(-0.55, 2.55)
    ax_b1.spines["bottom"].set_bounds(0.0, 20.0)
    ax_b1.set_xticks((0, 5, 10, 15, 20))
    ax_b1.set_yticks((y_pando_b, y_mimi_b, y_klos))
    ax_b1.set_yticklabels(("Pandoraviruses", "Mimivirus", "Klosneuviruses"))
    ax_b1.set_xlabel("Encoded aaRS (of 20 amino acids)", fontsize=7.4, labelpad=3.5, color=DARK_TXT)
    ax_b1.xaxis.set_label_coords(10.0 / 29.8, -0.24)
    ax_b1.tick_params(axis="both", which="major", length=3.0, width=0.5, colors=DARK_TXT)

    # =========================================================================
    # PANEL (b) bottom: Global metagenomic NCLDV diversity summary (ref. 83)
    # =========================================================================
    ax_b2 = fig.add_axes((0.540, 0.035, 0.440, 0.365))
    ax_b2.set_xlim(0.0, 100.0)
    ax_b2.set_ylim(0.0, 100.0)
    ax_b2.axis("off")

    _rounded_box(ax_b2, 0.5, 1.0, 99.0, 97.5, fc="#F8F9FB", ec=GREY_BAND, lw=0.7, pad=1.2, zorder=1)
    ax_b2.text(
        4.0,
        89.0,
        "Global metagenomic NCLDV survey " + _cite(83),
        fontsize=7.0,
        fontweight="bold",
        ha="left",
        va="center",
        color=DARK_TXT,
        zorder=3,
    )

    # Left KPI box: 2,074 reconstructed genomes
    _rounded_box(ax_b2, 3.5, 34.0, 44.5, 46.0, fc=BLUE_BG, ec=BLUE, lw=0.75, pad=1.0, zorder=2)
    ax_b2.text(25.75, 65.5, "2,074", fontsize=11.0, fontweight="bold", ha="center", va="center", color=BLUE_TXT, zorder=3)
    ax_b2.text(
        25.75,
        46.0,
        "Reconstructed\nNCLDV genomes",
        fontsize=6.2,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    # Right KPI box: 58,023 major capsid proteins
    _rounded_box(ax_b2, 52.0, 34.0, 44.5, 46.0, fc=GREEN_BG, ec=GREEN, lw=0.75, pad=1.0, zorder=2)
    ax_b2.text(74.25, 65.5, "58,023", fontsize=11.0, fontweight="bold", ha="center", va="center", color=GREEN_TXT, zorder=3)
    ax_b2.text(
        74.25,
        46.0,
        "Major capsid\nproteins (MCPs)",
        fontsize=6.2,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.18,
        zorder=3,
    )

    # Footer pill: phylogenetic & functional expansion + Klosneuvirus inference
    _rounded_box(ax_b2, 3.5, 5.5, 93.0, 23.5, fc=WHITE, ec=GREY_BAND, lw=0.55, pad=0.8, zorder=2)
    ax_b2.text(
        50.0,
        17.2,
        "11-fold phylogenetic & 10-fold functional expansion " + _cite(83) + "\nKlosneuvirus aaRS indicate expansion from a smaller virus " + _cite(50),
        fontsize=6.0,
        ha="center",
        va="center",
        color=DARK_TXT,
        linespacing=1.22,
        zorder=3,
    )

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig54_2_giant_virus_genomes_diversity")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 54.2 for Chapter 54.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()