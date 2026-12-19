# FILE: fig46_3_parent_of_origin_imprinting.py
"""Figure 46.3: Parent-of-origin expression in mammalian tissues and flowering-plant endosperm.

Schematic diagram and published locus-count summary drawn strictly from
Chapter 46 concepts and cited surveys (33 mouse and 45 human developmental
stages, GTEx 1,582 samples from 178 adults, canonical Igf2/Igf2r loci, partial
parental bias, and triploid 2m:1p endosperm counts in Arabidopsis thaliana,
maize B73 x Mo17, and rice Nipponbare x 93-11).
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse, Rectangle
from matplotlib.colors import to_rgba

SEED = 20261126
MM = 1.0 / 25.4

# House color palette (STYLE_SPEC_batch6_v1.md)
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
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"
DARK_TXT = "#1A1A1A"
WHITE = "#FFFFFF"


def _rel_luminance(rgb):
    """Compute WCAG 2.1 relative luminance for an (r, g, b) triple in 0..1."""
    r_val, g_val, b_val = rgb
    lin = tuple(
        c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
        for c in (r_val, g_val, b_val)
    )
    lr, lg, lb = lin
    return 0.2126 * lr + 0.7152 * lg + 0.0722 * lb


def _blend_on_white(rgba):
    """Alpha-composite an RGBA tuple onto solid white."""
    r_val, g_val, b_val, a_val = rgba
    return (
        r_val * a_val + (1.0 - a_val),
        g_val * a_val + (1.0 - a_val),
        b_val * a_val + (1.0 - a_val),
    )


def _contrast_ratio(fg_color, bg_color):
    """Return WCAG contrast ratio between foreground and background colors."""
    fg_rgb = _blend_on_white(to_rgba(fg_color))
    bg_rgb = _blend_on_white(to_rgba(bg_color))
    l1 = _rel_luminance(fg_rgb)
    l2 = _rel_luminance(bg_rgb)
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _infer_bg_color(txt, bg_regions, renderer):
    """Determine effective background color for a text artist."""
    bbox_patch = txt.get_bbox_patch()
    if bbox_patch is not None:
        fc = bbox_patch.get_facecolor()
        r_val, g_val, b_val, a_val = fc
        if a_val > 0.05:
            return (r_val, g_val, b_val, a_val)

    tb = txt.get_window_extent(renderer=renderer)
    cx = 0.5 * (tb.x0 + tb.x1)
    cy = 0.5 * (tb.y0 + tb.y1)
    best_bg = WHITE
    best_z = -1e9
    for patch, color in bg_regions:
        pb = patch.get_window_extent(renderer=renderer)
        if pb.x0 <= cx <= pb.x1 and pb.y0 <= cy <= pb.y1:
            z = patch.get_zorder()
            if z >= best_z:
                best_z = z
                best_bg = color
    return best_bg


def check_and_save(fig, path_noext, bg_regions=None):
    """Automated layout, font, contrast, and frame gate; saves PNG and SVG."""
    if bg_regions is None:
        bg_regions = ()

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.canvas.get_width_height()

    errors = []
    seen = set()
    text_items = []

    def _collect(artist, parent_ax=None, is_annotation=False):
        if artist is None or id(artist) in seen:
            return
        seen.add(id(artist))
        if not artist.get_visible():
            return
        content = artist.get_text().strip()
        if not content:
            return
        text_items.append((artist, parent_ax, is_annotation))

    for t in fig.texts:
        _collect(t, None, False)

    for ax in fig.axes:
        _collect(ax.title, ax, False)
        _collect(ax.xaxis.label, ax, False)
        _collect(ax.yaxis.label, ax, False)
        if ax.axison:
            for tick_t in ax.get_xticklabels():
                _collect(tick_t, ax, False)
            for tick_t in ax.get_yticklabels():
                _collect(tick_t, ax, False)
        for t in ax.texts:
            _collect(t, ax, ax.axison)
        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for t in leg.get_texts():
                _collect(t, ax, False)

    checked_boxes = []
    for txt, parent_ax, is_annotation in text_items:
        content = txt.get_text().replace("\n", " | ")
        fsize = txt.get_fontsize()
        if fsize < 6.0 - 1e-6:
            errors.append(f"Font < 6.0 pt ({fsize:.2f}): {content}")

        bg_col = _infer_bg_color(txt, bg_regions, renderer)
        cr = _contrast_ratio(txt.get_color(), bg_col)
        if cr < 4.5:
            errors.append(f"WCAG contrast {cr:.2f} < 4.5: {content}")

        tb = txt.get_window_extent(renderer=renderer)
        if tb.x0 < 2.0 or tb.y0 < 2.0 or tb.x1 > fig_w - 2.0 or tb.y1 > fig_h - 2.0:
            errors.append(
                f"Text outside figure margin ({tb.x0:.1f},{tb.y0:.1f},{tb.x1:.1f},{tb.y1:.1f} vs {fig_w}x{fig_h}): {content}"
            )

        if is_annotation and parent_ax is not None:
            ax_box = parent_ax.get_window_extent(renderer=renderer)
            cx = 0.5 * (tb.x0 + tb.x1)
            cy = 0.5 * (tb.y0 + tb.y1)
            if ax_box.x0 <= cx <= ax_box.x1 and ax_box.y0 <= cy <= ax_box.y1:
                if (
                    tb.x0 < ax_box.x0 + 1.0
                    or tb.y0 < ax_box.y0 + 1.0
                    or tb.x1 > ax_box.x1 - 1.0
                    or tb.y1 > ax_box.y1 - 1.0
                ):
                    errors.append(f"Annotation crosses data axes frame: {content}")

        checked_boxes.append((tb, content))

    n_boxes = len(checked_boxes)
    for i in range(n_boxes):
        b_i, c_i = checked_boxes[i]
        for j in range(i + 1, n_boxes):
            b_j, c_j = checked_boxes[j]
            ox = min(b_i.x1, b_j.x1) - max(b_i.x0, b_j.x0)
            oy = min(b_i.y1, b_j.y1) - max(b_i.y0, b_j.y0)
            if ox > 1.5 and oy > 1.5:
                errors.append(f"Text overlap ({ox:.1f}x{oy:.1f} px): '{c_i}' vs '{c_j}'")

    if errors:
        raise RuntimeError("Figure gate failed:\n  - " + "\n  - ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    plt.close(fig)


def build_figure():
    """Construct Figure 46.3."""
    _ = np.random.default_rng(SEED)

    plt.rcParams.update({
        "font.family": ("Liberation Sans", "DejaVu Sans"),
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

    fig = plt.figure(figsize=(160.0 * MM, 88.0 * MM), facecolor=WHITE)
    bg_regions = []

    # Panel labels
    fig.text(0.012, 0.935, "a", fontsize=10.0, fontweight="bold", va="bottom", color=DARK_TXT)
    fig.text(0.504, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", color=DARK_TXT)

    # =========================================================================
    # PANEL (a) — Mammalian tissues: canonical Igf2/Igf2r, partial bias, surveys
    # =========================================================================
    ax_a = fig.add_axes((0.016, 0.022, 0.472, 0.910))
    ax_a.set_xlim(-0.15, 10.15)
    ax_a.set_ylim(-0.15, 10.15)
    ax_a.axis("off")

    ax_a.text(
        5.0, 9.76, "Mammalian parent-of-origin expression",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=DARK_TXT,
    )

    # Top container: Canonical reciprocal loci (Igf2 vs Igf2r)
    canon_box = FancyBboxPatch(
        (0.15, 5.95), 9.70, 3.32,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=GREY_BG, edgecolor=GREY_BAND, lw=0.75, zorder=1,
    )
    ax_a.add_patch(canon_box)
    bg_regions.append((canon_box, GREY_BG))

    ax_a.text(
        5.0, 9.02, "Canonical prenatal-growth conflict loci",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=DARK_TXT, zorder=3,
    )

    # Locus column headers
    ax_a.text(3.95, 8.54, "Igf2  (PEG)", ha="center", va="center", fontsize=6.3, fontweight="bold", fontstyle="italic", color=BLUE_TXT, zorder=3)
    ax_a.text(7.70, 8.54, "Igf2r  (MEG)", ha="center", va="center", fontsize=6.3, fontweight="bold", fontstyle="italic", color=RED_TXT, zorder=3)

    # Maternal chromosome track (y = 7.90) — status labels sit cleanly below line
    ax_a.text(0.42, 7.90, "Maternal\nallele", ha="left", va="center", fontsize=6.0, fontweight="bold", color=RED_TXT, zorder=3)
    ax_a.plot((2.10, 9.40), (7.90, 7.90), color=RED, lw=2.0, solid_capstyle="round", zorder=2)

    # Igf2 silenced on maternal
    ax_a.add_patch(Rectangle((3.10, 7.73), 1.70, 0.34, facecolor=WHITE, edgecolor=GREY_TXT, lw=0.8, zorder=3))
    ax_a.plot((3.80, 4.10), (7.80, 8.00), color=RED_TXT, lw=1.0, zorder=4)
    ax_a.plot((3.80, 4.10), (8.00, 7.80), color=RED_TXT, lw=1.0, zorder=4)
    ax_a.text(3.95, 7.45, "Silenced", ha="center", va="center", fontsize=6.0, color=GREY_TXT, zorder=3)

    # Igf2r active on maternal
    ax_a.add_patch(Rectangle((6.85, 7.73), 1.70, 0.34, facecolor=RED_BG, edgecolor=RED, lw=0.9, zorder=3))
    ax_a.plot((7.05, 7.05), (8.07, 8.30), color=RED_TXT, lw=0.9, zorder=4)
    ax_a.add_patch(FancyArrowPatch(
        (7.05, 8.30), (7.80, 8.30), arrowstyle="-|>", mutation_scale=6.5, color=RED_TXT, lw=0.9, zorder=4,
    ))
    ax_a.text(7.70, 7.45, "Active", ha="center", va="center", fontsize=6.0, fontweight="bold", color=RED_TXT, zorder=3)

    # Paternal chromosome track (y = 6.62) — status labels sit cleanly below line
    ax_a.text(0.42, 6.62, "Paternal\nallele", ha="left", va="center", fontsize=6.0, fontweight="bold", color=BLUE_TXT, zorder=3)
    ax_a.plot((2.10, 9.40), (6.62, 6.62), color=BLUE, lw=2.0, solid_capstyle="round", zorder=2)

    # Igf2 active on paternal
    ax_a.add_patch(Rectangle((3.10, 6.45), 1.70, 0.34, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.9, zorder=3))
    ax_a.plot((3.30, 3.30), (6.79, 7.02), color=BLUE_TXT, lw=0.9, zorder=4)
    ax_a.add_patch(FancyArrowPatch(
        (3.30, 7.02), (4.05, 7.02), arrowstyle="-|>", mutation_scale=6.5, color=BLUE_TXT, lw=0.9, zorder=4,
    ))
    ax_a.text(3.95, 6.18, "Active", ha="center", va="center", fontsize=6.0, fontweight="bold", color=BLUE_TXT, zorder=3)

    # Igf2r silenced on paternal
    ax_a.add_patch(Rectangle((6.85, 6.45), 1.70, 0.34, facecolor=WHITE, edgecolor=GREY_TXT, lw=0.8, zorder=3))
    ax_a.plot((7.55, 7.85), (6.52, 6.72), color=BLUE_TXT, lw=1.0, zorder=4)
    ax_a.plot((7.55, 7.85), (6.72, 6.52), color=BLUE_TXT, lw=1.0, zorder=4)
    ax_a.text(7.70, 6.18, "Silenced", ha="center", va="center", fontsize=6.0, color=GREY_TXT, zorder=3)

    # Middle tier: Expression-bias spectrum (monoallelic vs partial bias)
    ax_a.text(
        5.0, 5.52, "Allelic expression spectrum (monoallelic vs partial bias)",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=DARK_TXT,
    )

    seg_specs = (
        (0.25, 1.60, RED, WHITE, "100% M\n(MEG)"),
        (1.85, 2.40, RED_BG, RED_TXT, "Partial M bias"),
        (4.25, 1.50, GREY_LIGHT, DARK_TXT, "50 : 50\nBiallelic"),
        (5.75, 2.40, BLUE_BG, BLUE_TXT, "Partial P bias"),
        (8.15, 1.60, BLUE, WHITE, "100% P\n(PEG)"),
    )
    for sx, sw, fc, tc, lbl in seg_specs:
        rect = Rectangle((sx, 4.30), sw, 0.88, facecolor=fc, edgecolor=WHITE, lw=0.8, zorder=2)
        ax_a.add_patch(rect)
        bg_regions.append((rect, fc))
        ax_a.text(
            sx + 0.5 * sw, 4.74, lbl,
            ha="center", va="center", fontsize=6.0, fontweight="bold", color=tc, linespacing=1.15, zorder=3,
        )

    ax_a.text(
        5.0, 3.80,
        "Mouse brain (>1,300 biased loci) & cerebellum (160 transcripts)\npredominantly exhibit partial parental bias rather than full silencing.",
        ha="center", va="center", fontsize=6.0, color=GREY_TXT, linespacing=1.28,
    )

    # Bottom tier: Two mammalian multi-tissue survey summary boxes
    dev_box = FancyBboxPatch(
        (0.15, 0.14), 4.62, 3.06,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=GREY_BG, edgecolor=PURPLE, lw=0.85, zorder=1,
    )
    ax_a.add_patch(dev_box)
    bg_regions.append((dev_box, GREY_BG))

    hdr_dev = FancyBboxPatch(
        (0.24, 2.55), 4.44, 0.56,
        boxstyle="round,pad=0.04,rounding_size=0.18",
        facecolor=PURPLE, edgecolor=PURPLE, lw=0.5, zorder=2,
    )
    ax_a.add_patch(hdr_dev)
    bg_regions.append((hdr_dev, PURPLE))

    ax_a.text(
        2.46, 2.83, "Developmental atlas",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=WHITE, zorder=3,
    )
    ax_a.text(
        2.46, 1.34,
        "33 mouse & 45 human stages\nEnriched M\u2013P coexpressed pairs\nAccelerated divergence &\nelevated expression (conflict)",
        ha="center", va="center", fontsize=6.05, color=DARK_TXT, linespacing=1.38, zorder=3,
    )

    gtex_box = FancyBboxPatch(
        (5.23, 0.14), 4.62, 3.06,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=GREEN_BG, edgecolor=GREEN, lw=0.85, zorder=1,
    )
    ax_a.add_patch(gtex_box)
    bg_regions.append((gtex_box, GREEN_BG))

    hdr_gtex = FancyBboxPatch(
        (5.32, 2.55), 4.44, 0.56,
        boxstyle="round,pad=0.04,rounding_size=0.18",
        facecolor=GREEN_TXT, edgecolor=GREEN_TXT, lw=0.5, zorder=2,
    )
    ax_a.add_patch(hdr_gtex)
    bg_regions.append((hdr_gtex, GREEN_TXT))

    ax_a.text(
        7.54, 2.83, "Adult human GTEx",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=WHITE, zorder=3,
    )
    ax_a.text(
        7.54, 1.34,
        "1,582 samples (178 adults)\n42 tissue-specific genes\nMaternal IGF2 in adult brain\nNo global excess vs biallelic",
        ha="center", va="center", fontsize=6.05, color=DARK_TXT, linespacing=1.38, zorder=3,
    )

    # =========================================================================
    # PANEL (b) — Upper: Triploid endosperm (2m:1p) regulatory schematic
    # =========================================================================
    ax_b1 = fig.add_axes((0.508, 0.495, 0.480, 0.435))
    ax_b1.set_xlim(-0.15, 10.15)
    ax_b1.set_ylim(-0.15, 10.15)
    ax_b1.axis("off")

    ax_b1.text(
        5.0, 9.45, "Flowering-plant triploid endosperm (2m : 1p)",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=DARK_TXT,
    )

    # Seed cross-section diagram on left
    seed_outer = Ellipse((1.82, 4.45), 3.45, 7.60, facecolor=GREEN_BG, edgecolor=GREEN, lw=1.0, zorder=1)
    ax_b1.add_patch(seed_outer)
    bg_regions.append((seed_outer, GREEN_BG))

    ax_b1.text(
        1.82, 6.72, "Endosperm\n(2m : 1p)",
        ha="center", va="center", fontsize=6.2, fontweight="bold", color=GREEN_TXT, linespacing=1.18, zorder=3,
    )

    # 2 maternal (red) + 1 paternal (blue) chromosome bars inside endosperm
    ax_b1.add_patch(Rectangle((0.99, 4.55), 0.36, 1.15, facecolor=RED, edgecolor=WHITE, lw=0.5, zorder=3))
    ax_b1.add_patch(Rectangle((1.64, 4.55), 0.36, 1.15, facecolor=RED, edgecolor=WHITE, lw=0.5, zorder=3))
    ax_b1.add_patch(Rectangle((2.29, 4.55), 0.36, 1.15, facecolor=BLUE, edgecolor=WHITE, lw=0.5, zorder=3))
    ax_b1.text(1.17, 4.10, "m", ha="center", va="center", fontsize=6.0, fontweight="bold", color=RED_TXT, zorder=3)
    ax_b1.text(1.82, 4.10, "m", ha="center", va="center", fontsize=6.0, fontweight="bold", color=RED_TXT, zorder=3)
    ax_b1.text(2.47, 4.10, "p", ha="center", va="center", fontsize=6.0, fontweight="bold", color=BLUE_TXT, zorder=3)

    # Diploid embryo oval at base of seed
    emb_oval = Ellipse((1.82, 2.22), 2.15, 2.00, facecolor=WHITE, edgecolor=GREY_TXT, lw=0.8, zorder=2)
    ax_b1.add_patch(emb_oval)
    bg_regions.append((emb_oval, WHITE))
    ax_b1.text(
        1.82, 2.22, "Embryo\n(1m : 1p)",
        ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.18, zorder=3,
    )

    # Connector arrows to MEG and PEG mechanism boxes
    ax_b1.add_patch(FancyArrowPatch(
        (3.48, 5.75), (4.05, 6.65), arrowstyle="-|>", mutation_scale=7.5, color=RED_TXT, lw=0.95, zorder=3,
    ))
    ax_b1.add_patch(FancyArrowPatch(
        (3.48, 4.15), (4.05, 2.85), arrowstyle="-|>", mutation_scale=7.5, color=BLUE_TXT, lw=0.95, zorder=3,
    ))

    # MEG box
    meg_box = FancyBboxPatch(
        (4.15, 5.10), 5.70, 3.28,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=RED_BG, edgecolor=RED, lw=0.85, zorder=1,
    )
    ax_b1.add_patch(meg_box)
    bg_regions.append((meg_box, RED_BG))
    ax_b1.text(
        7.00, 7.62, "Maternally expressed genes (MEGs)",
        ha="center", va="center", fontsize=6.35, fontweight="bold", color=RED_TXT, zorder=3,
    )
    ax_b1.text(
        7.00, 6.18,
        "Maternal DNA demethylation near TE\nremnants activates maternal alleles",
        ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.35, zorder=3,
    )

    # PEG box
    peg_box = FancyBboxPatch(
        (4.15, 1.05), 5.70, 3.28,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=BLUE_BG, edgecolor=BLUE, lw=0.85, zorder=1,
    )
    ax_b1.add_patch(peg_box)
    bg_regions.append((peg_box, BLUE_BG))
    ax_b1.text(
        7.00, 3.58, "Paternally expressed genes (PEGs)",
        ha="center", va="center", fontsize=6.35, fontweight="bold", color=BLUE_TXT, zorder=3,
    )
    ax_b1.text(
        7.00, 2.12,
        "Maternal Polycomb (PRC2) repression\nsilences maternal copies; paternal active",
        ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.35, zorder=3,
    )

    # =========================================================================
    # PANEL (b) — Lower: Reported endosperm imprinted locus counts (data axes)
    # =========================================================================
    ax_b2 = fig.add_axes((0.688, 0.105, 0.294, 0.345))

    y_pos = np.array((3.0, 2.0, 1.0, 0.0))
    bar_h = 0.56

    # Bar 1: Rice (Nipponbare x 93-11): 262 endosperm candidates vs 3 embryo
    ax_b2.barh(3.0, 262.0, height=bar_h, color=GREEN, edgecolor=WHITE, lw=0.5, zorder=3)
    ax_b2.text(270.0, 3.0, "262 (vs 3 embryo)", ha="left", va="center", fontsize=6.05, fontweight="bold", color=GREEN_TXT, zorder=4)

    # Bar 2: Arabidopsis thaliana: >200 loci (mostly partial)
    ax_b2.barh(2.0, 200.0, height=bar_h, color=PURPLE, edgecolor=WHITE, lw=0.5, zorder=3)
    ax_b2.text(208.0, 2.0, ">200 (mostly partial)", ha="left", va="center", fontsize=6.05, fontweight="bold", color=PURPLE, zorder=4)

    # Bar 3: Maize B73 x Mo17 (>=179 coding + 38 lncRNAs)
    ax_b2.barh(1.0, 179.0, height=bar_h, color=ORANGE, edgecolor=WHITE, lw=0.5, zorder=3)
    ax_b2.barh(1.0, 38.0, left=179.0, height=bar_h, color=GREY_BAND, edgecolor=WHITE, lw=0.5, zorder=3)
    ax_b2.text(225.0, 1.0, "\u2265179 + 38 lncRNAs", ha="left", va="center", fontsize=6.05, fontweight="bold", color=ORANGE_TXT, zorder=4)

    # Bar 4: Maize B73 x Mo17 (100 putative: 54 MEG / 46 PEG)
    ax_b2.barh(0.0, 54.0, height=bar_h, color=RED, edgecolor=WHITE, lw=0.5, zorder=3)
    ax_b2.barh(0.0, 46.0, left=54.0, height=bar_h, color=BLUE, edgecolor=WHITE, lw=0.5, zorder=3)
    ax_b2.text(108.0, 0.0, "54 MEG / 46 PEG", ha="left", va="center", fontsize=6.05, fontweight="bold", color=DARK_TXT, zorder=4)

    ax_b2.set_yticks(y_pos)
    ax_b2.set_yticklabels((
        "Rice\n(Nipponbare \u00d7 93-11)",
        "A. thaliana",
        "Maize (B73 \u00d7 Mo17)\ncoding + lncRNA",
        "Maize (B73 \u00d7 Mo17)\nMEG / PEG split",
    ), fontsize=6.05)
    for tick_lbl in ax_b2.get_yticklabels():
        if tick_lbl.get_text() == "A. thaliana":
            tick_lbl.set_fontstyle("italic")

    ax_b2.set_xlim(0.0, 465.0)
    ax_b2.set_ylim(-0.55, 3.55)
    ax_b2.set_xticks((0, 100, 200, 300))
    ax_b2.set_xlabel("Reported endosperm imprinted loci", fontsize=7.0, labelpad=3)
    ax_b2.set_title("Reciprocal-cross endosperm surveys", fontsize=7.2, fontweight="bold", pad=4, color=DARK_TXT)
    ax_b2.spines["top"].set_visible(False)
    ax_b2.spines["right"].set_visible(False)
    ax_b2.tick_params(width=0.5, length=3)

    return fig, bg_regions


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig, bg_regions = build_figure()
    out_stem = os.path.join(outdir, "fig46_3_parent_of_origin_imprinting")
    check_and_save(fig, out_stem, bg_regions=bg_regions)


if __name__ == "__main__":
    main()