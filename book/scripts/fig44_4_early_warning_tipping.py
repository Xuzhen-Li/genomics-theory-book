# FILE: fig44_4_early_warning_tipping.py
"""Figure 44.4: Early-warning signals and their limits before ecological tipping points.

Schematic and illustrative stochastic trajectory drawn for this book from
Chapter 44 concepts and cited literature (refs 98, 104, 131, 138, 144, 145, 165,
166). Panel a illustrates shallowing stability basins (top) and an illustrative
stochastic trajectory exhibiting critical slowing down, rising variance, rising
autocorrelation, and flickering before an abrupt shift (bottom). Panel b
contrasts controlled whole-lake detection with observational natural freshwater
transitions and broader forecasting limits; not raw empirical data.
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


def _simulate_tipping_series():
    """Generate a reproducible illustrative state trajectory with slowing down and flickering."""
    rng = np.random.default_rng(SEED)
    n_steps = 360
    t = np.linspace(0.0, 100.0, n_steps)
    x = np.zeros(n_steps)

    state = 1.0
    for k in range(n_steps):
        tk = t[k]
        if tk < 42.0:
            phi = 0.25
            sigma = 0.060
            target = 1.0
            state = target + phi * (state - target) + rng.normal(0.0, sigma)
        elif tk < 72.0:
            frac = (tk - 42.0) / 30.0
            phi = 0.35 + 0.52 * frac
            sigma = 0.08 + 0.14 * frac
            target = 1.0 - 0.14 * frac
            state = target + phi * (state - target) + rng.normal(0.0, sigma)
            if 58.0 <= tk <= 60.8 or 66.0 <= tk <= 68.5:
                state = -0.78 + rng.normal(0.0, 0.07)
            elif 60.8 < tk <= 63.0 or 68.5 < tk <= 70.2:
                state = 0.70 + rng.normal(0.0, 0.08)
        else:
            phi = 0.32
            sigma = 0.070
            target = -1.05
            state = target + phi * (state - target) + rng.normal(0.0, sigma)
        x[k] = float(np.clip(state, -1.42, 1.42))
    return t, x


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

    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), facecolor="white")

    # Panel labels
    fig.text(0.012, 0.935, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom", ha="left")
    fig.text(0.505, 0.935, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom", ha="left")

    # =========================================================================
    # PANEL A (TOP): Stability potential wells illustrating resilience loss
    # =========================================================================
    ax_a1 = fig.add_axes((0.068, 0.655, 0.418, 0.260))
    ax_a1.set_xlim(0.0, 100.0)
    ax_a1.set_ylim(0.0, 100.0)
    ax_a1.axis("off")

    ax_a1.text(
        0.0, 94.0,
        f"Critical slowing down & flickering {_cite(98, 138, 166)}",
        fontsize=7.8, fontweight="bold", color=BLACK, ha="left", va="center", zorder=5
    )

    u = np.linspace(-1.35, 1.35, 120)

    # Well 1: Deep stable basin (high resilience)
    v1 = 0.55 * (u + 0.15) ** 4 + 0.35 * (u + 0.15) ** 2
    v1 = (v1 - v1.min()) / (v1.max() - v1.min())
    x1 = 15.5 + u * 9.5
    y1 = 30.0 + v1 * 41.0
    ax_a1.plot(x1, y1, color=BLUE, lw=1.4, zorder=3)
    ax_a1.scatter((14.1,), (34.5,), s=24, color=BLUE, edgecolor="white", linewidth=0.6, zorder=4)
    ax_a1.text(
        15.5, 12.5, "High resilience\n(fast recovery)",
        fontsize=6.0, fontweight="bold", color=BLUE_TXT, ha="center", va="center", linespacing=1.15, zorder=5
    )

    # Well 2: Shallow basin + emerging alternative basin
    v2 = 0.65 * (u ** 4) - 0.85 * (u ** 2) - 0.12 * u
    v2 = (v2 - v2.min()) / (v2.max() - v2.min())
    x2 = 50.5 + u * 10.2
    y2 = 30.0 + v2 * 40.0
    ax_a1.plot(x2, y2, color=ORANGE, lw=1.4, zorder=3)
    ax_a1.scatter((42.9,), (41.2,), s=24, color=ORANGE, edgecolor="white", linewidth=0.6, zorder=4)
    ax_a1.text(
        50.5, 12.5, "Slowing down\n(shallow basin)",
        fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", linespacing=1.15, zorder=5
    )

    # Well 3: Shifted alternative state
    v3 = 0.45 * (u ** 4) - 0.40 * (u ** 2) - 0.62 * u
    v3 = (v3 - v3.min()) / (v3.max() - v3.min())
    x3 = 85.0 + u * 9.8
    y3 = 30.0 + v3 * 41.0
    ax_a1.plot(x3, y3, color=RED, lw=1.4, zorder=3)
    ax_a1.scatter((93.6,), (34.8,), s=24, color=RED, edgecolor="white", linewidth=0.6, zorder=4)
    ax_a1.text(
        85.0, 12.5, "Alternative\nstate",
        fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", linespacing=1.15, zorder=5
    )

    # Connecting arrows between potential wells
    arr_well = dict(arrowstyle="-|>,head_length=3.6,head_width=2.2", color=GREY_TXT, lw=0.9, mutation_scale=1.0, zorder=4)
    ax_a1.annotate("", xy=(35.8, 53.0), xytext=(28.8, 53.0), arrowprops=arr_well)
    ax_a1.annotate("", xy=(71.2, 53.0), xytext=(64.2, 53.0), arrowprops=arr_well)

    # =========================================================================
    # PANEL A (BOTTOM): Illustrative time series approaching tipping threshold
    # =========================================================================
    ax_a2 = fig.add_axes((0.105, 0.145, 0.382, 0.460))
    t_sim, x_sim = _simulate_tipping_series()

    ax_a2.set_xlim(0.0, 100.0)
    ax_a2.set_ylim(-1.68, 1.90)

    # Regime background fills
    ax_a2.axvspan(0.0, 42.0, facecolor=BLUE_BG, alpha=0.55, edgecolor="none", zorder=0)
    ax_a2.axvspan(42.0, 72.0, facecolor=ORANGE_BG, alpha=0.85, edgecolor="none", zorder=0)
    ax_a2.axvspan(72.0, 100.0, facecolor=RED_BG, alpha=0.65, edgecolor="none", zorder=0)

    ax_a2.axhline(0.0, color=GREY_BAND, lw=0.6, ls=":", zorder=1)
    ax_a2.axvline(72.0, color=RED, lw=1.1, ls="--", zorder=2)

    ax_a2.plot(t_sim, x_sim, color=BLACK, lw=0.95, zorder=3)

    # In-panel regime annotations (inside axes bounds & WCAG >= 4.5)
    ax_a2.text(
        21.0, 1.56, "Baseline\nfluctuations",
        fontsize=6.1, fontweight="bold", color=BLUE_TXT, ha="center", va="center", linespacing=1.15, zorder=5
    )
    ax_a2.text(
        56.5, 1.56, "Rising variance &\nautocorrelation",
        fontsize=6.1, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", linespacing=1.15, zorder=5
    )
    ax_a2.text(
        86.5, 1.56, "Tipped\nregime",
        fontsize=6.1, fontweight="bold", color=RED_TXT, ha="center", va="center", linespacing=1.15, zorder=5
    )

    ax_a2.annotate(
        f"Flickering {_cite(166)}",
        xy=(59.5, -0.82), xytext=(36.5, -1.32),
        fontsize=6.1, fontweight="bold", color=ORANGE_TXT, ha="center", va="center",
        arrowprops=dict(
            arrowstyle="-|>,head_length=3.6,head_width=2.2",
            color=ORANGE_TXT, lw=0.9, mutation_scale=1.0, shrinkA=2, shrinkB=2
        ),
        zorder=6
    )

    ax_a2.text(
        73.8, 0.42, "Tipping\nthreshold",
        fontsize=6.0, fontweight="bold", color=RED_TXT, ha="left", va="center", linespacing=1.15, zorder=5
    )

    ax_a2.set_xticks((21.0, 57.0, 72.0, 87.0))
    ax_a2.set_xticklabels(("Early", "Pre-shift", "Tip", "Post"), fontsize=6.4)
    ax_a2.set_yticks((-1.05, 1.0))
    ax_a2.set_yticklabels(("Alt.", "Initial"), fontsize=6.5)
    ax_a2.set_xlabel("Gradual forcing / time (illustrative)", fontsize=7.5, color=BLACK, labelpad=4)
    ax_a2.set_ylabel("System state\n(illustrative)", fontsize=7.4, color=BLACK, labelpad=3)
    ax_a2.spines["top"].set_visible(False)
    ax_a2.spines["right"].set_visible(False)
    ax_a2.tick_params(length=2.5, width=0.5, pad=2.5)

    # =========================================================================
    # PANEL B: Controlled experiment vs natural freshwater transitions & limits
    # =========================================================================
    ax_b = fig.add_axes((0.518, 0.030, 0.470, 0.895))
    ax_b.set_xlim(0.0, 100.0)
    ax_b.set_ylim(0.0, 100.0)
    ax_b.axis("off")

    ax_b.text(
        1.0, 96.8, "Empirical tests and forecasting limits",
        fontsize=7.8, fontweight="bold", color=BLACK, ha="left", va="center", zorder=5
    )

    def add_box(ax, x, y, w, h, fc, ec, lw=0.9, ls="-", r=2.0, z=2):
        box = mpatches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=0.3,rounding_size={r}",
            facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=z
        )
        ax.add_patch(box)
        return box

    # Tier 1: Controlled whole-lake manipulation (ref 165)
    add_box(ax_b, 1.5, 68.5, 97.0, 23.0, GREEN_BG, GREEN, lw=1.0, r=2.2, z=2)
    ax_b.text(
        4.2, 87.3, f"Whole-lake manipulation (3-yr experiment) {_cite(165)}",
        fontsize=6.8, fontweight="bold", color=GREEN_TXT, ha="left", va="center", zorder=5
    )

    ax_b.plot((8.0, 92.0), (77.5, 77.5), color=GREY_TXT, lw=1.2, zorder=3)
    ax_b.plot((54.0, 92.0), (77.5, 77.5), color=GREEN, lw=2.8, zorder=4)
    ax_b.scatter((8.0, 54.0, 92.0), (77.5, 77.5, 77.5), s=22, color=GREEN_TXT, edgecolor="white", linewidth=0.5, zorder=5)
    ax_b.text(8.0, 72.0, "Yr 0", fontsize=6.0, color=GREY_DARK, ha="center", va="center", zorder=5)
    ax_b.text(54.0, 72.0, "Signals detected", fontsize=6.0, fontweight="bold", color=GREEN_TXT, ha="center", va="center", zorder=5)
    ax_b.text(92.0, 72.0, "Yr 3", fontsize=6.0, color=GREY_DARK, ha="center", va="center", zorder=5)
    ax_b.text(73.0, 82.0, ">1 yr before shift completed", fontsize=6.1, fontweight="bold", color=BLACK, ha="center", va="center", zorder=5)

    # Tier 2: Natural freshwater transitions (ref 104)
    add_box(ax_b, 1.5, 32.0, 97.0, 32.5, ORANGE_BG, ORANGE, lw=1.0, r=2.2, z=2)
    ax_b.text(
        4.2, 60.2, f"Natural freshwater transitions (5 shifts, 4 indicators) {_cite(104)}",
        fontsize=6.7, fontweight="bold", color=ORANGE_TXT, ha="left", va="center", zorder=5
    )

    rows = (
        (51.4, "Variable reliability", "Performance differed across 5 shifts"),
        (43.4, "Low agreement", "Four common indicators rarely agreed"),
        (35.4, "State choice", "Needed system-specific variables"),
    )
    for ry, tag, desc in rows:
        add_box(ax_b, 4.2, ry - 2.6, 28.5, 5.4, "white", ORANGE, lw=0.7, r=1.2, z=3)
        ax_b.text(18.45, ry + 0.1, tag, fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", zorder=5)
        ax_b.text(35.2, ry + 0.1, desc, fontsize=6.0, color=BLACK, ha="left", va="center", zorder=5)

    # Tier 3: Broader practical & theoretical limits (refs 131, 144, 145)
    add_box(ax_b, 1.5, 2.0, 97.0, 26.0, RED_BG, RED, lw=1.0, r=2.2, z=2)
    ax_b.text(
        4.2, 24.0, "Broader limits to tipping-point forecasting",
        fontsize=6.8, fontweight="bold", color=RED_TXT, ha="left", va="center", zorder=5
    )

    cards = (
        (3.8, 29.5, f"Model errors {_cite(131)}", "Severe false-alarm\nor missed signals"),
        (35.25, 29.5, f"Spatial evasion {_cite(144)}", "Pattern formation\ncan evade tipping"),
        (66.7, 29.5, f"Fast drivers {_cite(145)}", "Rapid forcing or\nmultiple stressors"),
    )
    for cx, cw, ctitle, cbody in cards:
        add_box(ax_b, cx, 4.2, cw, 16.0, "white", RED, lw=0.7, r=1.4, z=3)
        ax_b.text(cx + 0.5 * cw, 16.4, ctitle, fontsize=6.0, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=5)
        ax_b.text(cx + 0.5 * cw, 9.0, cbody, fontsize=6.0, color=BLACK, ha="center", va="center", linespacing=1.18, zorder=5)

    os.makedirs(outdir, exist_ok=True)
    path_noext = os.path.join(outdir, "fig44_4_early_warning_tipping")
    check_and_save(fig, path_noext)
    plt.close(fig)


if __name__ == "__main__":
    arg_idx = 1
    out = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    build_figure(out)