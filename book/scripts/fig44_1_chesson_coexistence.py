# FILE: fig44_1_chesson_coexistence.py
"""Figure 44.1: Stabilising and equalising mechanisms in modern coexistence theory.

Theoretical phase diagram and illustrative invasibility curves drawn for this
book from Chapter 44 concepts and cited literature (refs 3, 5, 31, 33, 133).
Panel a shows the coexistence phase boundary relating stabilising niche
differences to average fitness inequality, delineating stable coexistence,
competitive exclusion, priority effects (negative niche differences), and the
neutral limit. Panel b illustrates the invasibility criterion (per capita growth
rate versus focal species relative abundance) and cites the serpentine annual
plant experiment; not raw empirical plot data.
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
        "legend.fontsize": 6.2,
        "axes.linewidth": 0.5,
        "axes.grid": False,
        "svg.fonttype": "none",
        "savefig.dpi": 300,
    })

    fig = plt.figure(figsize=(160.0 * MM, 82.0 * MM), facecolor="white")

    # Panel labels
    fig.text(0.012, 0.930, "a", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom", ha="left")
    fig.text(0.506, 0.930, "b", fontsize=10.0, fontweight="bold", color=BLACK, va="bottom", ha="left")

    # =========================================================================
    # PANEL A: Chesson coexistence phase plane (stabilising vs equalising)
    # =========================================================================
    ax_a = fig.add_axes((0.088, 0.168, 0.392, 0.712))
    ax_a.set_xlim(-0.74, 0.78)
    ax_a.set_ylim(0.88, 3.65)

    n_neg = np.linspace(-0.74, 0.0, 120)
    y_prio = 1.0 - n_neg  # boundary between priority effects and exclusion

    n_pos = np.linspace(0.0, 0.726, 200)
    y_coex = 1.0 / (1.0 - n_pos)  # coexistence boundary 1 / (1 - niche_diff)

    # Shaded regions using STYLE_SPEC soft fills
    ax_a.fill_between(n_pos, 1.0, np.minimum(y_coex, 3.65), facecolor=GREEN_BG, edgecolor="none", zorder=0)
    ax_a.fill_between(n_neg, 1.0, y_prio, facecolor=ORANGE_BG, edgecolor="none", zorder=0)
    ax_a.fill_between(n_neg, y_prio, 3.65, facecolor=RED_BG, alpha=0.65, edgecolor="none", zorder=0)
    ax_a.fill_between(n_pos, np.minimum(y_coex, 3.65), 3.65, facecolor=RED_BG, alpha=0.65, edgecolor="none", zorder=0)

    # Reference axes at 0 niche difference and equal fitness (1.0)
    ax_a.axvline(0.0, color=GREY_TXT, lw=0.7, ls=":", zorder=1)
    ax_a.axhline(1.0, color=GREY_TXT, lw=0.7, ls=":", zorder=1)

    # Exact theoretical boundary curves
    ax_a.plot(n_pos, y_coex, color=GREEN, lw=1.8, zorder=3)
    ax_a.plot(n_neg, y_prio, color=ORANGE, lw=1.6, ls="--", zorder=3)

    # Neutral limit point at (0, 1.0)
    ax_a.scatter((0.0,), (1.0,), s=34, color=PURPLE, edgecolor="white", linewidth=0.8, zorder=6)

    # Region labels cleanly clear of curves and dotted lines
    ax_a.text(
        -0.36, 3.30, "Competitive exclusion",
        fontsize=6.8, fontweight="bold", color=RED_TXT, ha="center", va="center", zorder=5
    )
    ax_a.text(
        0.54, 1.38, "Stable\ncoexistence",
        fontsize=6.5, fontweight="bold", color=GREEN_TXT, ha="center", va="center", linespacing=1.18, zorder=5
    )
    ax_a.text(
        -0.56, 1.15, f"Priority\neffects {_cite(133)}",
        fontsize=6.0, fontweight="bold", color=ORANGE_TXT, ha="center", va="center", linespacing=1.15, zorder=5
    )

    # Neutral limit annotation cleanly clear of Priority effects and x = 0 dotted line
    ax_a.annotate(
        f"Neutral\nlimit {_cite(5)}",
        xy=(-0.03, 1.06), xytext=(-0.22, 1.82),
        fontsize=6.1, fontweight="bold", color=PURPLE, ha="center", va="center", linespacing=1.15,
        arrowprops=dict(
            arrowstyle="-|>,head_length=3.6,head_width=2.2",
            color=PURPLE, lw=0.9, mutation_scale=1.0, shrinkA=2, shrinkB=3
        ),
        zorder=6
    )

    # Conceptual mechanism vectors toward coexistence (placed cleanly in x > 0)
    ax_a.annotate(
        "", xy=(0.56, 2.74), xytext=(0.11, 2.74),
        arrowprops=dict(
            arrowstyle="-|>,head_length=4.0,head_width=2.5",
            color=BLUE_TXT, lw=1.2, mutation_scale=1.0
        ),
        zorder=5
    )
    ax_a.text(
        0.34, 2.92, f"Stabilising {_cite(3)}",
        fontsize=6.2, fontweight="bold", color=BLUE_TXT, ha="center", va="center", zorder=5
    )

    ax_a.annotate(
        "", xy=(0.11, 1.78), xytext=(0.11, 2.68),
        arrowprops=dict(
            arrowstyle="-|>,head_length=4.0,head_width=2.5",
            color=PURPLE, lw=1.2, mutation_scale=1.0
        ),
        zorder=5
    )
    ax_a.text(
        0.15, 2.26, f"Equalising\n{_cite(3, 33)}",
        fontsize=6.1, fontweight="bold", color=PURPLE, ha="left", va="center", linespacing=1.15, zorder=5
    )

    ax_a.set_title(f"Niche vs fitness differences {_cite(3, 5)}", fontsize=7.8, fontweight="bold", color=BLACK, loc="left", pad=6)
    ax_a.set_xlabel("Stabilising niche difference", fontsize=7.6, color=BLACK, labelpad=4)
    ax_a.set_ylabel("Average fitness ratio\n(≥ 1, equal at 1.0)", fontsize=7.5, color=BLACK, labelpad=4)
    ax_a.set_xticks((-0.6, 0.0, 0.6))
    ax_a.set_xticklabels(("Negative", "0", "Positive"), fontsize=6.5)
    ax_a.set_yticks((1.0, 1.5, 2.0, 2.5, 3.0, 3.5))
    ax_a.spines["top"].set_visible(False)
    ax_a.spines["right"].set_visible(False)
    ax_a.tick_params(length=2.5, width=0.5, pad=2.5)

    # =========================================================================
    # PANEL B: Invasibility criterion & negative frequency dependence
    # =========================================================================
    ax_b = fig.add_axes((0.588, 0.168, 0.376, 0.712))
    ax_b.set_xlim(-0.04, 1.04)
    ax_b.set_ylim(-0.56, 0.70)

    p = np.linspace(0.0, 1.0, 160)
    r_niche = 0.44 - 0.70 * p          # negative frequency dependence; p* = 0.629; end = -0.26
    r_neutral = np.zeros_like(p)       # neutral equivalence
    r_excl = np.full_like(p, -0.20)    # exclusion without stabilising niches

    # Shading for positive low-density growth
    ax_b.axhspan(0.0, 0.70, facecolor=GREEN_BG, alpha=0.35, edgecolor="none", zorder=0)
    ax_b.axhline(0.0, color=GREY_TXT, lw=0.7, ls="-", zorder=1)

    ax_b.plot(p, r_niche, color=GREEN, lw=2.0, zorder=4, label=f"Stabilising niches {_cite(3)}")
    ax_b.plot(p, r_neutral, color=PURPLE, lw=1.4, ls="--", zorder=3, label=f"Neutral equivalence {_cite(5)}")
    ax_b.plot(p, r_excl, color=RED, lw=1.6, ls=":", zorder=3, label="Exclusion (no niches)")

    # Low-density recovery (p=0) and stable interior equilibrium (p*)
    p_star = 0.44 / 0.70
    ax_b.scatter((0.0,), (0.44,), s=32, color=GREEN, edgecolor="white", linewidth=0.8, zorder=5)
    ax_b.scatter((p_star,), (0.0,), s=34, color=BLUE, edgecolor="white", linewidth=0.8, zorder=5)

    # Recovery annotation well clear of legend on the right
    ax_b.annotate(
        "Positive growth\nwhen rare",
        xy=(0.03, 0.43), xytext=(0.24, 0.56),
        fontsize=6.1, fontweight="bold", color=GREEN_TXT, ha="center", va="center", linespacing=1.18,
        arrowprops=dict(
            arrowstyle="-|>,head_length=3.6,head_width=2.2",
            color=GREEN, lw=0.9, mutation_scale=1.0, shrinkA=2, shrinkB=2
        ),
        zorder=6
    )

    # Stable equilibrium callout
    ax_b.annotate(
        "Stable equilibrium",
        xy=(p_star, 0.03), xytext=(0.76, 0.22),
        fontsize=6.0, fontweight="bold", color=BLUE_TXT, ha="center", va="center",
        arrowprops=dict(
            arrowstyle="-|>,head_length=3.6,head_width=2.2",
            color=BLUE, lw=0.9, mutation_scale=1.0, shrinkA=2, shrinkB=2
        ),
        zorder=6
    )

    # Cited empirical anchor box strictly below all three curves (y <= -0.33 < -0.26)
    ax_b.text(
        0.02, -0.43,
        f"Serpentine annual plants {_cite(31)}:\nGrowth rose when rare; >50% higher Shannon diversity",
        fontsize=6.0, color=GREEN_TXT, ha="left", va="center", linespacing=1.22,
        bbox=dict(boxstyle="round,pad=0.28", facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.7),
        zorder=6
    )

    ax_b.legend(loc="upper right", frameon=False, handlelength=1.7, borderaxespad=0.3)
    ax_b.set_title(f"Invasibility criterion (illustrative) {_cite(3, 31)}", fontsize=7.8, fontweight="bold", color=BLACK, loc="left", pad=6)
    ax_b.set_xlabel("Focal species relative abundance", fontsize=7.6, color=BLACK, labelpad=4)
    ax_b.set_ylabel("Per capita growth rate\n(illustrative)", fontsize=7.5, color=BLACK, labelpad=4)
    ax_b.set_xticks((0.0, 0.25, 0.5, 0.75, 1.0))
    ax_b.set_xticklabels(("0\n(rare)", "0.25", "0.5", "0.75", "1.0\n(common)"), fontsize=6.2)
    ax_b.set_yticks((-0.4, -0.2, 0.0, 0.2, 0.4, 0.6))
    ax_b.spines["top"].set_visible(False)
    ax_b.spines["right"].set_visible(False)
    ax_b.tick_params(length=2.5, width=0.5, pad=2.5)

    os.makedirs(outdir, exist_ok=True)
    path_noext = os.path.join(outdir, "fig44_1_chesson_coexistence")
    check_and_save(fig, path_noext)
    plt.close(fig)


if __name__ == "__main__":
    arg_idx = 1
    out = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    build_figure(out)