# FILE: fig45_3_plasticity_evidence_continuum.py
"""Figure 45.3: Experimental and wild evidence continuum for genetic accommodation.

Structured evidence summary and quantitative benchmarks drawn strictly from
Chapter 45 Section 45.3.1 concepts and cited values
(refs. 12, 19, 33, 63, 64, 66, 70, 72); not raw empirical datasets.
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.colors as mcolors

MM = 1.0 / 25.4
SEED = 20261126

BLUE = "#1F72AE"
BLUE_DARK = "#15517C"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
PURPLE_DARK = "#3F3C73"
GREY_TXT = "#6B6B6B"
GREY_DARK = "#4A4A4A"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"
PURPLE_BG = "#EFEFF7"
INK = "#1A1A1A"

matplotlib.rcParams.update({
    "font.family": ["Liberation Sans", "DejaVu Sans"],
    "mathtext.fontset": "custom",
    "mathtext.rm": "Liberation Sans",
    "mathtext.it": "Liberation Sans:italic",
    "mathtext.bf": "Liberation Sans:bold",
    "font.size": 7.0,
    "axes.titlesize": 8.0,
    "axes.labelsize": 8.0,
    "xtick.labelsize": 7.0,
    "ytick.labelsize": 7.0,
    "legend.fontsize": 6.4,
    "axes.linewidth": 0.5,
    "axes.grid": False,
    "svg.fonttype": "none",
    "savefig.dpi": 300,
})


def _blend_over_white(rgba):
    r, g, b, a = rgba
    return (a * r + (1.0 - a), a * g + (1.0 - a), a * b + (1.0 - a))


def _rel_luminance(rgb):
    r, g, b = rgb
    lin = []
    for c in (r, g, b):
        lin.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = lin
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _wcag_ratio(fg_rgb, bg_rgb):
    l1 = _rel_luminance(fg_rgb)
    l2 = _rel_luminance(bg_rgb)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _containing_patch(text_obj, renderer):
    ax = text_obj.axes
    if ax is None:
        return None
    tb = text_obj.get_window_extent(renderer)
    cx = 0.5 * (tb.x0 + tb.x1)
    cy = 0.5 * (tb.y0 + tb.y1)
    best_z = -1e9
    best_patch = None
    for patch in ax.patches:
        if not patch.get_visible():
            continue
        if isinstance(patch, mpatches.FancyArrowPatch):
            continue
        fc = patch.get_facecolor()
        if fc is None:
            continue
        r, g, b, a = mcolors.to_rgba(fc)
        if a <= 0.01:
            continue
        pb = patch.get_window_extent(renderer)
        if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
            z = patch.get_zorder()
            if z >= best_z:
                best_z = z
                best_patch = patch
    return best_patch


def _effective_bg_rgb(text_obj, renderer):
    bp = text_obj.get_bbox_patch()
    if bp is not None and bp.get_visible():
        fc = bp.get_facecolor()
        if fc is not None:
            r, g, b, a = mcolors.to_rgba(fc)
            if a > 0.01:
                return _blend_over_white((r, g, b, a))

    patch = _containing_patch(text_obj, renderer)
    if patch is not None:
        r, g, b, a = mcolors.to_rgba(patch.get_facecolor())
        return _blend_over_white((r, g, b, a))

    return (1.0, 1.0, 1.0)


def check_and_save(fig, path_noext):
    """Validate typography, contrast, bounds, card fit, frame clearance, and overlaps; save PNG & SVG."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_bbox = fig.get_window_extent(renderer)
    errors = []

    visible_texts = []
    for t in fig.findobj(matplotlib.text.Text):
        if not t.get_visible():
            continue
        txt = t.get_text().strip()
        if not txt:
            continue
        tb = t.get_window_extent(renderer)
        if tb.width <= 0.0 or tb.height <= 0.0:
            continue
        visible_texts.append((t, txt, tb))

        fs = t.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size < 6.0 pt ({fs:.2f} pt): {txt!r}")

        fg_rgb = mcolors.to_rgb(t.get_color())
        bg_rgb = _effective_bg_rgb(t, renderer)
        ratio = _wcag_ratio(fg_rgb, bg_rgb)
        if ratio < 4.5:
            errors.append(f"WCAG contrast {ratio:.2f} < 4.5 for {txt!r}")

        if (
            tb.x0 < fig_bbox.x0 + 2.0
            or tb.y0 < fig_bbox.y0 + 2.0
            or tb.x1 > fig_bbox.x1 - 2.0
            or tb.y1 > fig_bbox.y1 - 2.0
        ):
            errors.append(f"Text outside figure margin (2 px): {txt!r}")

        patch = _containing_patch(t, renderer)
        if patch is not None and isinstance(patch, mpatches.FancyBboxPatch):
            pb = patch.get_window_extent(renderer)
            if (
                tb.x0 < pb.x0 + 1.5
                or tb.x1 > pb.x1 - 1.5
                or tb.y0 < pb.y0 + 1.0
                or tb.y1 > pb.y1 - 1.0
            ):
                errors.append(f"Text overflows card bounds: {txt!r}")

    ax_boxes = [(ax, ax.get_window_extent(renderer)) for ax in fig.axes]

    for ax, ax_bbox in ax_boxes:
        if not ax.axison:
            continue
        for t in ax.texts:
            if not t.get_visible() or not t.get_text().strip():
                continue
            tb = t.get_window_extent(renderer)
            if (
                tb.x0 < ax_bbox.x0 - 0.5
                or tb.y0 < ax_bbox.y0 - 0.5
                or tb.x1 > ax_bbox.x1 + 0.5
                or tb.y1 > ax_bbox.y1 + 0.5
            ):
                errors.append(f"Annotation crosses data axes frame: {t.get_text().strip()!r}")

    for t, txt, tb in visible_texts:
        owner = t.axes
        if owner is None:
            continue
        for other_ax, other_bbox in ax_boxes:
            if other_ax is owner:
                continue
            ix0 = max(tb.x0, other_bbox.x0)
            iy0 = max(tb.y0, other_bbox.y0)
            ix1 = min(tb.x1, other_bbox.x1)
            iy1 = min(tb.y1, other_bbox.y1)
            if ix1 - ix0 > 1.0 and iy1 - iy0 > 1.0:
                errors.append(f"Text {txt!r} intrudes into another axes panel")

    n_txt = len(visible_texts)
    for i in range(n_txt):
        ti, txti, bi = visible_texts[i]
        for j in range(i + 1, n_txt):
            tj, txtj, bj = visible_texts[j]
            ix0 = max(bi.x0, bj.x0)
            iy0 = max(bi.y0, bj.y0)
            ix1 = min(bi.x1, bj.x1)
            iy1 = min(bi.y1, bj.y1)
            if ix1 - ix0 > 1.0 and iy1 - iy0 > 1.0:
                errors.append(f"Overlapping texts: {txti!r} vs {txtj!r}")

    if errors:
        raise RuntimeError("check_and_save gate failed:\n  - " + "\n  - ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def _draw_card(ax, x, y, w, h, fc, ec, lw=0.85, ls="-", radius=0.18, zorder=2):
    patch = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def build_figure():
    _ = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor="white")

    # Panel letters & top titles
    fig.text(0.012, 0.922, "a", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    fig.text(0.038, 0.926, "Laboratory & wild systems (Section 45.3.1)", fontsize=8.0, fontweight="bold", va="bottom", color=INK)

    fig.text(0.525, 0.922, "b", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    fig.text(0.551, 0.926, "Cryptic variation & wild isolation timescales", fontsize=8.0, fontweight="bold", va="bottom", color=INK)

    # ------------------------------------------------------------------
    # Panel a: 6-system evidence continuum card stack
    # ------------------------------------------------------------------
    ax_a = fig.add_axes((0.010, 0.025, 0.505, 0.875))
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 10.0)
    ax_a.axis("off")

    rows = (
        (
            "Assimilation",
            BLUE,
            BLUE_DARK,
            BLUE_BG,
            r"$\it{D.\ melanogaster}$ (lab, ~14 gen)",
            "Crossvein breaks expressed at 25 °C (more at 18 °C)",
        ),
        (
            "Accommodation",
            GREEN,
            GREEN_TXT,
            GREEN_BG,
            r"$\it{Manduca\ sexta}$ (lab selection)",
            "JH mutation + heat → polyphenism & hormone titres",
        ),
        (
            "Cryptic var.",
            ORANGE,
            ORANGE_TXT,
            ORANGE_BG,
            r"$\it{Drosophila}$ (Hsp90 impairment)",
            "Cryptic variants selected to be Hsp90-independent",
        ),
        (
            "Wild gradient",
            PURPLE,
            PURPLE_DARK,
            PURPLE_BG,
            r"$\it{Notechis\ scutatus}$ (island tiger snakes)",
            "Plastic head size (<30 yr) vs canalised (>9,000 yr)",
        ),
        (
            "Wild selection",
            PURPLE,
            PURPLE_DARK,
            PURPLE_BG,
            r"$\it{Uta\ stansburiana}$ (22,500-yr lava flow)",
            r"Ancestral plasticity + selected $\it{PREP}$, $\it{PRKAR1A}$",
        ),
        (
            "Threshold shift",
            RED,
            RED_TXT,
            RED_BG,
            r"$\it{Caenorhabditis\ remanei}$ (36.8° shock)",
            "Apparent assimilation was a shifted threshold",
        ),
    )

    n_rows = len(rows)
    row_h = 1.46
    gap = 0.21
    top_y = 9.90

    for idx in range(n_rows):
        tag, ec, txt_c, bg_c, title_str, desc_str = rows[idx]
        y0 = top_y - (idx + 1) * row_h - idx * gap
        _draw_card(ax_a, 0.04, y0, 9.92, row_h, bg_c, ec, lw=0.85, radius=0.16, zorder=2)

        # Left outcome badge inside card (generous width for clean padding)
        _draw_card(ax_a, 0.16, y0 + 0.24, 2.55, row_h - 0.48, "white", ec, lw=0.7, radius=0.14, zorder=3)
        ax_a.text(1.435, y0 + 0.5 * row_h, tag, fontsize=6.05, fontweight="bold", color=txt_c, ha="center", va="center", zorder=5)

        # Right title + concise grounded finding
        ax_a.text(2.86, y0 + 1.00, title_str, fontsize=6.25, fontweight="bold", color=txt_c, ha="left", va="center", zorder=5)
        ax_a.text(2.86, y0 + 0.42, desc_str, fontsize=6.0, color=INK, ha="left", va="center", zorder=5)

    # ------------------------------------------------------------------
    # Panel b (top): Hsp90 impairment across 96 S. cerevisiae strains
    # ------------------------------------------------------------------
    ax_b1 = fig.add_axes((0.550, 0.620, 0.432, 0.228))
    ax_b1.set_title(r"Hsp90 impairment (96 $\it{S.\ cerevisiae}$ strains)", fontsize=7.2, fontweight="bold", loc="left", pad=6.0, color=INK)
    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)
    ax_b1.spines["left"].set_visible(False)

    # Horizontal 100% stacked bar: ~80% unchanged, ~10% buffered, ~10% potentiated
    y_bar = 0.56
    bar_h = 0.34
    ax_b1.barh((y_bar,), (80.0,), height=bar_h, left=(0.0,), color=GREY_LIGHT, edgecolor=GREY_BAND, linewidth=0.75, zorder=2)
    ax_b1.barh((y_bar,), (10.0,), height=bar_h, left=(80.0,), color=BLUE_BG, edgecolor=BLUE, linewidth=0.85, zorder=3)
    ax_b1.barh((y_bar,), (10.0,), height=bar_h, left=(90.0,), color=ORANGE_BG, edgecolor=ORANGE, linewidth=0.85, zorder=3)

    ax_b1.set_xlim(0.0, 102.0)
    ax_b1.set_ylim(-0.28, 1.32)
    ax_b1.set_yticks(())
    ax_b1.set_xticks((0.0, 20.0, 40.0, 60.0, 80.0, 100.0))
    ax_b1.set_xticklabels(("0%", "20%", "40%", "60%", "80%", "100%"))
    ax_b1.set_xlabel("Share of tested genetic variation", fontsize=7.0, labelpad=3.0)

    # Centered label inside ~80% bar
    ax_b1.text(40.0, y_bar, "~80% adaptive value unchanged", fontsize=6.2, fontweight="bold", color=GREY_DARK, ha="center", va="center", zorder=5)

    # Bracket over 80%-100% (~20% affected)
    ax_b1.plot((80.2, 80.2, 99.8, 99.8), (0.78, 0.88, 0.88, 0.78), color=INK, lw=0.75, zorder=4)
    ax_b1.text(99.8, 0.94, "~20% adaptive value affected", fontsize=6.1, fontweight="bold", color=INK, ha="right", va="bottom", zorder=6)

    # Left-side and right-side callouts below bar (separate text & arrow so text bbox is tight)
    ax_b1.text(12.0, 0.00, "Half buffered (~10%)", fontsize=6.05, fontweight="bold", color=BLUE_DARK, ha="left", va="center", zorder=6)
    ax_b1.annotate(
        "",
        xy=(85.0, 0.37),
        xytext=(48.0, 0.04),
        arrowprops=dict(arrowstyle="-|>", color=BLUE_DARK, lw=0.75, mutation_scale=6.5, connectionstyle="arc3,rad=0.06"),
        zorder=5,
    )
    ax_b1.text(100.0, 0.00, "Half potentiated (~10%)", fontsize=6.05, fontweight="bold", color=ORANGE_TXT, ha="right", va="center", zorder=6)
    ax_b1.annotate(
        "",
        xy=(95.0, 0.37),
        xytext=(84.0, 0.09),
        arrowprops=dict(arrowstyle="-|>", color=ORANGE_TXT, lw=0.75, mutation_scale=6.5, connectionstyle="arc3,rad=-0.06"),
        zorder=5,
    )

    # ------------------------------------------------------------------
    # Panel b (bottom): Wild isolation timescales on log10 axis
    # ------------------------------------------------------------------
    ax_b2 = fig.add_axes((0.550, 0.135, 0.432, 0.275))
    ax_b2.set_title("Wild isolation timescale (plasticity to canalisation)", fontsize=7.2, fontweight="bold", loc="left", pad=6.0, color=INK)
    ax_b2.spines["top"].set_visible(False)
    ax_b2.spines["right"].set_visible(False)

    ax_b2.set_xscale("log")
    ax_b2.set_xlim(3.0, 80000.0)
    ax_b2.set_ylim(0.25, 3.65)

    # Subtle vertical reference gridlines at powers of 10
    for gx in (10.0, 100.0, 1000.0, 10000.0):
        ax_b2.axvline(gx, color=GREY_LIGHT, lw=0.7, zorder=0)

    # Row 3: Notechis scutatus (<30 yr isolated -> plastic head enlargement)
    ax_b2.plot((5.5, 30.0), (2.82, 2.82), color=ORANGE, lw=2.6, solid_capstyle="butt", zorder=3)
    ax_b2.scatter((30.0,), (2.82,), s=24.0, color=ORANGE, edgecolor="white", linewidth=0.5, zorder=4)
    ax_b2.annotate(
        "",
        xy=(4.5, 2.82),
        xytext=(9.0, 2.82),
        arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6, mutation_scale=8.0),
        zorder=4,
    )
    ax_b2.text(46.0, 2.82, r"$\it{N.\ scutatus}$ (<30 yr): plastic head size", fontsize=6.05, fontweight="bold", color=ORANGE_TXT, ha="left", va="center", zorder=6)

    # Row 2: Notechis scutatus (>9,000 yr isolated -> canalisation)
    ax_b2.plot((9000.0, 48000.0), (1.82, 1.82), color=BLUE, lw=2.6, solid_capstyle="butt", zorder=3)
    ax_b2.scatter((9000.0,), (1.82,), s=24.0, color=BLUE, edgecolor="white", linewidth=0.5, zorder=4)
    ax_b2.annotate(
        "",
        xy=(68000.0, 1.82),
        xytext=(34000.0, 1.82),
        arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=8.0),
        zorder=4,
    )
    ax_b2.text(6200.0, 1.82, r"$\it{N.\ scutatus}$ (>9,000 yr): canalised", fontsize=6.05, fontweight="bold", color=BLUE_DARK, ha="right", va="center", zorder=6)

    # Row 1: Uta stansburiana (22,500-yr lava flow -> ancestral plasticity + PREP & PRKAR1A)
    ax_b2.scatter((22500.0,), (0.85,), s=34.0, marker="D", color=PURPLE, edgecolor="white", linewidth=0.6, zorder=4)
    ax_b2.text(15500.0, 0.85, r"$\it{U.\ stansburiana}$ (22,500 yr): plasticity + $\it{PREP}$, $\it{PRKAR1A}$", fontsize=6.0, fontweight="bold", color=PURPLE_DARK, ha="right", va="center", zorder=6)

    # Subtle directional banner at top of ax_b2
    ax_b2.text(320.0, 3.38, "Plasticity   →   Canalisation / genetic refinement", fontsize=6.05, color=GREY_DARK, ha="center", va="center", zorder=6)

    ax_b2.set_yticks(())
    ax_b2.set_xticks((10.0, 100.0, 1000.0, 10000.0))
    ax_b2.set_xticklabels(("10", "100", "1,000", "10,000"))
    ax_b2.minorticks_off()
    ax_b2.set_xlabel("Isolation or habitat age (years, log scale)", fontsize=7.0, labelpad=3.5)

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_path = os.path.join(outdir, "fig45_3_plasticity_evidence_continuum")
    check_and_save(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    main()