# FILE: fig44_3_four_processes_continuum.py
"""Figure 44.3: Four processes of community assembly and the niche-neutral continuum.

Schematic and benchmark summary drawn for this book from Chapter 44 concepts and
cited literature (refs 1, 5, 85, 101). Panel a shows Vellend's four assembly
processes and the neutral equivalence limit; Panel b (top) shows a conceptual
schematic of the selection-drift phase transition; Panel b (bottom) summarises
the cited iCAMP process partition for warming grassland microbial communities
(not raw empirical data).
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

# House palette (STYLE_SPEC_batch6_v1.md)
BLUE = "#1F72AE"
BLUE_TXT = "#155480"
ORANGE = "#F77E12"
ORANGE_TXT = "#A34F00"
GREEN = "#119B76"
GREEN_TXT = "#0B6E52"
RED = "#CC312C"
RED_TXT = "#B0201C"
PURPLE = "#595594"
BLACK = "#1A1A1A"
GREY_DARK = "#4A4A4A"
GREY_TXT = "#6B6B6B"
GREY_BAND = "#BFBFBF"
GREY_LIGHT = "#F0F0F0"

BLUE_BG = "#DEE4F0"
RED_BG = "#F6DEDE"
GREEN_BG = "#EDF8F4"
ORANGE_BG = "#FDF3E7"
GREY_BG = "#F2F2F2"


def _cite(*nums):
    return "[" + ", ".join(str(n) for n in nums) + "]"


def _rel_luminance(rgb):
    r, g, b = rgb
    def _lin(c):
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def _contrast_ratio(fg_rgb, bg_rgb):
    l1 = _rel_luminance(fg_rgb)
    l2 = _rel_luminance(bg_rgb)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _blend_over(rgba, bg_rgb):
    r, g, b, a = rgba
    br, bg_c, bb = bg_rgb
    return (
        r * a + br * (1.0 - a),
        g * a + bg_c * (1.0 - a),
        b * a + bb * (1.0 - a),
    )


def _infer_text_bg(txt, renderer, fig):
    white = (1.0, 1.0, 1.0)
    bp = txt.get_bbox_patch()
    if bp is not None and bp.get_visible():
        fc = mcolors.to_rgba(bp.get_facecolor())
        _, _, _, bp_a = fc
        if bp_a > 0.0:
            return _blend_over(fc, white)

    ax = txt.axes
    if ax is None:
        return white

    bg = white
    if ax.patch is not None and ax.patch.get_visible() and ax.get_frame_on():
        ax_fc = mcolors.to_rgba(ax.patch.get_facecolor())
        _, _, _, ax_a = ax_fc
        if ax_a > 0.0:
            bg = _blend_over(ax_fc, bg)

    tb = txt.get_window_extent(renderer=renderer)
    cx, cy = 0.5 * (tb.x0 + tb.x1), 0.5 * (tb.y0 + tb.y1)
    t_z = txt.get_zorder()
    patches_below = sorted(
        (p for p in ax.patches if p.get_visible() and p.get_zorder() <= t_z),
        key=lambda p: p.get_zorder(),
    )
    for p in patches_below:
        if not p.get_fill():
            continue
        fc = mcolors.to_rgba(p.get_facecolor())
        _, _, _, p_a = fc
        if p_a <= 0.0:
            continue
        try:
            contains, _ = p.contains_point((cx, cy))
        except Exception:
            pb = p.get_window_extent(renderer=renderer)
            contains = pb.contains(cx, cy)
        if contains:
            bg = _blend_over(fc, bg)
    return bg


def check_and_save(fig, path_noext):
    """Run typography, WCAG contrast, bounds, frame-crossing, and overlap checks; save PNG + SVG."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    fig_w, fig_h = fig.bbox.width, fig.bbox.height

    items = list()
    for t in fig.texts:
        if t.get_visible() and t.get_text().strip():
            items.append((f"fig.text({t.get_text()!r})", t, None, False))

    for idx, ax in enumerate(fig.axes):
        title_candidates = (
            (f"ax({idx}).title", ax.title),
            (f"ax({idx}).left_title", getattr(ax, "_left_title", None)),
            (f"ax({idx}).right_title", getattr(ax, "_right_title", None)),
            (f"ax({idx}).xlabel", ax.xaxis.label),
            (f"ax({idx}).ylabel", ax.yaxis.label),
        )
        for name, t in title_candidates:
            if t is not None and t.get_visible() and t.get_text().strip():
                items.append((f"{name}({t.get_text()!r})", t, ax, False))

        if ax.axison:
            xlo, xhi = sorted(ax.get_xlim())
            ylo, yhi = sorted(ax.get_ylim())
            for tick in ax.xaxis.get_major_ticks():
                loc = tick.get_loc()
                lbl = tick.label1
                if tick.get_visible() and lbl.get_visible() and lbl.get_text().strip():
                    if xlo - 1e-6 * abs(xhi - xlo) <= loc <= xhi + 1e-6 * abs(xhi - xlo):
                        items.append((f"ax({idx}).xtick({lbl.get_text()!r})", lbl, ax, False))
            for tick in ax.yaxis.get_major_ticks():
                loc = tick.get_loc()
                lbl = tick.label1
                if tick.get_visible() and lbl.get_visible() and lbl.get_text().strip():
                    if ylo - 1e-6 * abs(yhi - ylo) <= loc <= yhi + 1e-6 * abs(yhi - ylo):
                        items.append((f"ax({idx}).ytick({lbl.get_text()!r})", lbl, ax, False))

        for t in ax.texts:
            if t.get_visible() and t.get_text().strip():
                items.append((f"ax({idx}).text({t.get_text()!r})", t, ax, True))

        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            for t in leg.get_texts():
                if t.get_visible() and t.get_text().strip():
                    items.append((f"ax({idx}).legend({t.get_text()!r})", t, ax, False))
            lt = leg.get_title()
            if lt.get_visible() and lt.get_text().strip():
                items.append((f"ax({idx}).legend_title({lt.get_text()!r})", lt, ax, False))

    errors = list()
    bboxes = list()

    for label, t, ax, is_annot in items:
        fs = t.get_fontsize()
        if fs < 6.0 - 1e-9:
            errors.append(f"Font size < 6.0 pt ({fs:.2f} pt): {label}")

        fg_rgba = mcolors.to_rgba(t.get_color())
        bg_rgb = _infer_text_bg(t, renderer, fig)
        fg_rgb = _blend_over(fg_rgba, bg_rgb)
        cr = _contrast_ratio(fg_rgb, bg_rgb)
        if cr < 4.5:
            errors.append(f"WCAG contrast {cr:.2f} < 4.5: {label} (fg={fg_rgb}, bg={bg_rgb})")

        bb = t.get_window_extent(renderer=renderer)
        if bb.width <= 0 or bb.height <= 0:
            continue
        if bb.x0 < 2.0 or bb.y0 < 2.0 or bb.x1 > fig_w - 2.0 or bb.y1 > fig_h - 2.0:
            errors.append(
                f"Text outside figure 2 px margin: {label} "
                f"(bbox=({bb.x0:.1f},{bb.y0:.1f},{bb.x1:.1f},{bb.y1:.1f}), fig=({fig_w:.1f},{fig_h:.1f}))"
            )

        if is_annot and ax is not None and ax.axison:
            ab = ax.get_window_extent(renderer=renderer)
            crosses_x = (bb.x0 < ab.x0 < bb.x1) or (bb.x0 < ab.x1 < bb.x1)
            crosses_y = (bb.y0 < ab.y0 < bb.y1) or (bb.y0 < ab.y1 < bb.y1)
            if crosses_x or crosses_y:
                errors.append(
                    f"Annotation crosses data axes frame: {label} "
                    f"(text=({bb.x0:.1f},{bb.y0:.1f},{bb.x1:.1f},{bb.y1:.1f}), "
                    f"ax=({ab.x0:.1f},{ab.y0:.1f},{ab.x1:.1f},{ab.y1:.1f}))"
                )

        bboxes.append((label, bb))

    pad = 1.0
    n_bb = len(bboxes)
    for i in range(n_bb):
        l1, b1 = bboxes[i]
        for j in range(i + 1, n_bb):
            l2, b2 = bboxes[j]
            ox = min(b1.x1, b2.x1) - max(b1.x0, b2.x0)
            oy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ox > pad and oy > pad:
                errors.append(f"Text overlap ({ox:.1f}x{oy:.1f} px): {l1} <-> {l2}")

    if errors:
        raise RuntimeError("Layout/style gate failed:\n  - " + "\n  - ".join(errors))

    fig.savefig(path_noext + ".png", dpi=300)
    fig.savefig(path_noext + ".svg")
    print(f"OK: passed all checks and saved {path_noext}.png and {path_noext}.svg")


def build_figure(outdir):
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

    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="white")

    # Panel letters
    fig.text(0.012, 0.935, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom", ha="left")
    fig.text(0.505, 0.935, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom", ha="left")

    # =========================================================================
    # PANEL A: Four classes of community assembly process (schematic; refs 1, 5)
    # =========================================================================
    ax_a = fig.add_axes((0.016, 0.030, 0.472, 0.895))
    ax_a.set_xlim(0.0, 100.0)
    ax_a.set_ylim(0.0, 100.0)
    ax_a.axis("off")

    ax_a.text(
        1.5, 96.8, f"Four processes of community assembly {_cite(1)}",
        fontsize=8.0, fontweight="bold", color=BLACK, ha="left", va="center", zorder=5
    )

    def add_box(ax, x, y, w, h, fc, ec, lw=0.9, ls="-", r=2.0, z=2):
        box = mpatches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=0.3,rounding_size={r}",
            facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=z
        )
        ax.add_patch(box)
        return box

    # Top row: processes adding species
    add_box(ax_a, 1.5, 74.8, 44.5, 16.2, GREEN_BG, GREEN, lw=1.0, r=2.2, z=2)
    ax_a.text(23.75, 86.4, "1. Speciation", fontsize=7.1, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)
    ax_a.text(23.75, 79.6, "Creates new species\n(adds species to pool)", fontsize=6.2, color=BLACK, ha="center", va="center", linespacing=1.25, zorder=5)

    add_box(ax_a, 54.0, 74.8, 44.5, 16.2, GREY_BG, PURPLE, lw=1.0, r=2.2, z=2)
    ax_a.text(76.25, 86.4, "2. Dispersal", fontsize=7.1, fontweight="bold", color=PURPLE, ha="center", va="center", zorder=5)
    ax_a.text(76.25, 79.6, "Movement across space\n(adds colonising species)", fontsize=6.2, color=BLACK, ha="center", va="center", linespacing=1.25, zorder=5)

    # Downward arrows into Local Community
    arrow_down = dict(arrowstyle="-|>,head_length=4.2,head_width=2.6", lw=1.1, mutation_scale=1.0, zorder=4)
    ax_a.annotate("", xy=(23.75, 63.2), xytext=(23.75, 73.8), arrowprops=dict(color=GREEN, **arrow_down))
    ax_a.annotate("", xy=(76.25, 63.2), xytext=(76.25, 73.8), arrowprops=dict(color=PURPLE, **arrow_down))
    ax_a.text(
        50.0, 68.5, "Add species\nto community",
        fontsize=6.2, fontweight="bold", color=GREY_DARK, ha="center", va="center", linespacing=1.18, zorder=5
    )

    # Central container: Local community
    add_box(ax_a, 1.2, 26.2, 97.6, 36.2, "#FAFAFA", GREY_TXT, lw=0.8, r=2.4, z=1)
    ax_a.text(50.0, 58.3, "Local community", fontsize=7.4, fontweight="bold", color=BLACK, ha="center", va="center", zorder=5)
    ax_a.text(50.0, 52.8, "Processes shaping relative abundances:", fontsize=6.2, style="italic", color=GREY_DARK, ha="center", va="center", zorder=5)

    # Three inner abundance-shaping cards with comfortable margins
    add_box(ax_a, 3.0, 28.4, 29.8, 20.6, BLUE_BG, BLUE, lw=0.9, r=1.8, z=2)
    ax_a.text(17.9, 44.2, "3. Selection", fontsize=6.7, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5)
    ax_a.text(17.9, 35.3, "Deterministic\nfitness\ndifferences", fontsize=6.1, color=BLACK, ha="center", va="center", linespacing=1.22, zorder=5)

    add_box(ax_a, 35.1, 28.4, 29.8, 20.6, ORANGE_BG, ORANGE, lw=0.9, r=1.8, z=2)
    ax_a.text(50.0, 44.2, "4. Ecological drift", fontsize=6.5, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
    ax_a.text(50.0, 35.3, "Stochastic\nabundance\nchanges", fontsize=6.1, color=BLACK, ha="center", va="center", linespacing=1.22, zorder=5)

    add_box(ax_a, 67.2, 28.4, 29.8, 20.6, GREY_BG, PURPLE, lw=0.9, r=1.8, z=2)
    ax_a.text(82.1, 44.2, "Ongoing dispersal", fontsize=6.4, fontweight="bold", color=PURPLE, ha="center", va="center", zorder=5)
    ax_a.text(82.1, 35.3, "Repeated\nimmigration\ninput", fontsize=6.1, color=BLACK, ha="center", va="center", linespacing=1.22, zorder=5)

    # Dashed arrow from Local Community bottom border to Neutral equivalence limit
    ax_a.annotate(
        "", xy=(50.0, 17.8), xytext=(50.0, 25.5),
        arrowprops=dict(
            arrowstyle="-|>,head_length=4.0,head_width=2.5",
            color=ORANGE_TXT, lw=1.0, ls="--", mutation_scale=1.0, zorder=4
        )
    )

    # Bottom callout: Neutral equivalence limit
    add_box(ax_a, 1.5, 1.5, 97.0, 15.2, GREY_BG, GREY_TXT, lw=0.8, ls="--", r=2.0, z=2)
    ax_a.text(50.0, 12.6, f"Neutral equivalence limit {_cite(5)}", fontsize=6.9, fontweight="bold", color=BLACK, ha="center", va="center", zorder=5)
    ax_a.text(
        50.0, 6.2, "Absent stabilising niches and equal per capita fitness",
        fontsize=6.2, color=GREY_DARK, ha="center", va="center", zorder=5
    )

    # =========================================================================
    # PANEL B (TOP): Niche-neutral continuum & phase transition (refs 5, 85)
    # =========================================================================
    ax_b1 = fig.add_axes((0.618, 0.575, 0.362, 0.310))
    ax_b1.set_xlim(0.0, 10.0)
    ax_b1.set_ylim(0.0, 1.08)

    # Background regime zones
    ax_b1.axvspan(0.0, 4.4, facecolor=ORANGE_BG, edgecolor="none", zorder=0)
    ax_b1.axvspan(4.4, 5.6, facecolor=GREY_BG, edgecolor="none", zorder=0)
    ax_b1.axvspan(5.6, 10.0, facecolor=BLUE_BG, edgecolor="none", zorder=0)
    ax_b1.axvline(5.0, color=GREY_TXT, lw=0.8, ls="--", zorder=1)

    # Smooth conceptual phase-dominance curves
    x = np.linspace(0.15, 9.85, 240)
    sel_curve = 0.08 + 0.84 / (1.0 + np.exp(-1.55 * (x - 5.0)))
    drift_curve = 1.0 - sel_curve

    ax_b1.plot(x, drift_curve, color=ORANGE, lw=1.7, zorder=3)
    ax_b1.plot(x, sel_curve, color=BLUE, lw=1.7, zorder=3)

    # In-panel regime labels (verified WCAG >= 4.5 on respective shaded fills)
    ax_b1.text(2.05, 0.58, "Drift-dominated\nneutral phase", fontsize=6.2, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", linespacing=1.18, zorder=5)
    ax_b1.text(7.95, 0.58, "Selection-dominated\nniche phase", fontsize=6.2, fontweight="bold", color=BLUE_TXT, ha="center", va="center", linespacing=1.18, zorder=5)
    ax_b1.text(1.0, 0.99, "Drift", fontsize=6.3, fontweight="bold", color=ORANGE_TXT, ha="left", va="center", zorder=5)
    ax_b1.text(9.0, 0.99, "Selection", fontsize=6.3, fontweight="bold", color=BLUE_TXT, ha="right", va="center", zorder=5)

    ax_b1.set_title(f"Niche–neutral continuum (schematic) {_cite(5, 85)}", fontsize=7.5, fontweight="bold", color=BLACK, loc="left", pad=5)
    ax_b1.set_xticks((1.2, 5.0, 8.8))
    ax_b1.set_xticklabels(("Neutral\nlimit", "Phase\ntransition", "Strong niche\nselection"), fontsize=6.3)
    ax_b1.set_yticks((0.0, 0.5, 1.0))
    ax_b1.set_yticklabels(("0", "0.5", "1"), fontsize=6.5)
    ax_b1.set_ylabel("Relative role\n(schematic)", fontsize=7.0, color=BLACK)
    ax_b1.spines["top"].set_visible(False)
    ax_b1.spines["right"].set_visible(False)
    ax_b1.tick_params(length=2.5, width=0.5, pad=2)

    # =========================================================================
    # PANEL B (BOTTOM): Warming grassland microbes (iCAMP; ref 101)
    # =========================================================================
    ax_b2 = fig.add_axes((0.618, 0.125, 0.362, 0.275))

    labels = ("'Drift'", "Homogeneous\nselection", "Other")
    values = (59.0, 38.0, 3.0)
    bar_colors = (ORANGE, BLUE, GREY_BAND)
    txt_colors = (ORANGE_TXT, BLUE, GREY_TXT)
    y_pos = np.array((2.0, 1.0, 0.0))

    ax_b2.barh(y_pos, values, height=0.58, color=bar_colors, edgecolor="none", zorder=2)

    for yp, val, tc in zip(y_pos, values, txt_colors):
        ax_b2.text(
            val + 1.8, yp, f"{val:.0f}%",
            fontsize=6.8, fontweight="bold", color=tc, ha="left", va="center", zorder=5
        )

    ax_b2.set_xlim(0.0, 74.0)
    ax_b2.set_ylim(-0.55, 2.55)
    ax_b2.set_xticks((0, 20, 40, 60))
    ax_b2.set_xticklabels(("0%", "20%", "40%", "60%"), fontsize=6.5)
    ax_b2.set_yticks(y_pos)
    ax_b2.set_yticklabels(labels, fontsize=6.5, color=BLACK)
    ax_b2.set_xlabel(f"Estimated assembly share (iCAMP) {_cite(101)}", fontsize=7.2, color=BLACK, labelpad=3)
    ax_b2.set_title(f"Warming grassland microbes {_cite(101)}", fontsize=7.5, fontweight="bold", color=BLACK, loc="left", pad=5)

    ax_b2.spines["top"].set_visible(False)
    ax_b2.spines["right"].set_visible(False)
    ax_b2.tick_params(length=2.5, width=0.5, pad=2)

    os.makedirs(outdir, exist_ok=True)
    path_noext = os.path.join(outdir, "fig44_3_four_processes_continuum")
    check_and_save(fig, path_noext)
    plt.close(fig)


if __name__ == "__main__":
    arg_idx = 1
    out = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    build_figure(out)