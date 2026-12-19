# FILE: fig50_4_grapevine_sex_locus.py
"""Figure 50.4: Sex-determining region and origins of hermaphroditism in grapevine.

Schematic / illustrative diagram drawn from Chapter 50 concepts and cited
values (refs 93, 94, 95, 96, 97); not raw empirical data.

Panel (a): Schematic of the grapevine chromosome 2 flower sex locus (<1% of
chromosome 2; 143 kb fine-mapped interval; 154.8 kb XY sex-determining region
in wild dioecious Vitis vinifera ssp. sylvestris) contrasting X, Y and modified
hermaphroditic Yh haplotypes, including candidate male-sterility variation
(VviINP1 mutation; tapetum and pollen gene truncation/deletion) and potential
female-sterility regulators (VviYABBY3; APRT3 upregulation on Y vs
downregulation on Yh).
Panel (b): Rare recombination between male (Y) and female (X) haplotypes
generating two distinct chimeric hermaphrodite haplotypes (H1 and H2) across
12 Vitis genomes and 556 genotypes, with genetic signatures predating grapevine
domestication and indicating independent origins in wild European gene pools.
"""

import os
import sys
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import patches
from matplotlib.colors import to_rgba

SEED = 20261126
MM = 1.0 / 25.4

# Exact house palette (STYLE_SPEC)
BLUE = "#1F72AE"
BLUE_DARK = "#145280"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
GREY_TXT = "#6B6B6B"
GREY_DARK = "#3F3F3F"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"
BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"
INK = "#1A1A1A"
WHITE = "#FFFFFF"


def configure_style():
    mpl.rcParams.update({
        "font.family": ("Liberation Sans", "DejaVu Sans"),
        "font.size": 7.0,
        "axes.titlesize": 8.0,
        "axes.labelsize": 8.0,
        "xtick.labelsize": 7.0,
        "ytick.labelsize": 7.0,
        "legend.fontsize": 6.3,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })


def _rel_luminance(rgb_tuple):
    r, g, b = rgb_tuple
    vals = []
    for c in (r, g, b):
        if c <= 0.03928:
            vals.append(c / 12.92)
        else:
            vals.append(((c + 0.055) / 1.055) ** 2.4)
    vr, vg, vb = vals
    return 0.2126 * vr + 0.7152 * vg + 0.0722 * vb


def _contrast_ratio(fg_color, bg_color):
    fr, fg, fb, fa = to_rgba(fg_color)
    br, bg, bb, _ba = to_rgba(bg_color)
    cr = fr * fa + br * (1.0 - fa)
    cg = fg * fa + bg * (1.0 - fa)
    cb = fb * fa + bb * (1.0 - fa)
    l1 = _rel_luminance((cr, cg, cb))
    l2 = _rel_luminance((br, bg, bb))
    hi = max(l1, l2)
    lo = min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_and_save(fig, path_noext):
    """Automated quality gate: font size, WCAG contrast, bounds, frames, save."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w = fig.bbox.width
    fig_h = fig.bbox.height
    margin_px = 2.0
    issues = []

    visible_texts = []
    for txt in fig.findobj(mpl.text.Text):
        if not txt.get_visible():
            continue
        content = txt.get_text().strip()
        if not content:
            continue

        # 1. Font size check (>= 6.0 pt)
        fs = txt.get_fontsize()
        if fs < 6.0 - 1e-6:
            issues.append(f"Font size {fs:.2f} pt < 6.0 pt: {content!r}")

        # 2. WCAG contrast ratio check (>= 4.5:1)
        bg = WHITE
        bbox_patch = txt.get_bbox_patch()
        if bbox_patch is not None and bbox_patch.get_visible():
            r0, g0, b0, a0 = to_rgba(bbox_patch.get_facecolor())
            if a0 > 0.05:
                bg = (
                    r0 * a0 + 1.0 - a0,
                    g0 * a0 + 1.0 - a0,
                    b0 * a0 + 1.0 - a0,
                    1.0,
                )
        cr = _contrast_ratio(txt.get_color(), bg)
        if cr < 4.5:
            issues.append(f"Low contrast {cr:.2f} < 4.5: {content!r}")

        # 3. Inside figure bounds with >= 2 px margin
        tb = txt.get_window_extent(renderer=renderer)
        if (
            tb.x0 < margin_px
            or tb.y0 < margin_px
            or tb.x1 > fig_w - margin_px
            or tb.y1 > fig_h - margin_px
        ):
            issues.append(
                f"Text outside figure bounds ({tb.x0:.1f},{tb.y0:.1f},"
                f"{tb.x1:.1f},{tb.y1:.1f} vs {fig_w:.1f}x{fig_h:.1f}): {content!r}"
            )
        visible_texts.append((txt, tb, content))

    # 4. Annotation text inside data axes must not cross axes frame
    for ax in fig.axes:
        if not ax.axison:
            continue
        ab = ax.get_window_extent(renderer=renderer)
        for txt in ax.texts:
            if not txt.get_visible() or not txt.get_text().strip():
                continue
            tb = txt.get_window_extent(renderer=renderer)
            if (
                tb.x0 < ab.x0 - 0.5
                or tb.x1 > ab.x1 + 0.5
                or tb.y0 < ab.y0 - 0.5
                or tb.y1 > ab.y1 + 0.5
            ):
                issues.append(
                    f"Axes annotation crosses frame: {txt.get_text().strip()!r}"
                )

    # 5. Pairwise text-overlap check
    n_txt = len(visible_texts)
    for i in range(n_txt):
        _t1, b1, c1 = visible_texts[i]
        for j in range(i + 1, n_txt):
            _t2, b2, c2 = visible_texts[j]
            ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
            oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ox > 2.0 and oy > 2.0:
                issues.append(
                    f"Text overlap ({ox:.1f}x{oy:.1f} px): {c1!r} <-> {c2!r}"
                )

    if issues:
        msg = "\n".join(issues)
        raise RuntimeError(f"Figure gate failed:\n{msg}")

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")


def draw_panel_a(ax):
    """Draw Panel (a): Chromosome 2 SDR zoom and X / Y / Yh haplotype comparison."""
    ax.axis("off")
    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(0.0, 10.0)

    # --- Top: Vitis Chromosome 2 schematic bar ---
    chr_y = 8.92
    chr_h = 0.44
    ax.text(0.15, chr_y + 0.22, "Chr 2", fontsize=6.7, fontweight="bold", color=INK, ha="left", va="center")
    # Two arms flanking a subtle centromere pinch
    ax.add_patch(patches.FancyBboxPatch(
        (1.30, chr_y), 3.25, chr_h,
        boxstyle="round,pad=0.02,rounding_size=0.18",
        facecolor="#E7ECF2", edgecolor="#7D8B99", linewidth=0.7, zorder=2,
    ))
    ax.add_patch(patches.FancyBboxPatch(
        (4.70, chr_y), 4.95, chr_h,
        boxstyle="round,pad=0.02,rounding_size=0.18",
        facecolor="#E7ECF2", edgecolor="#7D8B99", linewidth=0.7, zorder=2,
    ))
    # Tiny SDR band (<1% of chromosome 2) on left arm
    sdr_x = 2.65
    sdr_w = 0.20
    ax.add_patch(patches.Rectangle(
        (sdr_x, chr_y - 0.02), sdr_w, chr_h + 0.04,
        facecolor=RED, edgecolor=RED_TXT, linewidth=0.6, zorder=4,
    ))
    # Clean callout cleanly above Chr 2 bar pointing to the red SDR band
    ax.annotate(
        "Sex locus (<1% of Chr 2)",
        xy=(sdr_x + 0.5 * sdr_w, chr_y + chr_h + 0.04),
        xytext=(5.40, 9.76),
        fontsize=6.2, fontweight="bold", color=RED_TXT,
        ha="center", va="center",
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.22,head_width=0.12",
            color=RED_TXT, linewidth=0.8, connectionstyle="arc3,rad=0.08",
        ),
        zorder=5,
    )

    # Zoom-in trapezoid lines to expanded SDR scale header
    box_x0, box_x1 = 0.22, 9.78
    box_top = 8.12
    ax.plot((sdr_x, box_x0 + 0.30), (chr_y - 0.03, box_top), color=GREY_BAND, linewidth=0.75, linestyle="--", zorder=1)
    ax.plot((sdr_x + sdr_w, box_x1 - 0.30), (chr_y - 0.03, box_top), color=GREY_BAND, linewidth=0.75, linestyle="--", zorder=1)

    # Mapped SDR scale header bar (two crisp lines with ample side padding)
    ax.add_patch(patches.FancyBboxPatch(
        (box_x0, 7.22), box_x1 - box_x0, 0.90,
        boxstyle="round,pad=0.02,rounding_size=0.14",
        facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.6, zorder=2,
    ))
    ax.text(
        5.00, 7.67, "Mapped SDR: 143 kb (fine-mapped flower sex locus)\n154.8 kb XY region in wild V. v. sylvestris",
        fontsize=6.0, fontweight="bold", color=INK, ha="center", va="center", zorder=4,
    )

    # Column headers for the two functional zones
    c1_x, c1_w = 2.30, 3.60
    c2_x, c2_w = 6.10, 3.65
    ax.text(
        c1_x + 0.5 * c1_w, 6.72, "Male fertility / sterility\n(candidate determinants)",
        fontsize=6.1, fontweight="bold", color=GREY_DARK, ha="center", va="center", zorder=4,
    )
    ax.text(
        c2_x + 0.5 * c2_w, 6.72, "Female fertility / sterility\n(potential regulators)",
        fontsize=6.1, fontweight="bold", color=GREY_DARK, ha="center", va="center", zorder=4,
    )

    # Three haplotype rows: X (Female), Y (Male), Yh (Hermaphrodite)
    row_specs = (
        (
            4.82, "X", "Female\n(wild XY)",
            RED_BG, RED, RED_TXT,
            "Male-sterile:\nVviINP1 mut.; tapetum &\npollen gene del./trunc.",
            GREEN_BG, GREEN, GREEN_TXT,
            "Female-fertile:\nfunctional pistil",
        ),
        (
            2.98, "Y", "Male\n(wild XY)",
            GREEN_BG, GREEN, GREEN_TXT,
            "Male-fertile:\nintact pollen genes",
            ORANGE_BG, ORANGE, ORANGE_TXT,
            "Female-sterile:\nVviYABBY3; APRT3\nY-allele upregulation",
        ),
        (
            1.14, "Yh", "Hermaph.\n(cultivated)",
            GREEN_BG, GREEN, GREEN_TXT,
            "Male-fertile:\nintact pollen genes",
            BLUE_BG, BLUE, BLUE_DARK,
            "Female-fertile:\nAPRT3 downregulation\n(reversal on Yh)",
        ),
    )

    row_h = 1.44
    for (
        ry, hap_code, hap_sub,
        fc1, ec1, tc1, txt1,
        fc2, ec2, tc2, txt2,
    ) in row_specs:
        # Left haplotype badge
        ax.add_patch(patches.FancyBboxPatch(
            (0.22, ry), 1.82, row_h,
            boxstyle="round,pad=0.02,rounding_size=0.14",
            facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.55, zorder=2,
        ))
        ax.text(
            1.13, ry + 1.03, hap_code,
            fontsize=7.5, fontweight="bold", color=INK, ha="center", va="center", zorder=4,
        )
        ax.text(
            1.13, ry + 0.43, hap_sub,
            fontsize=6.0, color=GREY_DARK, ha="center", va="center", zorder=4,
        )

        # Horizontal locus backbone behind the two functional cards
        ax.plot((2.04, 9.75), (ry + 0.5 * row_h, ry + 0.5 * row_h), color=GREY_BAND, linewidth=1.2, zorder=1.5)

        # Zone 1 card (male determinant)
        ax.add_patch(patches.FancyBboxPatch(
            (c1_x, ry), c1_w, row_h,
            boxstyle="round,pad=0.02,rounding_size=0.14",
            facecolor=fc1, edgecolor=ec1, linewidth=0.75, zorder=3,
        ))
        ax.text(
            c1_x + 0.5 * c1_w, ry + 0.5 * row_h, txt1,
            fontsize=6.0, color=tc1, ha="center", va="center", zorder=4,
        )

        # Zone 2 card (female determinant)
        ax.add_patch(patches.FancyBboxPatch(
            (c2_x, ry), c2_w, row_h,
            boxstyle="round,pad=0.02,rounding_size=0.14",
            facecolor=fc2, edgecolor=ec2, linewidth=0.75, zorder=3,
        ))
        ax.text(
            c2_x + 0.5 * c2_w, ry + 0.5 * row_h, txt2,
            fontsize=6.0, color=tc2, ha="center", va="center", zorder=4,
        )

    # Bottom concise sexual-system summary with comfortable spacing below Yh row
    ax.text(
        5.00, 0.44, "Wild V. vinifera ssp. sylvestris: dioecious (XY)\nCultivated V. vinifera: predominantly hermaphroditic",
        fontsize=6.0, color=GREY_DARK, ha="center", va="center", zorder=4,
    )


def draw_panel_b(ax):
    """Draw Panel (b): Rare recombination generating chimeric H1 and H2 before domestication."""
    ax.axis("off")
    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(0.0, 10.0)

    # --- Top section: Ancestral male (Y) and female (X) haplotypes ---
    ax.text(
        4.65, 9.65, "Ancestral wild dioecious haplotypes",
        fontsize=6.6, fontweight="bold", color=INK, ha="center", va="center",
    )

    bar_x0 = 2.02
    bar_w = 5.10
    bar_h = 0.62
    mid_split = 2.55

    # Y (male) bar
    y_male = 8.48
    ax.text(0.15, y_male + 0.31, "Y (male)", fontsize=6.4, fontweight="bold", color=INK, ha="left", va="center")
    ax.add_patch(patches.Rectangle(
        (bar_x0, y_male), mid_split, bar_h,
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.85, zorder=3,
    ))
    ax.add_patch(patches.Rectangle(
        (bar_x0 + mid_split, y_male), bar_w - mid_split, bar_h,
        facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.85, zorder=3,
    ))
    ax.text(bar_x0 + 0.5 * mid_split, y_male + 0.31, "Male-fertile", fontsize=6.0, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=4)
    ax.text(bar_x0 + mid_split + 0.5 * (bar_w - mid_split), y_male + 0.31, "Female-sterile", fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=4)

    # X (female) bar
    y_fem = 7.05
    ax.text(0.15, y_fem + 0.31, "X (female)", fontsize=6.4, fontweight="bold", color=INK, ha="left", va="center")
    ax.add_patch(patches.Rectangle(
        (bar_x0, y_fem), mid_split, bar_h,
        facecolor=RED_BG, edgecolor=RED, linewidth=0.85, zorder=3,
    ))
    ax.add_patch(patches.Rectangle(
        (bar_x0 + mid_split, y_fem), bar_w - mid_split, bar_h,
        facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.85, zorder=3,
    ))
    ax.text(bar_x0 + 0.5 * mid_split, y_fem + 0.31, "Male-sterile", fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=4)
    ax.text(bar_x0 + mid_split + 0.5 * (bar_w - mid_split), y_fem + 0.31, "Female-fertile", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)

    # Recombination crossover X marks between Y and X at two distinct breakpoints
    bp1 = bar_x0 + mid_split - 0.14
    bp2 = bar_x0 + mid_split + 0.22
    for bp_x in (bp1, bp2):
        ax.plot((bp_x - 0.17, bp_x + 0.17), (y_male - 0.04, y_fem + bar_h + 0.04), color=PURPLE, linewidth=1.15, zorder=5)
        ax.plot((bp_x - 0.17, bp_x + 0.17), (y_fem + bar_h + 0.04, y_male - 0.04), color=PURPLE, linewidth=1.15, zorder=5)

    # Right callout for rare recombination
    ax.text(
        8.66, 8.08, "Rare\nrecombination\n(independent\nevents)",
        fontsize=6.0, fontweight="bold", color=PURPLE, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.20", facecolor=WHITE, edgecolor=PURPLE, linewidth=0.65),
        zorder=5,
    )
    ax.annotate(
        "", xy=(bp2 + 0.24, 8.08), xytext=(7.45, 8.08),
        arrowprops=dict(arrowstyle="-|>,head_length=0.24,head_width=0.13", color=PURPLE, linewidth=0.9),
        zorder=5,
    )

    # Downward arrow from recombination zone to chimeric H1 and H2
    cx_bar = bar_x0 + 0.5 * bar_w
    ax.annotate(
        "", xy=(cx_bar, 5.95), xytext=(cx_bar, 6.95),
        arrowprops=dict(arrowstyle="-|>,head_length=0.30,head_width=0.16", color=PURPLE, linewidth=1.25),
        zorder=4,
    )

    # --- Middle section: Two distinct chimeric hermaphrodite haplotypes (H1 and H2) ---
    ax.text(
        cx_bar, 5.65, "Two distinct chimeric hermaphrodite haplotypes",
        fontsize=6.3, fontweight="bold", color=INK, ha="center", va="center",
    )

    # H1 (left-shifted chimeric junction)
    y_h1 = 4.62
    w_h1 = 2.25
    ax.text(0.55, y_h1 + 0.31, "H1", fontsize=7.0, fontweight="bold", color=BLUE_DARK, ha="left", va="center")
    ax.add_patch(patches.Rectangle(
        (bar_x0, y_h1), w_h1, bar_h,
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.9, zorder=3,
    ))
    ax.add_patch(patches.Rectangle(
        (bar_x0 + w_h1, y_h1), bar_w - w_h1, bar_h,
        facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.9, zorder=3,
    ))
    ax.plot((bar_x0 + w_h1, bar_x0 + w_h1), (y_h1 - 0.08, y_h1 + bar_h + 0.08), color=PURPLE, linewidth=1.35, zorder=5)
    ax.text(bar_x0 + 0.5 * w_h1, y_h1 + 0.31, "Y-derived", fontsize=6.0, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=4)
    ax.text(bar_x0 + w_h1 + 0.5 * (bar_w - w_h1), y_h1 + 0.31, "X-derived", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)

    # H2 (right-shifted chimeric junction)
    y_h2 = 3.60
    w_h2 = 2.90
    ax.text(0.55, y_h2 + 0.31, "H2", fontsize=7.0, fontweight="bold", color=BLUE_DARK, ha="left", va="center")
    ax.add_patch(patches.Rectangle(
        (bar_x0, y_h2), w_h2, bar_h,
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.9, zorder=3,
    ))
    ax.add_patch(patches.Rectangle(
        (bar_x0 + w_h2, y_h2), bar_w - w_h2, bar_h,
        facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.9, zorder=3,
    ))
    ax.plot((bar_x0 + w_h2, bar_x0 + w_h2), (y_h2 - 0.08, y_h2 + bar_h + 0.08), color=PURPLE, linewidth=1.35, zorder=5)
    ax.text(bar_x0 + 0.5 * w_h2, y_h2 + 0.31, "Y-derived", fontsize=6.0, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=4)
    ax.text(bar_x0 + w_h2 + 0.5 * (bar_w - w_h2), y_h2 + 0.31, "X-derived", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4)

    # Bracket on right linking H1 & H2 to hermaphroditic phenotype
    ax.plot((7.28, 7.45, 7.45, 7.28), (y_h1 + bar_h, y_h1 + bar_h, y_h2, y_h2), color=GREEN_TXT, linewidth=0.95, zorder=4)
    ax.text(
        8.72, 0.5 * (y_h1 + bar_h + y_h2), "Male- &\nfemale-fertile\n(hermaphrodite)",
        fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5,
    )

    # --- Bottom section: Evolutionary timing & dataset grounding card ---
    ax.add_patch(patches.FancyBboxPatch(
        (0.12, 0.22), 9.76, 2.82,
        boxstyle="round,pad=0.04,rounding_size=0.18",
        facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.6, zorder=1.5,
    ))
    ax.text(
        5.00, 2.72, "Timing and genomic support",
        fontsize=6.5, fontweight="bold", color=INK, ha="center", va="center", zorder=4,
    )

    # Left stage pill with generous side padding
    ax.add_patch(patches.FancyBboxPatch(
        (0.32, 1.12), 4.02, 1.18,
        boxstyle="round,pad=0.02,rounding_size=0.14",
        facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.7, zorder=3,
    ))
    ax.text(
        2.33, 1.71, "Wild European gene pools\nIndependent H1 & H2\norigins beforehand",
        fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=4,
    )

    # Arrow bridging wild origins -> domestication
    ax.annotate(
        "", xy=(5.60, 1.71), xytext=(4.40, 1.71),
        arrowprops=dict(arrowstyle="-|>,head_length=0.26,head_width=0.14", color=INK, linewidth=1.15),
        zorder=4,
    )
    ax.text(
        5.00, 2.08, "Predates", fontsize=6.0, fontweight="bold", color=INK, ha="center", va="center", zorder=4,
    )

    # Right stage pill with generous side padding
    ax.add_patch(patches.FancyBboxPatch(
        (5.66, 1.12), 4.02, 1.18,
        boxstyle="round,pad=0.02,rounding_size=0.14",
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.7, zorder=3,
    ))
    ax.text(
        7.67, 1.71, "Grapevine domestication\nCultivated V. vinifera\n(hermaphroditic)",
        fontsize=6.0, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=4,
    )

    # Grounded dataset footer cleanly inside bottom card with side margins
    ax.text(
        5.00, 0.58, "12 Vitis genomes & 556 genotypes  |  20 phased SDR haplotypes",
        fontsize=6.0, color=GREY_DARK, ha="center", va="center", zorder=4,
    )


def main():
    configure_style()
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)

    fig = plt.figure(figsize=(160.0 * MM, 86.0 * MM), dpi=300, facecolor=WHITE)

    ax_a = fig.add_axes((0.015, 0.02, 0.480, 0.87))
    ax_b = fig.add_axes((0.512, 0.02, 0.476, 0.87))

    draw_panel_a(ax_a)
    draw_panel_b(ax_b)

    fig.text(0.012, 0.92, "a", fontsize=10.0, fontweight="bold", color=INK, va="bottom", ha="left")
    fig.text(
        0.258, 0.925, "Chromosome 2 sex locus and SDR haplotypes",
        fontsize=8.0, fontweight="bold", color=INK, va="bottom", ha="center",
    )
    fig.text(0.506, 0.92, "b", fontsize=10.0, fontweight="bold", color=INK, va="bottom", ha="left")
    fig.text(
        0.752, 0.925, "Chimeric hermaphrodite origins (H1, H2)",
        fontsize=8.0, fontweight="bold", color=INK, va="bottom", ha="center",
    )

    out_stem = os.path.join(outdir, "fig50_4_grapevine_sex_locus")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()