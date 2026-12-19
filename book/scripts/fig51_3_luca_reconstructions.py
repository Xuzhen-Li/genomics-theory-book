# FILE: fig51_3_luca_reconstructions.py
"""Figure 51.3: Phylogenomic reconstructions of LUCA and public prokaryotic orthology resources.

Schematic and cited-estimate comparison drawn for this book from Chapter 51
concepts and cited literature (Refs. 14, 71, 73, 80, 96, 98, 111, 114, 116).
"""

import argparse
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import FancyBboxPatch
import numpy as np


MM = 1.0 / 25.4
SEED = 20261126

BLUE = "#1F72AE"
BLUE_LIGHT = "#5C9AC7"
BLUE_DARK = "#145382"
ORANGE = "#F77E12"
ORANGE_LIGHT = "#F5A552"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
BLACK = "#1A1A1A"
DARK_GREY = "#333333"
GREY_TXT = "#6B6B6B"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"

BLUE_BG = "#DEE4F0"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
PURPLE_BG = "#F1F0F7"
RED_BG = "#F6DEDE"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_luminance(color):
    r_ch, g_ch, b_ch = to_rgb(color)
    out = []
    for ch in (r_ch, g_ch, b_ch):
        if ch <= 0.03928:
            out.append(ch / 12.92)
        else:
            out.append(((ch + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = out
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _wcag_contrast(fg_color, bg_color):
    l1 = _rel_luminance(fg_color)
    l2 = _rel_luminance(bg_color)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _collect_visible_texts(fig, renderer):
    entries = []
    seen = set()

    def _add(txt, ax_obj, is_interior):
        if id(txt) in seen:
            return
        if not txt.get_visible():
            return
        label = txt.get_text()
        if not label or not label.strip():
            return
        bb = txt.get_window_extent(renderer=renderer)
        if bb.width <= 0.0 or bb.height <= 0.0:
            return
        seen.add(id(txt))
        entries.append((txt, bb, ax_obj, is_interior))

    for txt in fig.texts:
        _add(txt, None, False)

    for ax in fig.axes:
        for txt in ax.texts:
            _add(txt, ax, True)
        for title_obj in (ax.title, ax._left_title, ax._right_title):
            _add(title_obj, ax, False)
        if ax.axison:
            _add(ax.xaxis.label, ax, False)
            _add(ax.yaxis.label, ax, False)
            x_lo, x_hi = ax.get_xlim()
            x_min, x_max = min(x_lo, x_hi), max(x_lo, x_hi)
            for tick in ax.xaxis.get_major_ticks():
                loc = tick.get_loc()
                if x_min - 1e-9 <= loc <= x_max + 1e-9:
                    _add(tick.label1, ax, False)
            y_lo, y_hi = ax.get_ylim()
            y_min, y_max = min(y_lo, y_hi), max(y_lo, y_hi)
            for tick in ax.yaxis.get_major_ticks():
                loc = tick.get_loc()
                if y_min - 1e-9 <= loc <= y_max + 1e-9:
                    _add(tick.label1, ax, False)
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for txt in leg.get_texts():
                _add(txt, ax, False)
    return entries


def check_and_save(fig, path_noext):
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bb = fig.get_window_extent(renderer=renderer)
    fig_w = fig_bb.width
    fig_h = fig_bb.height

    entries = _collect_visible_texts(fig, renderer)
    errors = []

    for txt, bb, ax_obj, is_interior in entries:
        label_repr = repr(txt.get_text().replace("\n", " "))
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} < 6.0 pt for {label_repr}")

        bg = "#FFFFFF"
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None:
            fc = bbox_patch.get_facecolor()
            r_bg, g_bg, b_bg, a_bg = fc
            if a_bg > 0.5:
                bg = (r_bg, g_bg, b_bg)
        ratio = _wcag_contrast(txt.get_color(), bg)
        if ratio < 4.5:
            errors.append(f"WCAG contrast {ratio:.2f} < 4.5 for {label_repr}")

        if bb.x0 < 2.0 or bb.y0 < 2.0 or bb.x1 > fig_w - 2.0 or bb.y1 > fig_h - 2.0:
            errors.append(
                f"Out of figure bounds (>=2 px margin) for {label_repr}: "
                f"({bb.x0:.1f}, {bb.y0:.1f}, {bb.x1:.1f}, {bb.y1:.1f}) vs ({fig_w:.1f}, {fig_h:.1f})"
            )

        if is_interior and ax_obj is not None and ax_obj.axison:
            ax_bb = ax_obj.get_window_extent(renderer=renderer)
            if (
                bb.x0 < ax_bb.x0 - 0.5
                or bb.y0 < ax_bb.y0 - 0.5
                or bb.x1 > ax_bb.x1 + 0.5
                or bb.y1 > ax_bb.y1 + 0.5
            ):
                errors.append(
                    f"Interior annotation crosses axes frame for {label_repr}: "
                    f"({bb.x0:.1f}, {bb.y0:.1f}, {bb.x1:.1f}, {bb.y1:.1f}) vs "
                    f"({ax_bb.x0:.1f}, {ax_bb.y0:.1f}, {ax_bb.x1:.1f}, {ax_bb.y1:.1f})"
                )

    for idx_a, (txt_a, bb_a, _, _) in enumerate(entries):
        for idx_b, (txt_b, bb_b, _, _) in enumerate(entries):
            if idx_b <= idx_a:
                continue
            ov_x = min(bb_a.x1, bb_b.x1) - max(bb_a.x0, bb_b.x0)
            ov_y = min(bb_a.y1, bb_b.y1) - max(bb_a.y0, bb_b.y0)
            if ov_x > 0.5 and ov_y > 0.5:
                la = repr(txt_a.get_text().replace("\n", " "))
                lb = repr(txt_b.get_text().replace("\n", " "))
                errors.append(
                    f"Text overlap ({ov_x:.1f}x{ov_y:.1f} px) between {la} and {lb}"
                )

    if errors:
        raise RuntimeError("Layout/style gate failed:\n  - " + "\n  - ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300, facecolor="white")
    fig.savefig(path_noext + ".svg", facecolor="white")
    plt.close(fig)


def _draw_box(ax, x, y, w, h, fc, ec, lw=0.7, radius=1.8, ls="-", zorder=2):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.25,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def build_figure(out_dir):
    plt.rcParams.update(
        {
            "font.family": ["Liberation Sans", "DejaVu Sans"],
            "mathtext.default": "regular",
            "mathtext.fontset": "dejavusans",
            "font.size": 7.0,
            "axes.linewidth": 0.5,
            "axes.grid": False,
            "svg.fonttype": "none",
            "savefig.dpi": 300,
        }
    )

    fig = plt.figure(figsize=(160 * MM, 88 * MM), facecolor="white")

    # Panel letters & titles
    fig.text(0.012, 0.938, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.040,
        0.941,
        "LUCA repertoire estimates and HGT sensitivity",
        fontsize=8.0,
        fontweight="bold",
        color=BLACK,
        va="bottom",
    )
    fig.text(0.520, 0.938, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(
        0.548,
        0.941,
        "Public prokaryotic genome and orthology databases",
        fontsize=8.0,
        fontweight="bold",
        color=BLACK,
        va="bottom",
    )

    # =========================================================================
    # Panel (a) top: Quantitative comparison of LUCA repertoire estimates
    # =========================================================================
    ax_a1 = fig.add_axes((0.125, 0.450, 0.382, 0.415))
    ax_a1.set_title(
        "Divergent ancestral repertoire sizes (log scale)",
        fontsize=6.7,
        fontweight="bold",
        color=DARK_GREY,
        loc="left",
        pad=5.0,
    )

    luca_labels = (
        f"Universal\ncore {_cite(96)}",
        f"Strict filter\n(2016) {_cite(71)}",
        f"Loss/HGT\nmodels {_cite(96)}",
        f"Reconciliation\n(2024) {_cite(73)}",
    )
    luca_vals = np.array((60.0, 355.0, 550.0, 2600.0))
    luca_colors = (PURPLE, ORANGE, BLUE, GREEN)
    luca_edges = (PURPLE, ORANGE_TXT, BLUE_DARK, GREEN_TXT)
    y_a = np.arange(len(luca_labels))

    ax_a1.barh(
        y_a,
        luca_vals,
        height=0.58,
        color=luca_colors,
        edgecolor=luca_edges,
        linewidth=0.55,
        zorder=3,
    )
    # Explicit 500-600 gene range bracket on the Loss/HGT model estimate (Ref. 96)
    ax_a1.plot((500.0, 600.0), (2.0, 2.0), color=BLACK, linewidth=1.1, zorder=4)
    ax_a1.plot((500.0, 500.0), (1.84, 2.16), color=BLACK, linewidth=1.0, zorder=4)
    ax_a1.plot((600.0, 600.0), (1.84, 2.16), color=BLACK, linewidth=1.0, zorder=4)

    ax_a1.set_xscale("log")
    ax_a1.set_xlim(10.0, 6.0e5)
    ax_a1.set_ylim(-0.62, 3.62)
    ax_a1.set_yticks(y_a)
    ax_a1.set_yticklabels(luca_labels, fontsize=6.1, color=BLACK, linespacing=1.08)
    ax_a1.set_xticks((10.0, 100.0, 1000.0, 10000.0, 100000.0))
    ax_a1.set_xticklabels(("10", r"$10^2$", r"$10^3$", r"$10^4$", r"$10^5$"), fontsize=6.2, color=BLACK)
    ax_a1.xaxis.set_minor_locator(plt.NullLocator())
    ax_a1.set_xlabel("Inferred proteins / families / genes", fontsize=6.6, color=BLACK, labelpad=2.5)

    ax_a1.spines["top"].set_visible(False)
    ax_a1.spines["right"].set_visible(False)
    ax_a1.tick_params(axis="both", which="major", length=2.5, width=0.5, pad=2.0)

    annots_a = (
        (0.0, 60.0 * 1.28, "~60 proteins\n(mainly translation)", PURPLE),
        (1.0, 355.0 * 1.25, "355 families (~0.1%)\nCO$_2$-fixing thermophile", ORANGE_TXT),
        (2.0, 600.0 * 1.28, "500–600 genes\n(loss/HGT-dependent)", BLUE_DARK),
        (3.0, 2600.0 * 1.24, "~2,600 proteins\n≥2.5 Mb, ~4.2 Ga", GREEN_TXT),
    )
    for yi, x_txt, txt_str, col in annots_a:
        ax_a1.text(
            x_txt,
            yi,
            txt_str,
            fontsize=6.0,
            fontweight="bold",
            color=col,
            ha="left",
            va="center",
            linespacing=1.10,
            zorder=4,
        )

    # =========================================================================
    # Panel (a) bottom: Methodological sensitivity & competing LUCA models
    # =========================================================================
    ax_a2 = fig.add_axes((0.014, 0.024, 0.494, 0.340))
    ax_a2.set_xlim(0.0, 100.0)
    ax_a2.set_ylim(0.0, 100.0)
    ax_a2.axis("off")

    # Card 1: Methodological sensitivity (Refs. 96, 98)
    _draw_box(ax_a2, 0.8, 52.5, 98.4, 45.0, RED_BG, RED, lw=0.75, radius=1.8, zorder=1)
    ax_a2.text(
        3.2,
        88.2,
        "Methodological sensitivity and asymmetric transfer",
        fontsize=6.4,
        fontweight="bold",
        color=RED_TXT,
        ha="left",
        va="center",
        zorder=3,
    )
    for by, btxt in (
        (73.8, f"Bacteria→Archaea HGT >5× reverse (134 Arc., 1,847 Bact.) {_cite(98)}"),
        (61.0, f"Inferred gene sets shift with loss, HGT & sampling {_cite(96)}"),
    ):
        ax_a2.plot((3.6,), (by,), marker="o", markersize=2.5, color=RED_TXT, linestyle="none", zorder=3)
        ax_a2.text(6.0, by, btxt, fontsize=6.0, color=BLACK, ha="left", va="center", zorder=3)

    # Card 2: Competing LUCA models (Refs. 14, 71, 73, 80)
    _draw_box(ax_a2, 0.8, 2.0, 98.4, 45.5, PURPLE_BG, PURPLE, lw=0.75, radius=1.8, zorder=1)
    ax_a2.text(
        3.2,
        38.2,
        "Competing models of LUCA biology",
        fontsize=6.4,
        fontweight="bold",
        color=PURPLE,
        ha="left",
        va="center",
        zorder=3,
    )
    for by, btxt in (
        (24.0, f"Thermophile (Wood–Ljungdahl) {_cite(71)} vs. acetogen (immune) {_cite(73)}"),
        (11.0, f"Communal progenote {_cite(14)} vs. mesophilic protoeukaryote {_cite(80)}"),
    ):
        ax_a2.plot((3.6,), (by,), marker="o", markersize=2.5, color=PURPLE, linestyle="none", zorder=3)
        ax_a2.text(6.0, by, btxt, fontsize=6.0, color=BLACK, ha="left", va="center", zorder=3)

    # =========================================================================
    # Panel (b) top: Scale of public prokaryotic genome & orthology databases
    # =========================================================================
    ax_b1 = fig.add_axes((0.648, 0.450, 0.338, 0.415))
    ax_b1.set_title(
        "Database scale and domain coverage",
        fontsize=6.7,
        fontweight="bold",
        color=DARK_GREY,
        loc="left",
        pad=5.0,
    )

    db_labels = (
        f"GTDB Arc. spp. {_cite(114)}",
        f"GTDB Arc. gen. {_cite(114)}",
        f"COG clusters {_cite(116)}",
        f"GTDB Bact. spp. {_cite(114)}",
        f"GTDB Bact. gen. {_cite(114)}",
        f"eggNOG 5.0 OGs {_cite(111)}",
    )
    db_vals = np.array((2339.0, 4316.0, 4877.0, 45555.0, 254090.0, 4400000.0))
    db_colors = (ORANGE_LIGHT, ORANGE, GREEN, BLUE_LIGHT, BLUE, PURPLE)
    db_edges = (ORANGE_TXT, ORANGE_TXT, GREEN_TXT, BLUE_DARK, BLUE_DARK, PURPLE)
    db_val_labels = ("2,339", "4,316", "4,877", "45,555", "254,090", "4.4M")
    db_txt_colors = (ORANGE_TXT, ORANGE_TXT, GREEN_TXT, BLUE_DARK, BLUE_DARK, PURPLE)
    y_b = np.arange(len(db_labels))

    ax_b1.barh(
        y_b,
        db_vals,
        height=0.60,
        color=db_colors,
        edgecolor=db_edges,
        linewidth=0.55,
        zorder=3,
    )
    ax_b1.set_xscale("log")
    ax_b1.set_xlim(100.0, 8.0e7)
    ax_b1.set_ylim(-0.62, 5.62)
    ax_b1.set_yticks(y_b)
    ax_b1.set_yticklabels(db_labels, fontsize=6.1, color=BLACK)
    ax_b1.set_xticks((100.0, 1000.0, 10000.0, 100000.0, 1000000.0, 10000000.0))
    ax_b1.set_xticklabels(
        (r"$10^2$", r"$10^3$", r"$10^4$", r"$10^5$", r"$10^6$", r"$10^7$"),
        fontsize=6.2,
        color=BLACK,
    )
    ax_b1.xaxis.set_minor_locator(plt.NullLocator())
    ax_b1.set_xlabel("Published entries / genomes / clusters", fontsize=6.6, color=BLACK, labelpad=2.5)

    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)
    ax_b1.tick_params(axis="both", which="major", length=2.5, width=0.5, pad=2.0)

    for yi, val, vlab, tcol in zip(y_b, db_vals, db_val_labels, db_txt_colors):
        ax_b1.text(
            val * 1.24,
            yi,
            vlab,
            fontsize=6.0,
            fontweight="bold",
            color=tcol,
            ha="left",
            va="center",
            zorder=4,
        )

    # =========================================================================
    # Panel (b) bottom: Scope summary of GTDB, eggNOG 5.0 and COG
    # =========================================================================
    ax_b2 = fig.add_axes((0.522, 0.024, 0.466, 0.340))
    ax_b2.set_xlim(0.0, 100.0)
    ax_b2.set_ylim(0.0, 100.0)
    ax_b2.axis("off")

    db_cards = (
        (
            68.5,
            29.0,
            BLUE_BG,
            BLUE,
            BLUE_DARK,
            f"GTDB R06-RS202 {_cite(114)}",
            "254,090 Bact. & 4,316 Arc. genomes → 45,555 / 2,339 spp.",
        ),
        (
            35.2,
            29.0,
            PURPLE_BG,
            PURPLE,
            PURPLE,
            f"eggNOG 5.0 {_cite(111)}",
            "4.4M OGs (379 levels): 4,445 Bact., 168 Arc., 477 Euk., 2,502 viral",
        ),
        (
            2.0,
            29.0,
            GREEN_BG,
            GREEN,
            GREEN_TXT,
            f"COG database {_cite(116)}",
            "4,877 conserved COGs across 1,187 Bact. & 122 Arc. genomes",
        ),
    )
    for y0, h_box, fc, ec, hcol, hdr, body in db_cards:
        _draw_box(ax_b2, 0.8, y0, 98.4, h_box, fc, ec, lw=0.7, radius=1.6, zorder=1)
        ax_b2.text(3.2, y0 + h_box * 0.68, hdr, fontsize=6.3, fontweight="bold", color=hcol, ha="left", va="center", zorder=3)
        ax_b2.text(3.2, y0 + h_box * 0.27, body, fontsize=6.0, color=BLACK, ha="left", va="center", zorder=3)

    os.makedirs(out_dir, exist_ok=True)
    out_stem = os.path.join(out_dir, "fig51_3_luca_reconstructions")
    check_and_save(fig, out_stem)


def main():
    parser = argparse.ArgumentParser(description="Generate Figure 51.3.")
    parser.add_argument("out_dir", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build_figure(args.out_dir)


if __name__ == "__main__":
    main()