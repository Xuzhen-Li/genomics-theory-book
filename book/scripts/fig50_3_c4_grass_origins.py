# FILE: fig50_3_c4_grass_origins.py
"""Figure 50.3: Recurrent origins of C4 photosynthesis in the grasses.

Schematic / illustrative diagram drawn from Chapter 50 concepts and cited
values (refs 4, 37, 45); not raw empirical data.

Panel (a): Schematic phylogeny of the grasses contrasting the similarly sized
PACMAD and BEP clades, marking all 22-24 independent C4 origins within PACMAD
(where C3 members meet the >15% vascular bundle-sheath tissue threshold) and
only C3 taxa (0 C4 origins) in BEP.
Panel (b): Geological timeline placing the probable Oligocene emergence of the
earliest C4 grasses (24-35 Ma) alongside the Late Miocene establishment of C4
grasslands in warm climates (8-3 Ma).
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


def _draw_clade_subtree(ax, x_start, x_tip, y_lo, y_hi, n_tips, c4_indices, is_pacmad):
    """Draw a balanced schematic rectangular cladogram subtree."""
    ys = np.linspace(y_lo, y_hi, n_tips)
    n_groups = 4
    grp_size = n_tips // n_groups
    x_mid1 = x_start + 0.30 * (x_tip - x_start)
    x_mid2 = x_start + 0.62 * (x_tip - x_start)

    group_centers = []
    for g in range(n_groups):
        i_a = g * grp_size
        i_b = (g + 1) * grp_size if g < n_groups - 1 else n_tips
        g_ys = ys[i_a:i_b]
        idx_zero = 0
        idx_last = len(g_ys) - 1
        y_first = float(g_ys[idx_zero])
        y_last = float(g_ys[idx_last])
        y_gc = 0.5 * (y_first + y_last)
        group_centers.append(y_gc)

        ax.plot((x_mid1, x_mid2), (y_gc, y_gc), color=BLUE, linewidth=0.95, zorder=3)
        ax.plot((x_mid2, x_mid2), (y_first, y_last), color=BLUE, linewidth=0.85, zorder=3)

        for idx_local in range(len(g_ys)):
            tip_idx = i_a + idx_local
            yt = float(g_ys[idx_local])
            if is_pacmad and (tip_idx in c4_indices):
                x_orig = x_mid2 + (0.28 + 0.24 * ((tip_idx * 7) % 3) / 2.0) * (x_tip - x_mid2)
                ax.plot((x_mid2, x_orig), (yt, yt), color=BLUE, linewidth=0.85, zorder=3)
                ax.plot((x_orig, x_tip), (yt, yt), color=ORANGE, linewidth=1.25, zorder=4)
                ax.scatter(
                    (x_orig,), (yt,), s=10.5, facecolor=RED, edgecolor=WHITE,
                    linewidth=0.35, zorder=5,
                )
            else:
                ax.plot((x_mid2, x_tip), (yt, yt), color=BLUE, linewidth=0.85, zorder=3)

    i_first_g = 0
    i_last_g = len(group_centers) - 1
    y_top_g = group_centers[i_first_g]
    y_bot_g = group_centers[i_last_g]
    y_clade = 0.5 * (y_top_g + y_bot_g)
    ax.plot((x_start, x_mid1), (y_clade, y_clade), color=BLUE, linewidth=1.15, zorder=3)
    ax.plot((x_mid1, x_mid1), (y_top_g, y_bot_g), color=BLUE, linewidth=1.05, zorder=3)
    return y_clade


def draw_panel_a(ax):
    """Draw Panel (a): schematic grass phylogeny contrasting PACMAD and BEP."""
    ax.axis("off")
    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(-0.15, 10.0)

    # Equal-height clade spans with a clean white gap between cards
    pac_lo, pac_hi = 5.65, 9.60
    bep_lo, bep_hi = 1.05, 5.00

    # Soft background cards behind PACMAD and BEP subtrees
    ax.add_patch(patches.FancyBboxPatch(
        (1.65, pac_lo - 0.14), 4.75, (pac_hi - pac_lo) + 0.28,
        boxstyle="round,pad=0.04,rounding_size=0.16",
        facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.55, alpha=0.85, zorder=1,
    ))
    ax.add_patch(patches.FancyBboxPatch(
        (1.65, bep_lo - 0.14), 4.75, (bep_hi - bep_lo) + 0.28,
        boxstyle="round,pad=0.04,rounding_size=0.16",
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.55, alpha=0.65, zorder=1,
    ))

    # 28 schematic tips per clade: 23 independent C4 origins in PACMAD (within 22-24), 0 in BEP
    c4_set = set((
        0, 1, 2, 4, 5, 6, 8, 9, 10, 11, 13, 14,
        15, 16, 18, 19, 20, 21, 23, 24, 25, 26, 27,
    ))
    y_pac = _draw_clade_subtree(ax, 1.55, 6.20, pac_lo, pac_hi, 28, c4_set, True)
    y_bep = _draw_clade_subtree(ax, 1.55, 6.20, bep_lo, bep_hi, 28, set(), False)

    # Basal grass root connecting PACMAD and BEP
    y_root = 0.5 * (y_pac + y_bep)
    ax.plot((0.75, 1.55), (y_root, y_root), color=INK, linewidth=1.3, zorder=3)
    ax.plot((1.55, 1.55), (y_bep, y_pac), color=INK, linewidth=1.2, zorder=3)
    ax.text(
        0.70, y_root, "Grasses", fontsize=6.8, fontweight="bold", color=INK,
        ha="right", va="center", rotation=90, zorder=5,
    )

    # Right-side clade brackets and grounded summaries
    bx = 6.55
    ax.plot((bx, bx + 0.16, bx + 0.16, bx), (pac_hi, pac_hi, pac_lo, pac_lo), color=ORANGE_TXT, linewidth=0.95, zorder=4)
    ax.text(
        6.92, 8.70, "PACMAD clade", fontsize=7.3, fontweight="bold", color=ORANGE_TXT,
        ha="left", va="center", zorder=5,
    )
    ax.text(
        6.92, 7.78, "22–24 independent\nC4 origins (all grass\nC4 lineages)",
        fontsize=6.2, color=INK, ha="left", va="center", zorder=5,
    )
    ax.text(
        6.92, 6.36, "C3 members exceed\n15% bundle-sheath\ntissue threshold",
        fontsize=6.0, color=ORANGE_TXT, ha="left", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.55),
        zorder=5,
    )

    ax.plot((bx, bx + 0.16, bx + 0.16, bx), (bep_hi, bep_hi, bep_lo, bep_lo), color=BLUE_DARK, linewidth=0.95, zorder=4)
    ax.text(
        6.92, 3.85, "BEP clade", fontsize=7.3, fontweight="bold", color=BLUE_DARK,
        ha="left", va="center", zorder=5,
    )
    ax.text(
        6.92, 2.90, "Similarly sized clade\nC3 taxa only\n(0 C4 origins)",
        fontsize=6.2, color=INK, ha="left", va="center", zorder=5,
    )
    ax.text(
        6.92, 1.62, "Bundle-sheath >15%\ncondition not met",
        fontsize=6.0, color=BLUE_DARK, ha="left", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.55),
        zorder=5,
    )

    # Bottom compact legend bar
    leg_y = 0.25
    ax.add_patch(patches.FancyBboxPatch(
        (0.25, -0.10), 9.55, 0.70,
        boxstyle="round,pad=0.04,rounding_size=0.14",
        facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.5, zorder=2,
    ))
    ax.plot((0.55, 1.15), (leg_y, leg_y), color=BLUE, linewidth=1.35, zorder=5)
    ax.text(1.30, leg_y, "C3 lineage", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)

    ax.plot((3.35, 3.95), (leg_y, leg_y), color=ORANGE, linewidth=1.45, zorder=5)
    ax.text(4.10, leg_y, "C4 lineage", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)

    ax.scatter((6.20,), (leg_y,), s=16.0, facecolor=RED, edgecolor=WHITE, linewidth=0.45, zorder=5)
    ax.text(6.45, leg_y, "Independent C4 origin", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)


def draw_panel_b(ax):
    """Draw Panel (b): Oligocene emergence vs Late Miocene C4 grassland establishment."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    t = np.linspace(40.0, 0.0, 400)

    # Shaded milestone windows grounded in Chapter 50 (refs 4, 45)
    ax.axvspan(35.0, 24.0, facecolor=ORANGE_BG, alpha=0.85, zorder=0)
    ax.axvline(35.0, color=ORANGE, linestyle=":", linewidth=0.75, zorder=1)
    ax.axvline(24.0, color=ORANGE, linestyle=":", linewidth=0.75, zorder=1)

    ax.axvspan(8.0, 3.0, facecolor=GREEN_BG, alpha=0.90, zorder=0)
    ax.axvline(8.0, color=GREEN, linestyle=":", linewidth=0.75, zorder=1)
    ax.axvline(3.0, color=GREEN, linestyle=":", linewidth=0.75, zorder=1)

    # Illustrative ecological extent curve (schematic, non-empirical)
    y_emerg = 0.14 / (1.0 + np.exp((t - 29.5) / 1.8))
    y_expand = 0.78 / (1.0 + np.exp((t - 5.8) / 1.05))
    y_curve = 0.03 + y_emerg + y_expand

    ax.fill_between(t, 0.0, y_curve, facecolor=GREEN, alpha=0.14, zorder=2)
    ax.plot(t, y_curve, color=GREEN_TXT, linewidth=2.0, zorder=3)

    # Interval bar 1: Probable Oligocene emergence (24-35 Ma)
    bar1_y = 0.42
    ax.add_patch(patches.FancyBboxPatch(
        (24.2, bar1_y - 0.035), 10.6, 0.07,
        boxstyle="round,pad=0.01,rounding_size=0.025",
        facecolor=ORANGE, edgecolor=ORANGE_TXT, linewidth=0.75, zorder=4,
    ))
    ax.text(
        29.5, 0.72, "Earliest C4 grasses\nOligocene\n(24–35 Ma)",
        fontsize=6.3, fontweight="bold", color=ORANGE_TXT,
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=WHITE, edgecolor=ORANGE, linewidth=0.6),
        zorder=6,
    )
    ax.annotate(
        "", xy=(29.5, bar1_y + 0.058), xytext=(29.5, 0.585),
        arrowprops=dict(arrowstyle="-|>,head_length=0.25,head_width=0.14", color=ORANGE_TXT, linewidth=0.85),
        zorder=5,
    )

    # Interval bar 2: Late Miocene establishment of C4 grasslands (8-3 Ma)
    bar2_y = 0.90
    ax.add_patch(patches.FancyBboxPatch(
        (3.15, bar2_y - 0.035), 4.70, 0.07,
        boxstyle="round,pad=0.01,rounding_size=0.025",
        facecolor=GREEN, edgecolor=GREEN_TXT, linewidth=0.75, zorder=4,
    ))
    ax.text(
        19.5, 1.07, "C4 grasslands established\nin warm climates\nLate Miocene (8–3 Ma)",
        fontsize=6.2, fontweight="bold", color=GREEN_TXT,
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=WHITE, edgecolor=GREEN, linewidth=0.6),
        zorder=6,
    )
    ax.annotate(
        "", xy=(8.15, bar2_y + 0.01), xytext=(11.8, 0.99),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.26,head_width=0.14",
            color=GREEN_TXT, linewidth=0.9, connectionstyle="arc3,rad=-0.12",
        ),
        zorder=5,
    )

    # Directional lag arrow between emergence (24 Ma) and grassland establishment (8 Ma)
    ax.annotate(
        "", xy=(8.4, 0.42), xytext=(23.6, 0.42),
        arrowprops=dict(
            arrowstyle="<->,head_length=0.25,head_width=0.14",
            color=PURPLE, linewidth=1.0, linestyle="--",
        ),
        zorder=5,
    )
    ax.text(
        16.0, 0.50, "Origins precede\ngrassland expansion",
        fontsize=6.1, fontweight="bold", color=PURPLE,
        ha="center", va="bottom",
        bbox=dict(boxstyle="round,pad=0.14", facecolor=WHITE, edgecolor="none", alpha=0.85),
        zorder=6,
    )

    # Subtle curve label cleanly inside the 24-8 Ma white zone
    ax.text(
        16.0, 0.065, "Illustrative C4 grass extent",
        fontsize=6.0, color=GREY_DARK, ha="center", va="bottom", zorder=5,
    )

    ax.set_xlim(40.0, 0.0)
    ax.set_ylim(0.0, 1.24)
    ax.set_xticks((40, 35, 30, 25, 20, 15, 10, 5, 0))
    ax.set_xticklabels(("40", "35", "30", "25", "20", "15", "10", "5", "0"), fontsize=6.8)
    ax.set_yticks((0.10, 0.90))
    ax.set_yticklabels(("Low", "High"), fontsize=6.8)
    ax.set_xlabel("Time (million years ago, Ma)", fontsize=8.0, color=INK)
    ax.set_ylabel("C4 extent (illustrative)", fontsize=8.0, color=INK)


def main():
    configure_style()
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)

    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), dpi=300, facecolor=WHITE)

    ax_a = fig.add_axes((0.025, 0.04, 0.465, 0.85))
    ax_b = fig.add_axes((0.575, 0.16, 0.40, 0.72))

    draw_panel_a(ax_a)
    draw_panel_b(ax_b)

    fig.text(0.012, 0.92, "a", fontsize=10.0, fontweight="bold", color=INK, va="bottom", ha="left")
    fig.text(
        0.26, 0.925, "Grass phylogeny: PACMAD vs BEP (schematic)",
        fontsize=8.0, fontweight="bold", color=INK, va="bottom", ha="center",
    )
    fig.text(0.505, 0.92, "b", fontsize=10.0, fontweight="bold", color=INK, va="bottom", ha="left")
    fig.text(
        0.775, 0.925, "Oligocene origins vs Late Miocene grasslands",
        fontsize=8.0, fontweight="bold", color=INK, va="bottom", ha="center",
    )

    out_stem = os.path.join(outdir, "fig50_3_c4_grass_origins")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()