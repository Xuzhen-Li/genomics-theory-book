# FILE: fig46_4_crispr_homing_gene_drive.py
"""Figure 46.4: Cycle of a CRISPR-Cas9 homing gene drive and resistance formation.

Schematic diagram drawn strictly from Chapter 46 concepts and cited literature
(germline Cas9/gRNA cleavage, HDR copying, super-Mendelian transmission of
91.4-99.6% in Anopheles gambiae constructs, doublesex cage suppression in
7-11 generations, NHEJ and maternal-deposition resistance alleles, and
mitigation/confinement strategies including conserved-site targeting, gRNA
multiplexing, split/synthetic target-site drives, and toxin-antidote designs;
not raw empirical data).
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Polygon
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
    """Construct Figure 46.4."""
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
    fig.text(0.506, 0.935, "b", fontsize=10.0, fontweight="bold", va="bottom", color=DARK_TXT)

    # =========================================================================
    # PANEL (a) — Germline CRISPR-Cas9 homing drive cycle & population outcomes
    # =========================================================================
    ax_a = fig.add_axes((0.016, 0.020, 0.472, 0.912))
    ax_a.set_xlim(-0.15, 10.15)
    ax_a.set_ylim(-0.15, 10.15)
    ax_a.axis("off")

    ax_a.text(
        5.0, 9.78, "CRISPR-Cas9 homing gene-drive cycle",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=DARK_TXT,
    )

    # Stage 1: Germline heterozygote & cleavage
    s1_box = FancyBboxPatch(
        (0.15, 7.28), 9.70, 2.02,
        boxstyle="round,pad=0.08,rounding_size=0.22",
        facecolor=GREY_BG, edgecolor=GREY_BAND, lw=0.75, zorder=1,
    )
    ax_a.add_patch(s1_box)
    bg_regions.append((s1_box, GREY_BG))

    ax_a.text(
        5.0, 9.04, "1. Germline heterozygote & target cleavage",
        ha="center", va="center", fontsize=6.5, fontweight="bold", color=DARK_TXT, zorder=3,
    )

    # Drive chromosome (top track)
    ax_a.text(0.40, 8.44, "Drive", ha="left", va="center", fontsize=6.0, fontweight="bold", color=BLUE_TXT, zorder=3)
    ax_a.plot((1.85, 8.55), (8.44, 8.44), color=BLUE, lw=2.2, solid_capstyle="round", zorder=2)
    drive_cas = Rectangle((3.65, 8.20), 3.10, 0.48, facecolor=BLUE, edgecolor=WHITE, lw=0.7, zorder=3)
    ax_a.add_patch(drive_cas)
    bg_regions.append((drive_cas, BLUE))
    ax_a.text(5.20, 8.44, "Cas9 + gRNA", ha="center", va="center", fontsize=6.0, fontweight="bold", color=WHITE, zorder=4)

    # Cleavage arrow from Cas9+gRNA to wild-type receiver chromosome
    ax_a.add_patch(FancyArrowPatch(
        (5.20, 8.17), (5.20, 7.75), arrowstyle="-|>", mutation_scale=6.5, color=RED_TXT, lw=1.0, zorder=4,
    ))
    ax_a.text(5.55, 7.98, "DSB cleavage", ha="left", va="center", fontsize=6.0, fontweight="bold", color=RED_TXT, zorder=4)

    # Wild-type receiver chromosome (split at target site)
    ax_a.text(0.40, 7.56, "Receiver", ha="left", va="center", fontsize=6.0, fontweight="bold", color=GREY_TXT, zorder=3)
    ax_a.plot((1.85, 4.92), (7.56, 7.56), color=GREY_TXT, lw=2.2, solid_capstyle="round", zorder=2)
    ax_a.plot((5.48, 8.55), (7.56, 7.56), color=GREY_TXT, lw=2.2, solid_capstyle="round", zorder=2)
    ax_a.plot((5.04, 5.36), (7.44, 7.68), color=RED, lw=1.0, zorder=4)
    ax_a.plot((5.04, 5.36), (7.68, 7.44), color=RED, lw=1.0, zorder=4)

    # Arrow Stage 1 -> Stage 2
    ax_a.add_patch(FancyArrowPatch(
        (5.0, 7.20), (5.0, 6.66), arrowstyle="-|>", mutation_scale=8.0, color=BLUE, lw=1.1, zorder=3,
    ))
    ax_a.text(5.35, 6.94, "Homology-directed repair (HDR)", ha="left", va="center", fontsize=6.0, fontweight="bold", color=BLUE_TXT, zorder=3)

    # Stage 2: HDR copying (homozygous germline)
    s2_box = FancyBboxPatch(
        (0.15, 4.92), 9.70, 1.66,
        boxstyle="round,pad=0.08,rounding_size=0.22",
        facecolor=BLUE_BG, edgecolor=BLUE, lw=0.85, zorder=1,
    )
    ax_a.add_patch(s2_box)
    bg_regions.append((s2_box, BLUE_BG))

    ax_a.text(
        5.0, 6.32, "2. Drive copied onto receiver chromosome",
        ha="center", va="center", fontsize=6.5, fontweight="bold", color=BLUE_TXT, zorder=3,
    )
    for y_tr in (5.84, 5.26):
        ax_a.plot((1.85, 8.55), (y_tr, y_tr), color=BLUE, lw=2.2, solid_capstyle="round", zorder=2)
        c_rec = Rectangle((3.65, y_tr - 0.21), 3.10, 0.42, facecolor=BLUE, edgecolor=WHITE, lw=0.6, zorder=3)
        ax_a.add_patch(c_rec)
        bg_regions.append((c_rec, BLUE))
        ax_a.text(5.20, y_tr, "Cas9 + gRNA", ha="center", va="center", fontsize=6.0, fontweight="bold", color=WHITE, zorder=4)
    ax_a.text(0.40, 5.84, "Drive", ha="left", va="center", fontsize=6.0, fontweight="bold", color=BLUE_TXT, zorder=3)
    ax_a.text(0.40, 5.26, "Copied", ha="left", va="center", fontsize=6.0, fontweight="bold", color=BLUE_TXT, zorder=3)

    # Arrow Stage 2 -> Stage 3
    ax_a.add_patch(FancyArrowPatch(
        (5.0, 4.84), (5.0, 4.38), arrowstyle="-|>", mutation_scale=8.0, color=GREEN_TXT, lw=1.1, zorder=3,
    ))

    # Stage 3: Super-Mendelian inheritance bar inside green container
    s3_box = FancyBboxPatch(
        (0.15, 2.52), 9.70, 1.78,
        boxstyle="round,pad=0.08,rounding_size=0.22",
        facecolor=GREEN_BG, edgecolor=GREEN, lw=0.85, zorder=1,
    )
    ax_a.add_patch(s3_box)
    bg_regions.append((s3_box, GREEN_BG))

    ax_a.text(
        5.0, 4.04, "3. Super-Mendelian gamete inheritance",
        ha="center", va="center", fontsize=6.5, fontweight="bold", color=GREEN_TXT, zorder=3,
    )

    # Proportional inheritance gauge (0-50% Mendelian grey baseline; 50-91.4% green; 91.4-99.6% dark green)
    gx0 = 0.65
    gw = 8.70
    gy = 3.24
    gh = 0.44
    x50 = gx0 + 0.50 * gw
    bar_lo = gx0 + 0.914 * gw
    bar_hi = gx0 + 0.996 * gw

    ax_a.add_patch(Rectangle((gx0, gy), gw, gh, facecolor=WHITE, edgecolor=GREY_BAND, lw=0.7, zorder=2))
    mend_bar = Rectangle((gx0, gy), 0.50 * gw, gh, facecolor=GREY_LIGHT, edgecolor="none", zorder=3)
    ax_a.add_patch(mend_bar)
    bg_regions.append((mend_bar, GREY_LIGHT))

    drive_bar = Rectangle((x50, gy), bar_lo - x50, gh, facecolor=GREEN, edgecolor="none", zorder=3)
    ax_a.add_patch(drive_bar)
    bg_regions.append((drive_bar, GREEN))

    hi_bar = Rectangle((bar_lo, gy), bar_hi - bar_lo, gh, facecolor=GREEN_TXT, edgecolor="none", zorder=4)
    ax_a.add_patch(hi_bar)
    bg_regions.append((hi_bar, GREEN_TXT))

    ax_a.plot((x50, x50), (gy - 0.10, gy + gh + 0.10), color=DARK_TXT, lw=0.95, ls="--", zorder=5)
    ax_a.text(gx0 + 0.25 * gw, gy + 0.22, "Mendelian (50%)", ha="center", va="center", fontsize=6.0, fontweight="bold", color=DARK_TXT, zorder=5)
    ax_a.text(x50 + 0.5 * (bar_lo - x50), gy + 0.22, "Homing gain", ha="center", va="center", fontsize=6.0, fontweight="bold", color=DARK_TXT, zorder=5)

    ax_a.text(
        5.0, 2.82,
        "91.4\u201399.6% observed in Anopheles gambiae constructs",
        ha="center", va="center", fontsize=6.05, fontweight="bold", color=GREEN_TXT, zorder=4,
    )

    # Branching arrows to Population suppression & Population modification
    ax_a.add_patch(FancyArrowPatch(
        (2.60, 2.44), (2.60, 1.98), arrowstyle="-|>", mutation_scale=7.5, color=RED_TXT, lw=1.0, zorder=3,
    ))
    ax_a.add_patch(FancyArrowPatch(
        (7.40, 2.44), (7.40, 1.98), arrowstyle="-|>", mutation_scale=7.5, color=ORANGE_TXT, lw=1.0, zorder=3,
    ))

    # Outcome Left: Population suppression
    sup_box = FancyBboxPatch(
        (0.15, 0.12), 4.62, 1.78,
        boxstyle="round,pad=0.08,rounding_size=0.22",
        facecolor=RED_BG, edgecolor=RED, lw=0.85, zorder=1,
    )
    ax_a.add_patch(sup_box)
    bg_regions.append((sup_box, RED_BG))
    ax_a.text(2.46, 1.56, "Population suppression", ha="center", va="center", fontsize=6.4, fontweight="bold", color=RED_TXT, zorder=3)
    ax_a.text(
        2.46, 0.76,
        "Female-sterility / X-shredding\ndoublesex: 100% in 7\u201311 gen.\n& complete cage collapse",
        ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.32, zorder=3,
    )

    # Outcome Right: Population modification
    mod_box = FancyBboxPatch(
        (5.23, 0.12), 4.62, 1.78,
        boxstyle="round,pad=0.08,rounding_size=0.22",
        facecolor=ORANGE_BG, edgecolor=ORANGE, lw=0.85, zorder=1,
    )
    ax_a.add_patch(mod_box)
    bg_regions.append((mod_box, ORANGE_BG))
    ax_a.text(7.54, 1.56, "Population modification", ha="center", va="center", fontsize=6.4, fontweight="bold", color=ORANGE_TXT, zorder=3)
    ax_a.text(
        7.54, 0.76,
        "Target efficacy in An. gambiae\nAn. stephensi: 100% intro\nin 2 of 3 cages (6\u20138 gen.)",
        ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.32, zorder=3,
    )

    # =========================================================================
    # PANEL (b) — Resistance formation vs mitigation & confinement strategies
    # =========================================================================
    ax_b = fig.add_axes((0.512, 0.020, 0.476, 0.912))
    ax_b.set_xlim(-0.15, 10.15)
    ax_b.set_ylim(-0.15, 10.15)
    ax_b.axis("off")

    ax_b.text(
        5.0, 9.78, "Resistance formation & mitigation strategies",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=DARK_TXT,
    )

    # Top barrier box: NHEJ resistance-allele formation
    res_box = FancyBboxPatch(
        (0.15, 6.45), 9.70, 2.85,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=RED_BG, edgecolor=RED, lw=0.9, zorder=1,
    )
    ax_b.add_patch(res_box)
    bg_regions.append((res_box, RED_BG))

    ax_b.text(
        5.0, 9.04, "NHEJ resistance-allele formation (primary barrier)",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=RED_TXT, zorder=3,
    )

    # Left mini-chromosome: Cleaved target
    ax_b.text(1.92, 8.54, "Cleaved target", ha="center", va="center", fontsize=6.05, fontweight="bold", color=DARK_TXT, zorder=3)
    ax_b.plot((0.50, 1.72), (7.94, 7.94), color=GREY_TXT, lw=2.4, solid_capstyle="round", zorder=2)
    ax_b.plot((2.12, 3.34), (7.94, 7.94), color=GREY_TXT, lw=2.4, solid_capstyle="round", zorder=2)
    ax_b.plot((1.82, 2.02), (7.76, 8.12), color=RED, lw=1.1, zorder=4)
    ax_b.plot((1.82, 2.02), (8.12, 7.76), color=RED, lw=1.1, zorder=4)

    # Arrow: NHEJ
    ax_b.add_patch(FancyArrowPatch(
        (3.62, 7.94), (6.32, 7.94), arrowstyle="-|>", mutation_scale=8.0, color=RED_TXT, lw=1.1, zorder=3,
    ))
    ax_b.text(4.97, 8.26, "Error-prone NHEJ", ha="center", va="center", fontsize=6.05, fontweight="bold", color=RED_TXT, zorder=3)

    # Right mini-chromosome: Resistant allele with indel scar
    ax_b.text(8.08, 8.54, "Resistant allele", ha="center", va="center", fontsize=6.05, fontweight="bold", color=RED_TXT, zorder=3)
    ax_b.plot((6.60, 9.54), (7.94, 7.94), color=GREY_TXT, lw=2.4, solid_capstyle="round", zorder=2)
    scar = Polygon(
        ((7.63, 7.74), (8.08, 8.16), (8.53, 7.74), (8.08, 7.58)),
        facecolor=ORANGE_TXT, edgecolor=WHITE, lw=0.6, zorder=4,
    )
    ax_b.add_patch(scar)
    ax_b.text(8.08, 7.36, "Indel blocks Cas9", ha="center", va="center", fontsize=6.0, fontweight="bold", color=RED_TXT, zorder=4)

    ax_b.text(
        5.0, 6.76,
        "Maternal Cas9/gRNA deposition also forms embryonic resistance alleles.",
        ha="center", va="center", fontsize=6.0, color=DARK_TXT, zorder=3,
    )

    # Section divider label
    ax_b.text(
        5.0, 5.96, "Mitigation & confinement strategies",
        ha="center", va="center", fontsize=6.8, fontweight="bold", color=DARK_TXT, zorder=3,
    )

    # 2 x 2 Strategy grid
    cards = (
        (
            0.15, 3.04, BLUE_BG, BLUE, BLUE,
            "Conserved-site targeting",
            "Agdsx (doublesex) intron 4\u2013exon 5\nFunctional resistance constrained\n1-yr indoor cage suppression",
        ),
        (
            5.23, 3.04, GREY_BG, PURPLE, PURPLE,
            "gRNA multiplexing",
            "Targets multiple sites at once\nReduces resistance in lab trials\nNeeds complementary strategies",
        ),
        (
            0.15, 0.12, GREEN_BG, GREEN, GREEN_TXT,
            "Split & synthetic targets",
            "Separates Cas9 & gRNA loci\nSafeguards in D. melanogaster\nPlus genetic neutralising tools",
        ),
        (
            5.23, 0.12, ORANGE_BG, ORANGE, ORANGE_TXT,
            "Toxin\u2013antidote drives",
            "ClvR, TARE & TADE designs\nLimits resistance allele spread\nThreshold-based confinement",
        ),
    )

    for cx0, cy0, bg_c, edge_c, hdr_c, title_s, body_s in cards:
        c_box = FancyBboxPatch(
            (cx0, cy0), 4.62, 2.58,
            boxstyle="round,pad=0.07,rounding_size=0.22",
            facecolor=bg_c, edgecolor=edge_c, lw=0.85, zorder=1,
        )
        ax_b.add_patch(c_box)
        bg_regions.append((c_box, bg_c))

        h_box = FancyBboxPatch(
            (cx0 + 0.08, cy0 + 1.98), 4.46, 0.52,
            boxstyle="round,pad=0.04,rounding_size=0.16",
            facecolor=hdr_c, edgecolor=hdr_c, lw=0.4, zorder=2,
        )
        ax_b.add_patch(h_box)
        bg_regions.append((h_box, hdr_c))

        ax_b.text(
            cx0 + 2.31, cy0 + 2.24, title_s,
            ha="center", va="center", fontsize=6.4, fontweight="bold", color=WHITE, zorder=3,
        )
        ax_b.text(
            cx0 + 2.31, cy0 + 1.00, body_s,
            ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.40, zorder=3,
        )

    return fig, bg_regions


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig, bg_regions = build_figure()
    out_stem = os.path.join(outdir, "fig46_4_crispr_homing_gene_drive")
    check_and_save(fig, out_stem, bg_regions=bg_regions)


if __name__ == "__main__":
    main()