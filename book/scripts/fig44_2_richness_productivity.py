# FILE: fig44_2_richness_productivity.py
"""Figure 44.2: Plant species richness and ecosystem productivity across experiments and time.

Illustrative curves and cited quantitative benchmarks drawn for this book from
Chapter 44 text and cited literature (refs 20, 61, 67, 68). Panel a shows cited
benchmark ratios of 1.7x mixture mean across 44 experiments and 2.7x in
16-species plots over 7 years alongside an illustrative log-linear trend.
Panel b illustrates the shift from saturating early richness effects to
stronger, more linear curves over 13-15 years as complementarity increases
(not raw empirical plot data).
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
        "legend.fontsize": 6.4,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    fig = plt.figure(figsize=(160.0 * MM, 80.0 * MM), facecolor="white")

    fig.text(0.012, 0.930, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom", ha="left")
    fig.text(0.512, 0.930, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom", ha="left")

    # =========================================================================
    # PANEL A: Biomass-richness benchmarks across grassland experiments
    # =========================================================================
    ax_a = fig.add_axes((0.095, 0.165, 0.390, 0.715))
    ax_a.set_xlim(0.2, 17.6)
    ax_a.set_ylim(0.75, 3.15)

    s_grid = np.linspace(1.0, 16.0, 200)
    # Illustrative log-linear curve anchored at monoculture (1, 1.0) and 16-species benchmark (16, 2.7)
    y_loglin = 1.0 + 1.7 * (np.log(s_grid) / np.log(16.0))

    # Reference baselines
    ax_a.axhline(1.0, color=GREY_TXT, lw=0.8, ls=":", zorder=1)
    ax_a.axhline(1.7, color=BLUE, lw=1.1, ls="--", zorder=2)

    # Illustrative log-linear curve
    ax_a.plot(s_grid, y_loglin, color=GREEN, lw=1.8, zorder=3, label=f"Illustrative log-linear trend {_cite(20)}")

    # Cited benchmark endpoints
    ax_a.scatter((1.0,), (1.0,), s=26, color=GREY_DARK, edgecolor="white", linewidth=0.7, zorder=4)
    ax_a.scatter((16.0,), (2.7,), s=36, color=GREEN, edgecolor="white", linewidth=0.8, zorder=5)

    # Clean in-axes annotations
    ax_a.text(
        17.1, 0.88, "Monoculture = 1.0×",
        fontsize=6.2, color=GREY_TXT, ha="right", va="center", zorder=5
    )

    ax_a.text(
        17.1, 1.77, f"Mixture mean: 1.7× (44 exp. {_cite(68)})",
        fontsize=6.2, fontweight="bold", color=BLUE, ha="right", va="bottom", zorder=5
    )

    ax_a.annotate(
        f"16-species plots (7 yr):\n2.7× monoculture {_cite(61)}",
        xy=(15.45, 2.70), xytext=(8.2, 2.70),
        fontsize=6.3, fontweight="bold", color=GREEN_TXT,
        ha="center", va="center", linespacing=1.22,
        arrowprops=dict(
            arrowstyle="-|>,head_length=4.0,head_width=2.5",
            color=GREEN, lw=1.0, mutation_scale=1.0, shrinkA=3, shrinkB=2
        ),
        zorder=6
    )

    # Synthesis summary box in open lower-right area
    ax_a.text(
        17.0, 1.32,
        f"44-experiment synthesis {_cite(68)}:\n79% > mean monoculture\n12% > best monoculture",
        fontsize=6.1, color=BLUE_TXT, ha="right", va="center", linespacing=1.25,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.7),
        zorder=6
    )

    ax_a.legend(loc="upper left", frameon=False, handlelength=1.8, borderaxespad=0.3)
    ax_a.set_title(f"Biomass–richness benchmarks {_cite(20, 61, 68)}", fontsize=7.8, fontweight="bold", color=BLACK, loc="left", pad=6)
    ax_a.set_xlabel("Plant species richness (S)", fontsize=7.8, color=BLACK, labelpad=4)
    ax_a.set_ylabel("Relative aboveground biomass\n(× monoculture)", fontsize=7.6, color=BLACK, labelpad=4)
    ax_a.set_xticks((1, 4, 8, 12, 16))
    ax_a.set_yticks((1.0, 1.5, 2.0, 2.5, 3.0))
    ax_a.set_yticklabels(("1.0", "1.5", "2.0", "2.5", "3.0"))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.tick_params(length=2.5, width=0.5, pad=2.5)

    # =========================================================================
    # PANEL B: Temporal shift from saturating to steeper, more linear (refs 67, 68)
    # =========================================================================
    ax_b = fig.add_axes((0.595, 0.165, 0.388, 0.715))
    ax_b.set_xlim(0.2, 17.6)
    ax_b.set_ylim(0.75, 3.15)

    # Smooth strictly ordered illustrative curves (y_late > y_mid > y_early for all S > 1)
    s_rel = s_grid - 1.0
    y_early = 1.0 + 0.68 * (1.0 - np.exp(-0.24 * s_rel))           # saturating (<= 5 yr)
    y_mid = 1.0 + 1.25 * (1.0 - np.exp(-0.135 * s_rel))            # intermediate
    y_late = 1.0 + 0.175 * s_rel - 0.0032 * (s_rel ** 2)           # stronger, nearly linear (13-15 yr)

    ax_b.axhline(1.0, color=GREY_TXT, lw=0.8, ls=":", zorder=1)
    ax_b.fill_between(s_grid, y_early, y_late, color=BLUE_BG, alpha=0.40, zorder=1)

    ax_b.plot(s_grid, y_early, color=ORANGE, lw=1.8, zorder=3, label="Early (≤ 5 yr): saturating")
    ax_b.plot(s_grid, y_mid, color=PURPLE, lw=1.4, ls="--", zorder=3, label="Intermediate years")
    ax_b.plot(s_grid, y_late, color=BLUE, lw=2.0, zorder=4, label="Long-term (13–15 yr): more linear")

    # Vertical progression arrow at S=14.0 showing rising complementarity over time
    s_arr = 14.0
    sr = s_arr - 1.0
    y_lo = 1.0 + 0.68 * (1.0 - np.exp(-0.24 * sr))
    y_hi = 1.0 + 0.175 * sr - 0.0032 * (sr ** 2)
    ax_b.annotate(
        "", xy=(s_arr, y_hi - 0.06), xytext=(s_arr, y_lo + 0.06),
        arrowprops=dict(
            arrowstyle="-|>,head_length=4.2,head_width=2.6",
            color=BLUE_TXT, lw=1.1, mutation_scale=1.0
        ),
        zorder=5
    )
    ax_b.text(
        14.5, 2.34, "Time",
        fontsize=6.3, fontweight="bold", color=BLUE_TXT, ha="left", va="center", zorder=6
    )

    # Callout box cleanly placed in open lower-right area below early curve
    ax_b.text(
        17.0, 1.22,
        f"Rising complementarity\nas redundancy fades {_cite(67, 68)}",
        fontsize=6.2, fontweight="bold", color=BLUE_TXT, ha="right", va="center", linespacing=1.22,
        bbox=dict(boxstyle="round,pad=0.32", facecolor=GREY_BG, edgecolor=BLUE, linewidth=0.7),
        zorder=6
    )

    ax_b.text(
        1.1, 0.88, "Monoculture = 1.0×",
        fontsize=6.2, color=GREY_TXT, ha="left", va="center", zorder=5
    )

    ax_b.legend(loc="upper left", frameon=False, handlelength=1.8, borderaxespad=0.3)
    ax_b.set_title(f"Temporal strengthening (illustrative) {_cite(67, 68)}", fontsize=7.8, fontweight="bold", color=BLACK, loc="left", pad=6)
    ax_b.set_xlabel("Plant species richness (S)", fontsize=7.8, color=BLACK, labelpad=4)
    ax_b.set_ylabel("Relative biomass\n(illustrative scale)", fontsize=7.6, color=BLACK, labelpad=4)
    ax_b.set_xticks((1, 4, 8, 12, 16))
    ax_b.set_yticks((1.0, 1.5, 2.0, 2.5, 3.0))
    ax_b.set_yticklabels(("1.0", "1.5", "2.0", "2.5", "3.0"))
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)
    ax_b.tick_params(length=2.5, width=0.5, pad=2.5)

    os.makedirs(outdir, exist_ok=True)
    path_noext = os.path.join(outdir, "fig44_2_richness_productivity")
    check_and_save(fig, path_noext)
    plt.close(fig)


if __name__ == "__main__":
    arg_idx = 1
    out = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    build_figure(out)