# FILE: fig45_1_plasticity_first_accommodation.py
"""Figure 45.1: Pathways of plasticity-first evolution and genetic accommodation.

Illustrative schematic and theoretical reaction-norm curves drawn for the
Genomics Theory Book from Chapter 45 concepts and cited literature
(refs. 12, 18, 27, 28, 30, 33, 64, 72); not raw empirical data.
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
GREY_TXT = "#6B6B6B"
GREY_DARK = "#4A4A4A"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"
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
    "legend.fontsize": 6.5,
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


def _effective_bg_rgb(text_obj, renderer):
    bp = text_obj.get_bbox_patch()
    if bp is not None and bp.get_visible():
        fc = bp.get_facecolor()
        if fc is not None:
            r, g, b, a = mcolors.to_rgba(fc)
            if a > 0.01:
                return _blend_over_white((r, g, b, a))

    ax = text_obj.axes
    if ax is not None:
        tb = text_obj.get_window_extent(renderer)
        cx = 0.5 * (tb.x0 + tb.x1)
        cy = 0.5 * (tb.y0 + tb.y1)
        best_z = -1e9
        best_bg = None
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
                    best_bg = _blend_over_white((r, g, b, a))
        if best_bg is not None:
            return best_bg

    return (1.0, 1.0, 1.0)


def check_and_save(fig, path_noext):
    """Validate typography, contrast, bounds, frame clearance, and overlaps; save PNG & SVG."""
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


def build_figure():
    rng = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="white")

    # Explicit two-panel axes coordinates with generous central gutter
    ax_a = fig.add_axes((0.078, 0.165, 0.392, 0.690))
    ax_b = fig.add_axes((0.578, 0.165, 0.402, 0.690))

    fig.text(0.012, 0.905, "a", fontsize=10.0, fontweight="bold", va="bottom", color=INK)
    fig.text(0.512, 0.905, "b", fontsize=10.0, fontweight="bold", va="bottom", color=INK)

    # ------------------------------------------------------------------
    # Panel a: Plasticity-first induction & cryptic genetic variation
    # ------------------------------------------------------------------
    ax_a.set_title("Plasticity-first induction & cryptic variation", fontsize=8.0, fontweight="bold", loc="left", pad=10.0, color=INK)
    ax_a.set_xlim(0.0, 10.0)
    ax_a.set_ylim(0.0, 10.0)
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)

    shift_x = 4.2
    ax_a.axvspan(0.0, shift_x, color=GREY_BG, alpha=0.80, zorder=0)
    ax_a.axvspan(shift_x, 10.0, color=ORANGE_BG, alpha=0.72, zorder=0)
    ax_a.axvline(shift_x, color=GREY_TXT, lw=0.75, ls="--", zorder=1)

    x_a = np.linspace(0.4, 9.5, 180)
    anc_mean = 2.45 + 0.14 * np.minimum(x_a, shift_x) + 0.44 * np.maximum(x_a - shift_x, 0.0)

    # Cryptic genetic variants: buffered in ancestral env, fanned out in novel env
    n_gen = 11
    slopes_novel = np.linspace(-0.22, 0.24, n_gen) + rng.normal(0.0, 0.014, n_gen)
    offsets_anc = rng.normal(0.0, 0.14, n_gen)
    variant_curves = []
    for k in range(n_gen):
        sk = slopes_novel[k]
        ok = offsets_anc[k]
        yk = anc_mean + ok * np.exp(-0.18 * np.maximum(x_a - shift_x, 0.0)) + sk * np.maximum(x_a - shift_x, 0.0)
        yk = np.clip(yk, 0.8, 7.0)
        variant_curves.append(yk)
        ax_a.plot(x_a, yk, color=ORANGE, lw=0.65, alpha=0.42, zorder=2)

    v_stack = np.vstack(variant_curves)
    v_lo = np.min(v_stack, axis=0)
    v_hi = np.max(v_stack, axis=0)
    mask_nov = x_a >= shift_x
    ax_a.fill_between(x_a[mask_nov], v_lo[mask_nov], v_hi[mask_nov], color=ORANGE, alpha=0.12, zorder=1)

    # Mean ancestral reaction norm
    ax_a.plot(x_a, anc_mean, color=BLUE, lw=1.9, zorder=4)

    # Evolved reaction norm after rapid plasticity increase toward new optimum
    evolved_mean = 2.50 + 0.16 * np.minimum(x_a, shift_x) + 1.55 * np.maximum(x_a - shift_x, 0.0)
    evolved_mean = np.minimum(evolved_mean, 8.35)
    ax_a.plot(x_a, evolved_mean, color=GREEN, lw=1.6, ls="--", zorder=4)

    # New optimum line in novel environment
    opt_y = 8.48
    ax_a.plot((shift_x + 0.25, 9.6), (opt_y, opt_y), color=GREEN, lw=0.95, ls=":", zorder=3)
    ax_a.text(9.55, opt_y + 0.22, "New optimum", fontsize=6.4, fontweight="bold", color=GREEN_TXT, ha="right", va="bottom", zorder=6)

    # Anchor points: ancestral phenotype vs environmentally induced novel trait
    x_anc_pt = 2.0
    y_anc_pt = 2.45 + 0.14 * x_anc_pt
    x_ind_pt = 7.1
    y_ind_pt = 2.45 + 0.14 * shift_x + 0.44 * (x_ind_pt - shift_x)
    ax_a.scatter((x_anc_pt,), (y_anc_pt,), s=22.0, color=BLUE, edgecolor="white", linewidth=0.6, zorder=5)
    ax_a.scatter((x_ind_pt,), (y_ind_pt,), s=26.0, color=ORANGE, edgecolor=BLUE_DARK, linewidth=0.7, zorder=5)

    # Selection arrow in wide open corridor between cryptic fan and new optimum
    ax_a.annotate(
        "",
        xy=(7.55, 8.22),
        xytext=(7.55, 5.75),
        arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=1.2, mutation_scale=8.5),
        zorder=5,
    )

    # Clean interior annotations (zero collisions with curves or arrows)
    ax_a.text(
        2.1, 9.38, "Ancestral env.",
        fontsize=6.4, fontweight="bold", color=GREY_DARK, ha="center", va="top", zorder=6,
    )
    ax_a.text(
        6.9, 9.75, "Novel / stress env.",
        fontsize=6.4, fontweight="bold", color=ORANGE_TXT, ha="center", va="top", zorder=6,
    )
    ax_a.text(
        2.05, 5.35, "Buffered cryptic\nvariation",
        fontsize=6.2, color=GREY_DARK, ha="center", va="center", zorder=6,
    )
    ax_a.annotate(
        "",
        xy=(2.05, 3.22),
        xytext=(2.05, 4.55),
        arrowprops=dict(arrowstyle="-|>", color=GREY_DARK, lw=0.75, mutation_scale=7.0),
        zorder=5,
    )
    ax_a.text(
        2.1, 1.28, "Ancestral\nreaction norm",
        fontsize=6.2, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=6,
    )
    ax_a.text(
        7.05, 1.55, "Cryptic genetic\nvariation exposed",
        fontsize=6.2, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=6,
    )
    ax_a.annotate(
        "",
        xy=(7.20, 3.25),
        xytext=(7.05, 2.30),
        arrowprops=dict(arrowstyle="-|>", color=ORANGE_TXT, lw=0.75, mutation_scale=7.0),
        zorder=5,
    )
    ax_a.text(
        5.55, 7.25, "Plasticity\nincrease",
        fontsize=6.2, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=6,
    )
    ax_a.text(
        7.82, 7.25, "Selection",
        fontsize=6.2, fontweight="bold", color=GREEN_TXT, ha="left", va="center", zorder=6,
    )

    ax_a.set_xticks((2.1, 7.1))
    ax_a.set_xticklabels(("Ancestral", "Novel / stress"))
    ax_a.set_yticks((2.4, 8.4))
    ax_a.set_yticklabels(("Low", "High"))
    ax_a.set_xlabel("Environmental gradient", labelpad=5.0)
    ax_a.set_ylabel("Phenotypic trait value", labelpad=4.0)

    # ------------------------------------------------------------------
    # Panel b: Genetic accommodation, genetic assimilation & shifted threshold
    # ------------------------------------------------------------------
    ax_b.set_title("Accommodation, assimilation & threshold shift", fontsize=8.0, fontweight="bold", loc="left", pad=10.0, color=INK)
    ax_b.set_xlim(0.0, 10.0)
    ax_b.set_ylim(0.0, 10.0)
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)

    # Shaded single-assay window
    ax_b.axvspan(6.8, 9.5, color=BLUE_BG, alpha=0.58, zorder=0)
    ax_b.axvline(6.8, color=BLUE_DARK, lw=0.65, ls=":", zorder=1)
    ax_b.axvline(9.5, color=BLUE_DARK, lw=0.65, ls=":", zorder=1)
    ax_b.text(
        8.15, 0.32, "Single assay\nwindow",
        fontsize=6.1, fontweight="bold", color=BLUE_DARK, ha="center", va="bottom", zorder=6,
    )

    x_b = np.linspace(0.35, 9.65, 240)

    # 1. Ancestral reaction norm (dashed grey, gentle slope)
    y_anc_b = 2.05 + 0.23 * x_b
    ax_b.plot(x_b, y_anc_b, color=GREY_TXT, lw=1.25, ls="--", zorder=2)

    # 2. Genetic assimilation (blue solid: fixed high expression across wide range)
    y_assim = 8.92 + 0.014 * x_b
    ax_b.plot(x_b, y_assim, color=BLUE, lw=1.9, zorder=4)

    # 3. Shifted induction threshold (red dash-dot: high in assay window, drops across wider range)
    y_shift = 2.05 + 6.08 / (1.0 + np.exp(-3.1 * (x_b - 3.05)))
    ax_b.plot(x_b, y_shift, color=RED, lw=1.8, ls="-.", zorder=5)

    # 4. Genetic accommodation / polyphenism (green solid: refined steep switch)
    y_accom = 1.30 + 6.15 / (1.0 + np.exp(-3.1 * (x_b - 4.85)))
    ax_b.plot(x_b, y_accom, color=GREEN, lw=1.85, zorder=4)

    # Direct curve labels positioned in pure whitespace (zero curve or line collisions)
    ax_b.text(
        0.38, 9.25, r"Genetic assimilation (fixed; $\it{D.\ melanogaster}$)",
        fontsize=6.15, fontweight="bold", color=BLUE_DARK, ha="left", va="bottom", zorder=6,
    )
    ax_b.text(
        0.30, 6.25, "Shifted threshold\n" + r"($\it{C.\ remanei}$)",
        fontsize=6.15, fontweight="bold", color=RED_TXT, ha="left", va="center", zorder=6,
    )
    ax_b.annotate(
        "",
        xy=(2.90, 5.05),
        xytext=(2.18, 5.65),
        arrowprops=dict(arrowstyle="-|>", color=RED_TXT, lw=0.75, mutation_scale=7.0),
        zorder=5,
    )
    ax_b.text(
        5.32, 2.35, "Genetic accommodation\n" + r"(polyphenism; $\it{M.\ sexta}$)",
        fontsize=6.1, fontweight="bold", color=GREEN_TXT, ha="left", va="center", zorder=6,
    )
    ax_b.annotate(
        "",
        xy=(4.82, 3.85),
        xytext=(5.26, 2.85),
        arrowprops=dict(arrowstyle="-|>", color=GREEN_TXT, lw=0.75, mutation_scale=7.0),
        zorder=5,
    )
    ax_b.text(
        9.38, 4.72, "Ancestral norm",
        fontsize=6.1, color=GREY_DARK, ha="right", va="bottom", zorder=6,
    )
    ax_b.text(
        8.15, 6.12, "Similar high\nexpression",
        fontsize=6.05, color=BLUE_DARK, ha="center", va="center", zorder=6,
    )
    ax_b.annotate(
        "",
        xy=(8.15, 7.32),
        xytext=(8.15, 6.68),
        arrowprops=dict(arrowstyle="-|>", color=BLUE_DARK, lw=0.7, mutation_scale=6.5),
        zorder=5,
    )

    ax_b.set_xticks((3.0, 8.15))
    ax_b.set_xticklabels(("Wider range", "Assay env."))
    ax_b.set_yticks((1.8, 8.9))
    ax_b.set_yticklabels(("Low", "High"))
    ax_b.set_xlabel("Environmental gradient (wide range)", labelpad=5.0)
    ax_b.set_ylabel("Trait expression", labelpad=4.0)

    return fig


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig = build_figure()
    out_path = os.path.join(outdir, "fig45_1_plasticity_first_accommodation")
    check_and_save(fig, out_path)
    plt.close(fig)


if __name__ == "__main__":
    main()