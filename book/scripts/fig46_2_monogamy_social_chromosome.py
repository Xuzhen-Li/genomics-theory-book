# FILE: fig46_2_monogamy_social_chromosome.py
"""Figure 46.2: Comparative tests of monogamy and relatedness and the Solenopsis invicta social chromosome.

Schematic and proportional chromosome diagram drawn strictly from Chapter 46
section 46.3.1 (267 eusocial bee, wasp and ant species across 8 lineages with
ancestral single-male mating, >2 effective mates derived only after worker
totipotency loss, 10 bee genomes, 267 bird species, 5% socially monogamous
mammals, kin-discrimination meta-analysis, direct-benefit and viscosity
caveats, and the heteromorphic SB/Sb social chromosomes of Solenopsis invicta:
~13 Mb non-recombining spanning 55% of the chromosome, >=1 ~9 Mb inversion,
616 genes, Sb/Sb inviability, and deleterious mutation accumulation on Sb).
"""

import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle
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
    """Construct Figure 46.2."""
    rng = np.random.default_rng(SEED)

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
    # PANEL (a) — Comparative tests of monogamy and relatedness (46.3.1)
    # =========================================================================
    ax_a = fig.add_axes((0.016, 0.020, 0.472, 0.912))
    ax_a.set_xlim(-0.15, 10.15)
    ax_a.set_ylim(-0.15, 10.15)
    ax_a.axis("off")

    ax_a.text(
        5.0, 9.78, "Monogamy & relatedness in social evolution",
        ha="center", va="center", fontsize=8.0, fontweight="bold", color=DARK_TXT,
    )

    # Upper block: Eusocial Hymenoptera (267 species, 8 lineages, 10 bee genomes)
    hym_box = FancyBboxPatch(
        (0.15, 4.95), 9.70, 4.38,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=GREY_BG, edgecolor=GREY_BAND, lw=0.75, zorder=1,
    )
    ax_a.add_patch(hym_box)
    bg_regions.append((hym_box, GREY_BG))

    ax_a.text(
        5.0, 9.04, "Eusocial insects (267 bee, wasp & ant species)",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=DARK_TXT, zorder=3,
    )

    # 3-step horizontal evolutionary sequence with clear arrow shafts
    steps = (
        (0.32, 2.70, BLUE_BG, BLUE, BLUE_TXT, "1. Ancestral\nsingle-male mating", "All 8 lineages\n(lifetime monogamy)"),
        (3.65, 2.70, GREEN_BG, GREEN, GREEN_TXT, "2. Obligate\nsterile castes", "Workers lose\ntotipotency"),
        (6.98, 2.70, ORANGE_BG, ORANGE, ORANGE_TXT, "3. Derived\npolyandry", ">2 effective mates\nonly after step 2"),
    )
    for sx, sw, bg_c, ed_c, tc, h_txt, b_txt in steps:
        st_box = FancyBboxPatch(
            (sx, 6.45), sw, 2.22,
            boxstyle="round,pad=0.06,rounding_size=0.20",
            facecolor=bg_c, edgecolor=ed_c, lw=0.85, zorder=2,
        )
        ax_a.add_patch(st_box)
        bg_regions.append((st_box, bg_c))
        ax_a.text(sx + 0.5 * sw, 8.08, h_txt, ha="center", va="center", fontsize=6.1, fontweight="bold", color=tc, linespacing=1.22, zorder=3)
        ax_a.text(sx + 0.5 * sw, 6.96, b_txt, ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.25, zorder=3)

    # Step connector arrows with visible shafts
    ax_a.add_patch(FancyArrowPatch(
        (3.12, 7.56), (3.55, 7.56), arrowstyle="-|>", mutation_scale=6.5, color=DARK_TXT, lw=1.0, zorder=4,
    ))
    ax_a.add_patch(FancyArrowPatch(
        (6.45, 7.56), (6.88, 7.56), arrowstyle="-|>", mutation_scale=6.5, color=DARK_TXT, lw=1.0, zorder=4,
    ))

    # 10 bee genomes strip inside Hymenoptera block
    bee_box = FancyBboxPatch(
        (0.32, 5.18), 9.36, 0.96,
        boxstyle="round,pad=0.06,rounding_size=0.18",
        facecolor=WHITE, edgecolor=PURPLE, lw=0.8, zorder=2,
    )
    ax_a.add_patch(bee_box)
    bg_regions.append((bee_box, WHITE))
    ax_a.text(
        5.0, 5.66,
        "10 bee genomes: no single path to eusociality, yet increased\nregulation, methylation & apparent relaxed selection recurred.",
        ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.30, zorder=3,
    )

    # Lower block: Cooperative breeding in vertebrates
    vert_box = FancyBboxPatch(
        (0.15, 0.12), 9.70, 4.46,
        boxstyle="round,pad=0.08,rounding_size=0.25",
        facecolor=WHITE, edgecolor=GREY_BAND, lw=0.75, zorder=1,
    )
    ax_a.add_patch(vert_box)
    bg_regions.append((vert_box, WHITE))

    ax_a.text(
        5.0, 4.30, "Cooperative breeding in vertebrates",
        ha="center", va="center", fontsize=6.6, fontweight="bold", color=DARK_TXT, zorder=3,
    )

    # Two comparative vertebrate benchmark cards
    b_card = FancyBboxPatch(
        (0.32, 2.52), 4.48, 1.44,
        boxstyle="round,pad=0.06,rounding_size=0.20",
        facecolor=BLUE_BG, edgecolor=BLUE, lw=0.8, zorder=2,
    )
    ax_a.add_patch(b_card)
    bg_regions.append((b_card, BLUE_BG))
    ax_a.text(2.56, 3.60, "267 bird species", ha="center", va="center", fontsize=6.4, fontweight="bold", color=BLUE_TXT, zorder=3)
    ax_a.text(2.56, 2.94, "Cooperative breeding linked\nto low promiscuity", ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.28, zorder=3)

    m_card = FancyBboxPatch(
        (5.20, 2.52), 4.48, 1.44,
        boxstyle="round,pad=0.06,rounding_size=0.20",
        facecolor=GREEN_BG, edgecolor=GREEN, lw=0.8, zorder=2,
    )
    ax_a.add_patch(m_card)
    bg_regions.append((m_card, GREEN_BG))
    ax_a.text(7.44, 3.60, "Mammals (5% of species)", ha="center", va="center", fontsize=6.4, fontweight="bold", color=GREEN_TXT, zorder=3)
    ax_a.text(7.44, 2.94, "Cooperative breeding linked\nto social monogamy", ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.28, zorder=3)

    # Meta-analysis strip
    kin_strip = FancyBboxPatch(
        (0.32, 1.44), 9.36, 0.80,
        boxstyle="round,pad=0.06,rounding_size=0.18",
        facecolor=GREY_BG, edgecolor=PURPLE, lw=0.75, zorder=2,
    )
    ax_a.add_patch(kin_strip)
    bg_regions.append((kin_strip, GREY_BG))
    ax_a.text(
        5.0, 1.84,
        "Meta-analysis: kin discrimination increases with helping benefits",
        ha="center", va="center", fontsize=6.05, fontweight="bold", color=PURPLE, zorder=3,
    )

    # Caveat strip
    cav_strip = FancyBboxPatch(
        (0.32, 0.30), 9.36, 0.90,
        boxstyle="round,pad=0.06,rounding_size=0.18",
        facecolor=RED_BG, edgecolor=RED, lw=0.75, zorder=2,
    )
    ax_a.add_patch(cav_strip)
    bg_regions.append((cav_strip, RED_BG))
    ax_a.text(
        5.0, 0.75,
        "Limits: unrelated helpers suggest direct benefits; avian studies\npoorly separate social from non-social population viscosity.",
        ha="center", va="center", fontsize=6.0, color=RED_TXT, linespacing=1.28, zorder=3,
    )

    # =========================================================================
    # PANEL (b) — Upper: Scale Solenopsis invicta SB / Sb social chromosomes
    # =========================================================================
    ax_b1 = fig.add_axes((0.545, 0.435, 0.418, 0.450))

    # Proportional chromosome coordinates in % of chromosome length (0 to 100%)
    # Non-recombining supergene = 55% (~13 Mb, 616 genes); >=1 ~9 Mb inversion (~38% of chr)
    super_end = 55.0
    inv_start = 8.0
    inv_len = 55.0 * (9.0 / 13.0)
    inv_end = inv_start + inv_len

    sb_y = 2.22
    s_b_y = 0.86
    chr_h = 0.54

    # Draw SB chromosome (upper)
    ax_b1.add_patch(Rectangle((0.0, sb_y - 0.5 * chr_h), super_end, chr_h, facecolor=BLUE_BG, edgecolor=BLUE, lw=0.9, zorder=2))
    inv_sb = Rectangle((inv_start, sb_y - 0.5 * chr_h), inv_len, chr_h, facecolor=BLUE, edgecolor=BLUE_TXT, lw=0.7, zorder=3)
    ax_b1.add_patch(inv_sb)
    bg_regions.append((inv_sb, BLUE))
    ax_b1.add_patch(Rectangle((super_end, sb_y - 0.5 * chr_h), 100.0 - super_end, chr_h, facecolor=GREY_LIGHT, edgecolor=GREY_TXT, lw=0.8, zorder=2))

    # Right-pointing orientation arrow inside SB inversion block
    ax_b1.add_patch(FancyArrowPatch(
        (inv_start + 3.0, sb_y), (inv_end - 3.0, sb_y),
        arrowstyle="-|>", mutation_scale=7.5, color=WHITE, lw=1.1, zorder=4,
    ))
    ax_b1.text(0.5 * (inv_start + inv_end), sb_y + 0.44, "\u22651 inversion (~9 Mb)", ha="center", va="bottom", fontsize=6.0, fontweight="bold", color=BLUE_TXT, zorder=4)

    # Draw Sb chromosome (lower)
    ax_b1.add_patch(Rectangle((0.0, s_b_y - 0.5 * chr_h), super_end, chr_h, facecolor=ORANGE_BG, edgecolor=ORANGE, lw=0.9, zorder=2))
    inv_s_b = Rectangle((inv_start, s_b_y - 0.5 * chr_h), inv_len, chr_h, facecolor=ORANGE_TXT, edgecolor=ORANGE_TXT, lw=0.7, zorder=3)
    ax_b1.add_patch(inv_s_b)
    bg_regions.append((inv_s_b, ORANGE_TXT))
    ax_b1.add_patch(Rectangle((super_end, s_b_y - 0.5 * chr_h), 100.0 - super_end, chr_h, facecolor=GREY_LIGHT, edgecolor=GREY_TXT, lw=0.8, zorder=2))

    # Left-pointing inverted arrow inside Sb inversion block
    ax_b1.add_patch(FancyArrowPatch(
        (inv_end - 3.0, s_b_y), (inv_start + 3.0, s_b_y),
        arrowstyle="-|>", mutation_scale=7.5, color=WHITE, lw=1.1, zorder=4,
    ))

    # Evenly jittered stylized deleterious mutation ticks along Sb non-recombining region
    mut_xs = np.linspace(4.0, super_end - 4.0, 12) + rng.uniform(-1.1, 1.1, size=12)
    for mx in mut_xs:
        ax_b1.plot((mx, mx), (s_b_y - 0.5 * chr_h - 0.16, s_b_y - 0.5 * chr_h), color=RED, lw=0.95, zorder=4)
    ax_b1.text(2.5, s_b_y - 0.52, "Deleterious mutations on Sb", ha="left", va="top", fontsize=6.0, fontweight="bold", color=RED_TXT, zorder=4)

    # Recombination suppression vs normal recombination markers between SB and Sb
    ax_b1.plot((super_end, super_end), (-0.05, 3.12), color=GREY_TXT, lw=0.8, ls="--", zorder=1)
    ax_b1.text(2.5, 1.54, "No recomb. (~13 Mb, 616 genes)", ha="left", va="center", fontsize=6.0, fontweight="bold", color=RED_TXT, zorder=4)

    # Crossover X icon in recombining arm (77.5%)
    ax_b1.plot((73.0, 82.0), (1.32, 1.76), color=GREEN_TXT, lw=1.0, zorder=3)
    ax_b1.plot((73.0, 82.0), (1.76, 1.32), color=GREEN_TXT, lw=1.0, zorder=3)
    ax_b1.text(77.5, sb_y + 0.44, "Recombining (45%)", ha="center", va="bottom", fontsize=6.0, fontweight="bold", color=GREEN_TXT, zorder=4)

    ax_b1.set_xlim(0.0, 100.0)
    ax_b1.set_ylim(-0.18, 3.22)
    ax_b1.set_yticks((s_b_y, sb_y))
    ax_b1.set_yticklabels(("Sb", "SB"), fontsize=7.0, fontweight="bold")
    ax_b1.set_xticks((0, 25, 55, 75, 100))
    ax_b1.set_xticklabels(("0%", "25%", "55%", "75%", "100%"))
    ax_b1.set_xlabel("Proportion of Solenopsis invicta social chromosome", fontsize=7.0, labelpad=3)
    ax_b1.set_title("Solenopsis invicta heteromorphic SB/Sb chromosomes", fontsize=7.6, fontweight="bold", pad=6, color=DARK_TXT)
    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)
    ax_b1.tick_params(width=0.5, length=3)

    # =========================================================================
    # PANEL (b) — Lower: Genotype viability & colony-form consequences
    # =========================================================================
    ax_b2 = fig.add_axes((0.512, 0.020, 0.476, 0.310))
    ax_b2.set_xlim(-0.15, 10.15)
    ax_b2.set_ylim(-0.15, 10.15)
    ax_b2.axis("off")

    ax_b2.text(
        5.0, 9.25, "Genotype viability & supergene degeneration",
        ha="center", va="center", fontsize=6.8, fontweight="bold", color=DARK_TXT,
    )

    geno_specs = (
        (0.15, 3.00, BLUE_BG, BLUE, BLUE_TXT, "SB / SB", "Viable\nMaps to colony form"),
        (3.50, 3.00, ORANGE_BG, ORANGE, ORANGE_TXT, "SB / Sb", "Viable heterozygote\nRecombination blocked"),
        (6.85, 3.00, RED_BG, RED, RED_TXT, "Sb / Sb", "Inviable\nRecessive load on Sb"),
    )
    for gx, gw, bg_c, ed_c, tc, g_lbl, desc in geno_specs:
        g_box = FancyBboxPatch(
            (gx, 2.35), gw, 5.75,
            boxstyle="round,pad=0.08,rounding_size=0.25",
            facecolor=bg_c, edgecolor=ed_c, lw=0.85, zorder=1,
        )
        ax_b2.add_patch(g_box)
        bg_regions.append((g_box, bg_c))
        ax_b2.text(gx + 0.5 * gw, 6.72, g_lbl, ha="center", va="center", fontsize=7.0, fontweight="bold", color=tc, zorder=3)
        ax_b2.text(gx + 0.5 * gw, 4.18, desc, ha="center", va="center", fontsize=6.0, color=DARK_TXT, linespacing=1.35, zorder=3)

    ax_b2.text(
        5.0, 0.85,
        "616-gene supergene blocks recombination & drives Sb mutation load.",
        ha="center", va="center", fontsize=6.0, color=GREY_TXT, zorder=3,
    )

    return fig, bg_regions


def main():
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)
    fig, bg_regions = build_figure()
    out_stem = os.path.join(outdir, "fig46_2_monogamy_social_chromosome")
    check_and_save(fig, out_stem, bg_regions=bg_regions)


if __name__ == "__main__":
    main()