# FILE: fig61_4_sequence_to_function.py
"""
Chapter 61, Figure 61.4: Deep sequence-to-function prediction and
personal-transcriptome evaluation.

Schematic and illustrative comparison drawn from Chapter 61 concepts and cited
literature (refs 7, 84, 85, 86, 112, 113), not raw empirical data.

Panel (a): A long DNA sequence window (up to 100 kb in Enformer) entering a
deep neural network trained on reference functional genomics datasets (ENCODE,
Roadmap Epigenomics) to output predicted gene expression, chromatin
accessibility and enhancer-promoter interaction tracks.
Panel (b): Illustrative contrast between strong cross-gene reference
prediction and proximal promoter causal capture versus rapid loss of causal
distal-enhancer capture across medium to long genomic distances and weak
inter-individual personal-transcriptome prediction with frequent variant-effect
direction errors (e.g., 839 ROSMAP individuals).
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.colors as mcolors
from matplotlib.text import Text

SEED = 20261126
MM = 1.0 / 25.4

# Exact STYLE_SPEC palette
BLUE = "#1F72AE"
BLUE_TXT = "#145382"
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
BLACK = "#1A1A1A"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"

plt.rcParams.update({
    "font.family": ["Liberation Sans", "DejaVu Sans"],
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


def _rel_luminance(color):
    r, g, b = mcolors.to_rgb(color)
    channels = []
    for c in (r, g, b):
        if c <= 0.03928:
            channels.append(c / 12.92)
        else:
            channels.append(((c + 0.055) / 1.055) ** 2.4)
    lr, lg, lb = channels
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _blend_over_white(rgba):
    r, g, b, a = rgba
    return (r * a + (1.0 - a), g * a + (1.0 - a), b * a + (1.0 - a))


def _contrast_ratio(fg, bg):
    l1 = _rel_luminance(fg)
    l2 = _rel_luminance(bg)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _effective_bg_for_text(txt, renderer):
    bbox_patch = txt.get_bbox_patch()
    if bbox_patch is not None and bbox_patch.get_visible():
        fc = bbox_patch.get_facecolor()
        r, g, b, a = fc
        if a > 0.01:
            return _blend_over_white((r, g, b, a))

    ax = txt.axes
    if ax is not None:
        tb = txt.get_window_extent(renderer=renderer)
        cx = 0.5 * (tb.x0 + tb.x1)
        cy = 0.5 * (tb.y0 + tb.y1)
        best_z = -1e9
        best_bg = (1.0, 1.0, 1.0)
        for patch in ax.patches:
            if not patch.get_visible():
                continue
            fc = patch.get_facecolor()
            r, g, b, a = fc
            if a <= 0.01:
                continue
            if patch.get_zorder() >= txt.get_zorder():
                continue
            pb = patch.get_window_extent(renderer=renderer)
            if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
                if patch.get_zorder() >= best_z:
                    best_z = patch.get_zorder()
                    best_bg = _blend_over_white((r, g, b, a))
        return best_bg
    return (1.0, 1.0, 1.0)


def check_and_save(fig, path_noext):
    """Automated layout, font, WCAG contrast, bounds, frame, and overlap gate."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()

    errors = []
    visible_texts = []

    for txt in fig.findobj(match=Text):
        if not txt.get_visible():
            continue
        content = txt.get_text().strip()
        if not content:
            continue

        # 1. Minimum font size check (>= 6.0 pt)
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            errors.append(f"Font size {fs:.2f} pt < 6.0 pt: {content!r}")

        # 2. WCAG contrast ratio check (>= 4.5:1)
        fg = txt.get_color()
        bg = _effective_bg_for_text(txt, renderer)
        cr = _contrast_ratio(fg, bg)
        if cr < 4.5:
            errors.append(f"Low WCAG contrast {cr:.2f} (<4.5) for {content!r} fg={fg} bg={bg}")

        # 3. Inside figure bounds with >= 2 px margin
        tb = txt.get_window_extent(renderer=renderer)
        margin = 2.0
        if tb.x0 < margin or tb.y0 < margin or tb.x1 > fig_w - margin or tb.y1 > fig_h - margin:
            errors.append(
                f"Text out of bounds ({tb.x0:.1f},{tb.y0:.1f},{tb.x1:.1f},{tb.y1:.1f}) "
                f"vs ({fig_w},{fig_h}): {content!r}"
            )

        # 4. Data-axes annotation must not cross axes frame
        ax = txt.axes
        if ax is not None and ax.axison and txt in ax.texts:
            ab = ax.get_window_extent(renderer=renderer)
            if tb.x0 < ab.x0 - 0.5 or tb.x1 > ab.x1 + 0.5 or tb.y0 < ab.y0 - 0.5 or tb.y1 > ab.y1 + 0.5:
                errors.append(f"Annotation crosses data axes frame: {content!r}")

        visible_texts.append((content, tb))

    # 5. Pairwise text bounding-box overlap check
    n_txt = len(visible_texts)
    for i in range(n_txt):
        c1, b1 = visible_texts[i]
        for j in range(i + 1, n_txt):
            c2, b2 = visible_texts[j]
            ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
            oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ox > 1.0 and oy > 1.0:
                errors.append(
                    f"Text overlap ({ox:.1f}x{oy:.1f} px): {c1!r} vs {c2!r}"
                )

    if errors:
        raise RuntimeError("Figure gate failed:\n  - " + "\n  - ".join(errors))

    outdir = os.path.dirname(path_noext)
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def _add_box(ax, x, y, w, h, fc, ec, lw=0.9, ls="-", r=1.8, zorder=2):
    patch = mpatches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.35,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _add_arrow(ax, x0, y0, x1, y1, color=GREY_DARK, lw=1.0, ls="-", zorder=5):
    ax.annotate(
        "", xy=(x1, y1), xytext=(x0, y0),
        arrowprops=dict(arrowstyle="-|>,head_length=0.38,head_width=0.20",
                        color=color, lw=lw, linestyle=ls),
        zorder=zorder,
    )


def build_figure(outdir):
    rng = np.random.default_rng(SEED)
    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), facecolor="white")

    # Panel letters and aligned titles
    fig.text(0.012, 0.935, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.036, 0.938, "Long-range sequence-to-function architecture",
             fontsize=8.0, fontweight="bold", color=BLACK, va="bottom")

    fig.text(0.510, 0.935, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom")
    fig.text(0.534, 0.938, "Reference accuracy vs causal & personal benchmarks",
             fontsize=8.0, fontweight="bold", color=BLACK, va="bottom")

    # =========================================================================
    # PANEL (a): 100 kb DNA window -> Deep model -> Aligned regulatory tracks
    # =========================================================================
    ax_a = fig.add_axes((0.020, 0.035, 0.470, 0.880))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    # --- Top Card: 100 kb DNA input window ---
    _add_box(ax_a, 2.0, 74.0, 96.0, 23.0, GREY_BG, GREY_BAND, lw=0.75, zorder=1)
    ax_a.text(50.0, 93.6, "Input DNA sequence window (up to 100 kb in Enformer)",
              fontsize=6.6, fontweight="bold", color=BLACK, ha="center", va="center", zorder=4)

    # DNA backbone line (clean spacing between enhancer, promoter, and gene body)
    x_left, x_right = 8.0, 92.0
    x_enh = 22.0
    x_prom = 50.0
    x_gene_start = 60.0
    x_gene_end = 82.0
    y_dna = 82.8

    ax_a.plot((x_left, x_right), (y_dna, y_dna), color=GREY_DARK, lw=1.6, zorder=2)

    # Distal enhancer element
    enh_rect = mpatches.FancyBboxPatch(
        (x_enh - 5.2, y_dna - 2.3), 10.4, 4.6,
        boxstyle="round,pad=0.15,rounding_size=0.9",
        facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=1.0, zorder=3,
    )
    ax_a.add_patch(enh_rect)
    ax_a.text(x_enh, y_dna + 5.0, "Distal enhancer", fontsize=6.1, fontweight="bold",
              color=ORANGE_TXT, ha="center", va="center", zorder=4)

    # Proximal promoter element
    prom_rect = mpatches.FancyBboxPatch(
        (x_prom - 4.0, y_dna - 2.3), 8.0, 4.6,
        boxstyle="round,pad=0.15,rounding_size=0.9",
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=1.0, zorder=3,
    )
    ax_a.add_patch(prom_rect)
    ax_a.text(x_prom, y_dna + 5.0, "Promoter", fontsize=6.1, fontweight="bold",
              color=BLUE_TXT, ha="center", va="center", zorder=4)

    # Gene body
    gene_rect = mpatches.Rectangle(
        (x_gene_start, y_dna - 1.9), x_gene_end - x_gene_start, 3.8,
        facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.9, zorder=3,
    )
    ax_a.add_patch(gene_rect)
    ax_a.text(0.5 * (x_gene_start + x_gene_end), y_dna + 5.0, "Gene body", fontsize=6.1,
              fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)

    # Coordinate scale markers under DNA line
    for xc, clbl in ((x_left, "\u221250 kb"), (x_prom, "0 (TSS)"), (x_right, "+50 kb")):
        ax_a.plot((xc, xc), (y_dna - 3.2, y_dna - 4.8), color=GREY_DARK, lw=0.7, zorder=3)
        ax_a.text(xc, y_dna - 6.8, clbl, fontsize=6.0, color=GREY_DARK, ha="center", va="center", zorder=4)

    # Arrow down to neural network
    _add_arrow(ax_a, 50.0, 73.2, 50.0, 67.2, color=PURPLE, lw=1.2)

    # --- Middle Card: Deep Neural Network (full card width for clean inner padding) ---
    _add_box(ax_a, 2.0, 52.0, 96.0, 14.5, BLUE_BG, PURPLE, lw=1.15, zorder=2)
    ax_a.text(50.0, 62.0, "Deep sequence-to-function network (e.g., Enformer)",
              fontsize=6.7, fontweight="bold", color=PURPLE, ha="center", va="center", zorder=4)
    ax_a.text(50.0, 56.2, "Convolutions + long-range attention (ENCODE & Roadmap training)",
              fontsize=6.0, color=BLACK, ha="center", va="center", zorder=4)

    # Arrows down to output tracks
    _add_arrow(ax_a, 22.0, 51.3, 22.0, 45.8, color=BLUE, lw=1.0)
    _add_arrow(ax_a, 50.0, 51.3, 50.0, 45.8, color=GREEN_TXT, lw=1.0)
    _add_arrow(ax_a, 78.0, 51.3, 78.0, 45.8, color=ORANGE_TXT, lw=1.0)

    # --- Bottom Card: Three aligned predicted genomic tracks ---
    _add_box(ax_a, 2.0, 2.0, 96.0, 43.0, "white", GREY_BAND, lw=0.8, zorder=1)
    ax_a.text(5.0, 41.8, "Predicted output tracks (aligned to input window)",
              fontsize=6.5, fontweight="bold", color=BLACK, ha="left", va="center", zorder=4)

    # Vertical dashed guide lines aligning enhancer and promoter down through tracks
    # Segmented so the guide lines stop just outside each track title instead of crossing its letters.
    # Title bands (data coords): Gene expression 35.23-37.97, Chromatin accessibility 23.63-26.37,
    # Enhancer-promoter interaction 12.43-15.17. The orange line (x_enh) crosses all three titles;
    # the blue line (x_prom) passes just right of the third title, so it only gets a small gap there.
    for seg_lo, seg_hi in ((4.5, 11.9), (15.7, 23.1), (26.9, 34.7), (38.5, 38.8)):
        ax_a.plot((x_enh, x_enh), (seg_lo, seg_hi), color=ORANGE, lw=0.65, ls=":", zorder=2)
    for seg_lo, seg_hi in ((4.5, 11.9), (15.7, 38.8)):
        ax_a.plot((x_prom, x_prom), (seg_lo, seg_hi), color=BLUE, lw=0.65, ls=":", zorder=2)

    xs_grid = np.linspace(x_left, x_right, 220)

    # Track 1: Gene expression (peak at TSS/gene)
    y_t1 = 29.8
    expr_sig = (
        6.4 * np.exp(-0.5 * ((xs_grid - (x_prom + 2.5)) / 3.0) ** 2)
        + 2.4 * np.exp(-0.5 * ((xs_grid - (x_prom + 13.5)) / 6.0) ** 2)
        + 0.35
    )
    ax_a.fill_between(xs_grid, y_t1, y_t1 + expr_sig, facecolor=GREEN_BG, edgecolor=GREEN, lw=0.9, zorder=3)
    ax_a.plot((x_left, x_right), (y_t1, y_t1), color=GREY_BAND, lw=0.5, zorder=2)
    ax_a.text(x_left + 0.5, y_t1 + 6.8, "Gene expression", fontsize=6.1, fontweight="bold",
              color=GREEN_TXT, ha="left", va="center", zorder=4)

    # Track 2: Chromatin accessibility (peaks at enhancer + promoter)
    y_t2 = 17.8
    chrom_sig = (
        5.6 * np.exp(-0.5 * ((xs_grid - x_enh) / 2.6) ** 2)
        + 6.0 * np.exp(-0.5 * ((xs_grid - x_prom) / 2.8) ** 2)
        + 1.3 * np.exp(-0.5 * ((xs_grid - 83.0) / 3.0) ** 2)
        + 0.25
    )
    ax_a.fill_between(xs_grid, y_t2, y_t2 + chrom_sig, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.9, zorder=3)
    ax_a.plot((x_left, x_right), (y_t2, y_t2), color=GREY_BAND, lw=0.5, zorder=2)
    ax_a.text(x_left + 0.5, y_t2 + 7.2, "Chromatin accessibility", fontsize=6.1, fontweight="bold",
              color=BLUE_TXT, ha="left", va="center", zorder=4)

    # Track 3: Enhancer-promoter interaction arc
    y_t3 = 5.0
    ax_a.plot((x_left, x_right), (y_t3, y_t3), color=GREY_BAND, lw=0.6, zorder=2)
    t_arc = np.linspace(0.0, np.pi, 100)
    arc_x = 0.5 * (x_enh + x_prom) - 0.5 * (x_prom - x_enh) * np.cos(t_arc)
    arc_y = y_t3 + 6.2 * np.sin(t_arc)
    ax_a.plot(arc_x, arc_y, color=ORANGE, lw=1.6, zorder=4)
    ax_a.scatter((x_enh, x_prom), (y_t3, y_t3), s=18, color=ORANGE, edgecolor="white", lw=0.4, zorder=5)
    ax_a.text(x_left + 0.5, y_t3 + 8.8, "Enhancer\u2013promoter interaction", fontsize=6.1,
              fontweight="bold", color=ORANGE_TXT, ha="left", va="center", zorder=4)

    # =========================================================================
    # PANEL (b): Top = Distal enhancer causal capture vs distance (illustrative)
    #            Bottom = Reference cross-gene vs Personal inter-individual
    # =========================================================================

    # --- Top subplot of Panel (b): Illustrative causal capture vs distance ---
    ax_b1 = fig.add_axes((0.580, 0.615, 0.388, 0.290))
    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)

    dist = np.linspace(0.0, 1.0, 200)
    causal_curve = 0.88 * np.exp(-5.4 * dist) + 0.07

    ax_b1.axvspan(0.0, 0.18, color=GREEN_BG, alpha=0.95, zorder=0)
    ax_b1.axvspan(0.35, 1.0, color=RED_BG, alpha=0.65, zorder=0)

    ax_b1.plot(dist, causal_curve, color=BLUE, lw=1.8, zorder=3)
    ax_b1.fill_between(dist, 0.0, causal_curve, color=BLUE_BG, alpha=0.45, zorder=2)

    ax_b1.set_xlim(0.0, 1.0)
    ax_b1.set_ylim(0.0, 1.08)
    ax_b1.set_xticks((0.09, 0.48, 0.85))
    ax_b1.set_xticklabels(("Promoter", "Medium", "Distal (~100 kb)"), fontsize=6.3)
    ax_b1.set_yticks((0.12, 0.92))
    ax_b1.set_yticklabels(("Low", "High"), fontsize=6.3)
    ax_b1.set_ylabel("Causal capture\n(illustrative)", fontsize=6.6, color=BLACK)
    ax_b1.set_xlabel("Enhancer\u2013promoter distance (perturbation benchmark)", fontsize=6.5, color=BLACK, labelpad=2.0)

    ax_b1.text(0.22, 0.89, "Proximal promoter\ndeterminants captured",
               fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="left", va="center", linespacing=1.15)
    ax_b1.text(0.675, 0.50, "Distal enhancers missed\n(rising class imbalance)",
               fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", linespacing=1.15)
    ax_b1.annotate(
        "", xy=(0.12, 0.72), xytext=(0.21, 0.84),
        arrowprops=dict(arrowstyle="-|>,head_length=0.28,head_width=0.15", color=GREEN_TXT, lw=0.8),
        zorder=4,
    )

    # --- Bottom-left subplot of Panel (b): Cross-gene (reference genome) ---
    ax_b2 = fig.add_axes((0.580, 0.118, 0.168, 0.280))
    ax_b2.spines["top"].set_visible(False)
    ax_b2.spines["right"].set_visible(False)

    n_pts = 36
    x_ref = rng.uniform(-1.2, 1.2, size=n_pts)
    y_ref = 0.86 * x_ref + rng.normal(0.0, 0.20, size=n_pts)
    ax_b2.plot((-1.35, 1.35), (-1.35, 1.35), color=GREY_BAND, lw=0.8, ls="--", zorder=1)
    ax_b2.scatter(x_ref, y_ref, s=11, color=BLUE, alpha=0.82, edgecolors="none", zorder=3)
    ax_b2.set_xlim(-1.45, 1.45)
    ax_b2.set_ylim(-1.45, 1.45)
    ax_b2.set_xticks(())
    ax_b2.set_yticks(())
    ax_b2.set_title("Cross-gene\n(reference DNA)", fontsize=6.5, fontweight="bold",
                    color=BLUE_TXT, pad=3.0, linespacing=1.12)
    ax_b2.set_xlabel("Observed expr.", fontsize=6.3, color=BLACK, labelpad=2.5)
    ax_b2.set_ylabel("Predicted", fontsize=6.4, color=BLACK, labelpad=2.5)
    ax_b2.text(-1.32, 1.28, "Strong\nconcordance", fontsize=6.0, fontweight="bold",
               color=BLUE_TXT, ha="left", va="top", linespacing=1.12)

    # --- Bottom-right subplot of Panel (b): Across individuals (personal genomes) ---
    ax_b3 = fig.add_axes((0.800, 0.118, 0.168, 0.280))
    ax_b3.spines["top"].set_visible(False)
    ax_b3.spines["right"].set_visible(False)

    ax_b3.add_patch(mpatches.Rectangle((-1.45, 0.0), 1.45, 1.45, facecolor=RED_BG, edgecolor="none", alpha=0.75, zorder=0))
    ax_b3.add_patch(mpatches.Rectangle((0.0, -1.45), 1.45, 1.45, facecolor=RED_BG, edgecolor="none", alpha=0.75, zorder=0))
    ax_b3.axhline(0.0, color=GREY_BAND, lw=0.65, ls=":", zorder=1)
    ax_b3.axvline(0.0, color=GREY_BAND, lw=0.65, ls=":", zorder=1)

    x_ind = rng.normal(0.0, 0.62, size=n_pts)
    y_ind = 0.08 * x_ind + rng.normal(0.0, 0.56, size=n_pts)
    x_ind = np.clip(x_ind, -1.25, 1.25)
    y_ind = np.clip(y_ind, -1.25, 1.25)
    # Keep upper-left annotation zone clear of stylized scatter dots
    clear_mask = ~((x_ind < 0.05) & (y_ind > 0.62))
    x_ind = x_ind[clear_mask]
    y_ind = y_ind[clear_mask]
    wrong_sign = (x_ind * y_ind) < 0.0
    ax_b3.scatter(x_ind[~wrong_sign], y_ind[~wrong_sign], s=11, color=GREY_DARK,
                  alpha=0.75, edgecolors="none", zorder=3)
    ax_b3.scatter(x_ind[wrong_sign], y_ind[wrong_sign], s=13, color=RED,
                  alpha=0.88, edgecolors="none", zorder=4)

    ax_b3.set_xlim(-1.45, 1.45)
    ax_b3.set_ylim(-1.45, 1.45)
    ax_b3.set_xticks(())
    ax_b3.set_yticks(())
    ax_b3.set_title("Personal genomes\n(e.g., 839 ROSMAP)", fontsize=6.5, fontweight="bold",
                    color=RED_TXT, pad=3.0, linespacing=1.12)
    ax_b3.set_xlabel("Observed variant", fontsize=6.3, color=BLACK, labelpad=2.5)
    ax_b3.set_ylabel("Predicted", fontsize=6.4, color=BLACK, labelpad=2.5)
    ax_b3.text(-1.32, 1.32, "Wrong sign\n(direction)", fontsize=6.0, fontweight="bold",
               color=RED_TXT, ha="left", va="top", linespacing=1.12)

    # Compact italic disclaimer note under Panel (b)
    fig.text(0.774, 0.022, "Illustrative schematics (not raw empirical data)",
             fontsize=6.0, style="italic", color=GREY_DARK, ha="center", va="bottom")

    out_path = os.path.join(outdir, "fig61_4_sequence_to_function")
    check_and_save(fig, out_path)


if __name__ == "__main__":
    idx_arg = 1
    out_dir = sys.argv[idx_arg] if len(sys.argv) > 1 else "."
    os.makedirs(out_dir, exist_ok=True)
    build_figure(out_dir)