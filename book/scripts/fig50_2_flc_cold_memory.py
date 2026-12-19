# FILE: fig50_2_flc_cold_memory.py
"""Figure 50.2: FLC expression and chromatin state in Arabidopsis thaliana.

Schematic / illustrative diagram drawn from Chapter 50 concepts and cited
values (refs 10, 52, 55, 56); not raw empirical data.

Panel (a): Illustrative time course of FLOWERING LOCUS C (FLC) expression
before, during and after cold exposure, showing high initial expression that
inhibits flowering, downregulation over weeks of cold, and stable post-cold
silencing in quantitative proportion to prior cold duration.
Panel (b): Illustrative H3K27me3 enrichment across the FLC locus over the
same time course, showing progressive PRC2-mediated accumulation at a tightly
localised nucleation region during cold (metastable memory) followed by
spreading across the locus after return to warmth (long-term silencing).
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


def _smooth_decay(t, t_cold_start, t_cold_end, y_hi, y_lo, k_rate):
    """Smooth illustrative FLC downregulation during cold and flat retention after."""
    y = np.full_like(t, y_hi, dtype=float)
    mask_cold = (t >= t_cold_start) & (t <= t_cold_end)
    tau = (t[mask_cold] - t_cold_start) / (t_cold_end - t_cold_start)
    decay = (np.exp(-k_rate * tau) - np.exp(-k_rate)) / (1.0 - np.exp(-k_rate))
    y[mask_cold] = y_lo + (y_hi - y_lo) * decay
    y[t > t_cold_end] = y_lo
    return y


def draw_panel_a(ax):
    """Draw Panel (a): FLC expression before, during and after cold."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    t_start = 2.0
    t_end = 5.8
    t_max = 10.0
    t = np.linspace(0.0, t_max, 400)

    # Phase shading
    ax.axvspan(t_start, t_end, facecolor=BLUE_BG, alpha=0.65, zorder=0)
    ax.axvspan(t_end, t_max, facecolor=ORANGE_BG, alpha=0.50, zorder=0)
    ax.axvline(t_start, color=GREY_BAND, linestyle="--", linewidth=0.7, zorder=1)
    ax.axvline(t_end, color=GREY_BAND, linestyle="--", linewidth=0.7, zorder=1)

    # Illustrative expression curves
    y_no_cold = np.full_like(t, 0.92)
    y_short = _smooth_decay(t, t_start, t_end, 0.92, 0.45, 1.8)
    y_long = _smooth_decay(t, t_start, t_end, 0.92, 0.08, 3.0)

    ax.plot(
        t, y_no_cold, color=GREY_DARK, linestyle="--", linewidth=1.45,
        label="No cold (inhibits flowering)", zorder=3,
    )
    ax.plot(
        t, y_short, color=PURPLE, linestyle="-", linewidth=1.85,
        label="Shorter cold (partial silencing)", zorder=4,
    )
    ax.plot(
        t, y_long, color=BLUE, linestyle="-", linewidth=2.05,
        label="Longer cold (deep silencing)", zorder=5,
    )

    # Phase headers strictly inside axes top
    ax.text(1.0, 1.15, "Before\ncold", fontsize=6.1, color=GREY_DARK, ha="center", va="top", zorder=6)
    ax.text(3.9, 1.15, "Cold exposure\n(weeks)", fontsize=6.1, fontweight="bold", color=BLUE_DARK, ha="center", va="top", zorder=6)
    ax.text(7.9, 1.15, "After cold\n(warm)", fontsize=6.1, fontweight="bold", color=ORANGE_TXT, ha="center", va="top", zorder=6)

    # Quantitative silencing bracket placed cleanly inside the warm zone
    bx = 6.35
    ax.annotate(
        "", xy=(bx, 0.44), xytext=(bx, 0.09),
        arrowprops=dict(arrowstyle="<->,head_length=0.25,head_width=0.14", color=INK, linewidth=0.9),
        zorder=6,
    )
    ax.text(
        8.15, 0.27, "Silencing scales\nwith prior\ncold duration",
        fontsize=6.0, color=INK, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.15", facecolor=WHITE, edgecolor="none", alpha=0.84),
        zorder=7,
    )

    # Concise label for high expression
    ax.text(
        7.90, 0.86, "Flowering inhibited",
        fontsize=6.0, color=GREY_DARK, ha="center", va="top", zorder=6,
    )

    ax.set_xlim(0.0, t_max)
    ax.set_ylim(0.0, 1.20)
    ax.set_xticks((1.0, 3.9, 7.9))
    ax.set_xticklabels(("Warm", "Cold", "Return to warm"), fontsize=6.8)
    ax.set_yticks((0.0, 0.5, 1.0))
    ax.set_ylabel("Relative FLC expression", fontsize=8.0, color=INK)
    ax.set_title("FLC expression time course (illustrative)", fontsize=8.0, fontweight="bold", color=INK, pad=6)

    ax.legend(
        loc="upper center", bbox_to_anchor=(0.48, -0.18),
        ncol=1, frameon=False, fontsize=6.2, handlelength=2.0,
        labelspacing=0.30, borderaxespad=0.0,
    )


def draw_panel_b(ax, ax_gene):
    """Draw Panel (b): H3K27me3 enrichment profile across FLC + aligned locus map."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    x = np.linspace(0.0, 10.0, 450)
    nuc_lo = 1.65
    nuc_hi = 3.25
    nuc_c = 0.5 * (nuc_lo + nuc_hi)

    # Vertical nucleation region band
    ax.axvspan(nuc_lo, nuc_hi, facecolor=ORANGE_BG, alpha=0.75, zorder=0)
    ax.axvline(nuc_lo, color=ORANGE, linestyle=":", linewidth=0.65, alpha=0.75, zorder=1)
    ax.axvline(nuc_hi, color=ORANGE, linestyle=":", linewidth=0.65, alpha=0.75, zorder=1)

    # Illustrative H3K27me3 enrichment curves with clearly distinguishable baselines
    y_before = np.full_like(x, 0.045)

    peak_shape = np.exp(-0.5 * ((x - nuc_c) / 0.44) ** 2)
    y_cold_early = 0.075 + 0.37 * peak_shape
    y_cold_late = 0.075 + 0.79 * peak_shape

    left_rise = 1.0 / (1.0 + np.exp(-5.5 * (x - 1.50)))
    right_fall = 1.0 / (1.0 + np.exp(4.8 * (x - 8.75)))
    plateau = left_rise * right_fall
    y_after = 0.065 + 0.78 * plateau + 0.08 * peak_shape

    ax.plot(
        x, y_before, color=GREY_DARK, linestyle="--", linewidth=1.35,
        label="Before cold (active)", zorder=5.5,
    )
    ax.plot(
        x, y_cold_early, color=ORANGE, linestyle=":", linewidth=1.25,
        label="Early cold (nucleation)", zorder=3.5,
    )
    ax.fill_between(x, 0.075, y_cold_late, facecolor=ORANGE, alpha=0.14, zorder=2)
    ax.plot(
        x, y_cold_late, color=ORANGE, linestyle="-", linewidth=1.95,
        label="Late cold (PRC2 peak)", zorder=4,
    )
    ax.fill_between(x, 0.065, y_after, facecolor=BLUE, alpha=0.12, zorder=1.5)
    ax.plot(
        x, y_after, color=BLUE, linestyle="-", linewidth=2.0,
        label="After cold (PRC2 spread)", zorder=5,
    )

    # Upward arrow showing progressive nucleation increase during cold
    ax.annotate(
        "", xy=(nuc_c, 0.82), xytext=(nuc_c, 0.47),
        arrowprops=dict(arrowstyle="-|>,head_length=0.25,head_width=0.14", color=ORANGE_TXT, linewidth=1.0),
        zorder=6,
    )

    # Horizontal spreading arrow from nucleation region across FLC gene body
    ax.annotate(
        "", xy=(7.1, 0.93), xytext=(3.45, 0.93),
        arrowprops=dict(arrowstyle="-|>,head_length=0.30,head_width=0.16", color=BLUE, linewidth=1.25),
        zorder=6,
    )
    ax.text(
        6.15, 0.99, "PRC2 spreading\n(long-term silencing)",
        fontsize=6.1, fontweight="bold", color=BLUE_DARK,
        ha="center", va="bottom", zorder=7,
    )

    # Metastable nucleation label cleanly above peak
    ax.text(
        2.35, 0.99, "Nucleation\n(metastable)",
        fontsize=6.1, fontweight="bold", color=ORANGE_TXT,
        ha="center", va="bottom", zorder=7,
    )

    # Baseline label
    ax.text(
        6.10, 0.16, "Before cold (low H3K27me3)",
        fontsize=6.0, color=GREY_DARK, ha="center", va="bottom",
        bbox=dict(boxstyle="round,pad=0.12", facecolor=WHITE, edgecolor="none", alpha=0.82),
        zorder=7,
    )

    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(0.0, 1.26)
    ax.set_xticks(())
    ax.set_yticks((0.0, 0.5, 1.0))
    ax.set_ylabel("H3K27me3 enrichment", fontsize=8.0, color=INK)
    ax.set_title("H3K27me3 across FLC (illustrative)", fontsize=8.0, fontweight="bold", color=INK, pad=6)

    # Aligned schematic FLC locus map directly underneath Panel (b)
    ax_gene.axis("off")
    ax_gene.set_xlim(0.0, 10.0)
    ax_gene.set_ylim(0.0, 1.0)

    ax_gene.plot((0.55, 9.45), (0.66, 0.66), color=GREY_DARK, linewidth=1.0, zorder=1)
    ax_gene.text(0.28, 0.66, "5'", fontsize=6.4, fontweight="bold", color=GREY_DARK, ha="center", va="center")
    ax_gene.text(9.72, 0.66, "3'", fontsize=6.4, fontweight="bold", color=GREY_DARK, ha="center", va="center")

    ax_gene.add_patch(patches.Rectangle(
        (nuc_lo, 0.46), nuc_hi - nuc_lo, 0.40,
        facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=1.1, zorder=3,
    ))
    ax_gene.text(
        nuc_c, 0.18, "Nucleation region",
        fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=4,
    )

    ax_gene.add_patch(patches.Rectangle(
        (nuc_hi, 0.49), 8.75 - nuc_hi, 0.34,
        facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.85, zorder=2,
    ))
    ax_gene.text(
        0.5 * (nuc_hi + 8.75), 0.66, "FLC locus",
        fontsize=6.3, fontweight="bold", color=BLUE_DARK, ha="center", va="center", zorder=4,
    )

    handles, labels = ax.get_legend_handles_labels()
    ax_gene.legend(
        handles, labels,
        loc="upper center", bbox_to_anchor=(0.48, -0.18),
        ncol=2, frameon=False, fontsize=6.0, handlelength=1.6,
        columnspacing=0.85, handletextpad=0.45, labelspacing=0.30,
        borderaxespad=0.0,
    )


def main():
    configure_style()
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)

    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), dpi=300, facecolor=WHITE)

    ax_a = fig.add_axes((0.085, 0.25, 0.385, 0.63))
    ax_b = fig.add_axes((0.575, 0.32, 0.40, 0.56))
    ax_gene = fig.add_axes((0.575, 0.19, 0.40, 0.105))

    draw_panel_a(ax_a)
    draw_panel_b(ax_b, ax_gene)

    fig.text(0.012, 0.92, "a", fontsize=10.0, fontweight="bold", color=INK, va="bottom", ha="left")
    fig.text(0.505, 0.92, "b", fontsize=10.0, fontweight="bold", color=INK, va="bottom", ha="left")

    out_stem = os.path.join(outdir, "fig50_2_flc_cold_memory")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()