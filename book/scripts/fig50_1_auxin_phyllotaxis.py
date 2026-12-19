# FILE: fig50_1_auxin_phyllotaxis.py
"""Figure 50.1: Auxin flux at the shoot apex and spiral phyllotaxis.

Schematic / illustrative diagram drawn from Chapter 50 concepts and cited
values (refs 1, 2, 18, 19, 20); not raw empirical data.

Panel (a): Longitudinal schematic of the shoot apical meristem showing upward
polar auxin transport through the epidermis / outermost cell layer (L1),
polar PIN1 localisation concentrating auxin at a future primordium site (I1)
at a minimal distance from existing primordia (P1, P2) that act as sinks.
Panel (b): Top-down schematic of the resulting spiral arrangement of lateral
organs separated by the most common divergence angle of 137.5 deg (the golden
angle).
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
GREEN_MID = "#A6DFCE"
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
        "legend.fontsize": 6.5,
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


def _apex_contour(u):
    """Smooth parametric curve (x, y) for the shoot apical meristem contour."""
    x = 3.65 * u
    y_dome = 2.45 * np.exp(-((x / 1.85) ** 2))
    y_p1 = 0.85 * np.exp(-(((x + 2.55) / 0.72) ** 2))
    y_i1 = 0.28 * np.exp(-(((x - 1.15) / 0.48) ** 2))
    y_p2 = 0.72 * np.exp(-(((x - 2.85) / 0.68) ** 2))
    y_drop = -0.22 * (x ** 2) * 0.20
    y = y_dome + y_p1 + y_i1 + y_p2 + y_drop - 0.10
    return x, y


def draw_panel_a(ax):
    """Draw Panel (a): longitudinal section of shoot apical meristem."""
    ax.axis("off")
    ax.set_xlim(-4.75, 4.75)
    ax.set_ylim(-2.12, 3.72)
    ax.set_aspect("equal", anchor="S")

    # Outer contour and inner subepidermal boundary (L1 thickness)
    u_fine = np.linspace(-1.0, 1.0, 320)
    ox, oy = _apex_contour(u_fine)
    dx = np.gradient(ox)
    dy = np.gradient(oy)
    norm = np.hypot(dx, dy)
    nx = dy / norm
    ny = -dx / norm
    l1_thick = 0.36
    ix = ox + l1_thick * nx
    iy = oy + l1_thick * ny

    i_start = 0
    i_end = len(ox) - 1
    y_base = min(float(iy[i_start]), float(iy[i_end])) - 0.18

    # Subepidermal tissue body fill meeting the exact inner corners of L1
    body_x = np.concatenate((
        np.array((ix[i_start],)),
        ix,
        np.array((ix[i_end], ix[i_end], ix[i_start])),
    ))
    body_y = np.concatenate((
        np.array((y_base,)),
        iy,
        np.array((y_base, y_base, y_base)),
    ))
    ax.add_patch(patches.Polygon(
        list(zip(body_x, body_y)), closed=True,
        facecolor="#F5F7FA", edgecolor="#9AA6B2", linewidth=0.6, zorder=1,
    ))

    # Subtle internal L2 dashed contour line strictly above y_base
    l2x = ox + 0.72 * nx
    l2y = oy + 0.72 * ny
    mask_l2 = l2y > (y_base + 0.12)
    ax.plot(l2x[mask_l2], l2y[mask_l2], color="#CBD4DF", linewidth=0.55, linestyle="--", zorder=2)

    # Subtle internal provascular sink-drain strands staying inside meristem body
    t_s = np.linspace(0.0, 1.0, 40)
    vx1 = -2.35 + 1.32 * (t_s ** 1.35)
    vy1 = 0.62 - 1.52 * t_s
    ax.plot(vx1, vy1, color=BLUE_BG, linewidth=5.0, solid_capstyle="round", zorder=2)

    vx2 = 2.65 - 1.42 * (t_s ** 1.35)
    vy2 = 0.34 - 1.24 * t_s
    ax.plot(vx2, vy2, color=BLUE_BG, linewidth=5.0, solid_capstyle="round", zorder=2)

    # Tiled epidermal (L1) cells along full contour (-1.0 to 1.0)
    n_cells = 24
    u_edges = np.linspace(-1.0, 1.0, n_cells + 1)
    ex, ey = _apex_contour(u_edges)
    edx = np.gradient(ex)
    edy = np.gradient(ey)
    enorm = np.hypot(edx, edy)
    enx = edy / enorm
    eny = -edx / enorm
    eix = ex + l1_thick * enx
    eiy = ey + l1_thick * eny

    x_i1 = 1.15
    x_p1 = -2.55
    x_p2 = 2.85

    for k in range(n_cells):
        k_next = k + 1
        quad = (
            (ex[k], ey[k]),
            (ex[k_next], ey[k_next]),
            (eix[k_next], eiy[k_next]),
            (eix[k], eiy[k]),
        )
        xc = 0.5 * (ex[k] + ex[k_next])

        dist_i1 = abs(xc - x_i1)
        dist_p1 = abs(xc - x_p1)
        dist_p2 = abs(xc - x_p2)
        if dist_i1 < 0.34:
            cell_fc = ORANGE
            cell_ec = ORANGE_TXT
        elif dist_i1 < 0.68:
            cell_fc = "#FBD0A2"
            cell_ec = "#B56A24"
        elif dist_p1 < 0.50 or dist_p2 < 0.50:
            cell_fc = GREEN_BG
            cell_ec = GREEN_TXT
        else:
            cell_fc = "#EDF2F8"
            cell_ec = "#7C8B99"

        ax.add_patch(patches.Polygon(
            quad, closed=True, facecolor=cell_fc, edgecolor=cell_ec,
            linewidth=0.55, zorder=3,
        ))

        if xc < -2.65:
            pin_side = "right"
        elif xc < -1.85:
            pin_side = "left"
        elif xc < 0.95:
            pin_side = "right"
        elif xc < 1.32:
            pin_side = "both_in"
        elif xc < 2.25:
            pin_side = "left"
        elif xc < 2.85:
            pin_side = "right"
        else:
            pin_side = "left"

        if pin_side == "right":
            px_a = ex[k_next] - 0.06 * (ex[k_next] - ex[k])
            py_a = ey[k_next] - 0.06 * (ey[k_next] - ey[k])
            px_b = eix[k_next] - 0.06 * (eix[k_next] - eix[k])
            py_b = eiy[k_next] - 0.06 * (eiy[k_next] - eiy[k])
            ax.plot((px_a, px_b), (py_a, py_b), color=RED, linewidth=1.75, solid_capstyle="butt", zorder=5)
        elif pin_side == "left":
            px_a = ex[k] + 0.06 * (ex[k_next] - ex[k])
            py_a = ey[k] + 0.06 * (ey[k_next] - ey[k])
            px_b = eix[k] + 0.06 * (eix[k_next] - eix[k])
            py_b = eiy[k] + 0.06 * (eiy[k_next] - eiy[k])
            ax.plot((px_a, px_b), (py_a, py_b), color=RED, linewidth=1.75, solid_capstyle="butt", zorder=5)

    # Auxin maximum glow halo at I1
    _ix_i1, iy_i1 = _apex_contour(np.array((x_i1 / 3.65,)))
    y_i1_surf = float(np.squeeze(iy_i1))
    ax.add_patch(patches.Circle(
        (x_i1, y_i1_surf - 0.16), 0.46, facecolor=ORANGE, edgecolor="none",
        alpha=0.22, zorder=2.5,
    ))

    # Upward epidermal auxin flux arrows
    arrow_kw_blue = dict(
        arrowstyle="-|>,head_length=0.35,head_width=0.20",
        color=BLUE, linewidth=1.35, zorder=6,
    )
    ax.annotate(
        "", xy=(-3.12, 1.32), xytext=(-3.92, -0.05),
        arrowprops=dict(connectionstyle="arc3,rad=-0.12", **arrow_kw_blue),
    )
    ax.annotate(
        "", xy=(0.76, 2.66), xytext=(-1.12, 2.28),
        arrowprops=dict(connectionstyle="arc3,rad=-0.26", **arrow_kw_blue),
    )
    ax.annotate(
        "", xy=(1.60, 2.18), xytext=(2.26, 1.44),
        arrowprops=dict(connectionstyle="arc3,rad=0.14", **arrow_kw_blue),
    )
    ax.annotate(
        "", xy=(3.35, 0.95), xytext=(3.96, -0.22),
        arrowprops=dict(connectionstyle="arc3,rad=0.12", **arrow_kw_blue),
    )

    # Internal sink drainage arrows inside existing primordia P1 and P2
    arrow_kw_sink = dict(
        arrowstyle="-|>,head_length=0.35,head_width=0.20",
        color=GREEN_TXT, linewidth=1.35, zorder=6,
    )
    ax.annotate(
        "", xy=(-1.08, -0.82), xytext=(-2.32, 0.62),
        arrowprops=dict(connectionstyle="arc3,rad=0.14", **arrow_kw_sink),
    )
    ax.annotate(
        "", xy=(1.28, -0.82), xytext=(2.62, 0.34),
        arrowprops=dict(connectionstyle="arc3,rad=-0.14", **arrow_kw_sink),
    )

    # Minimal distance double-headed arrow between P1 sink and I1 site
    ax.annotate(
        "", xy=(0.70, 1.24), xytext=(-1.88, 0.96),
        arrowprops=dict(
            arrowstyle="<->,head_length=0.28,head_width=0.16",
            color=PURPLE, linewidth=1.05, linestyle="--", zorder=6,
        ),
    )
    ax.text(
        -0.55, 0.88, "Minimal distance",
        fontsize=6.2, fontweight="bold", color=PURPLE,
        ha="center", va="top",
        bbox=dict(boxstyle="round,pad=0.14", facecolor=WHITE, edgecolor="none", alpha=0.88),
        zorder=7,
    )

    # SAM label cleanly centered inside dome below L1 wall
    ax.text(
        -0.12, 1.56, "SAM",
        fontsize=6.8, fontweight="bold", color=GREY_DARK,
        ha="center", va="center", zorder=7,
    )

    # Future primordium (I1) callout pointing directly to orange I1 cell
    ax.annotate(
        "Future primordium (I1)\nauxin maximum",
        xy=(1.25, 2.12), xytext=(1.88, 3.22),
        fontsize=6.3, fontweight="bold", color=ORANGE_TXT,
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=0.65),
        arrowprops=dict(arrowstyle="-|>,head_length=0.26,head_width=0.14", color=ORANGE_TXT, linewidth=0.9),
        zorder=8,
    )

    # Epidermis / L1 label (top left)
    ax.annotate(
        "Epidermis (L1)\nupward auxin flux",
        xy=(-0.60, 2.52), xytext=(-2.65, 3.22),
        fontsize=6.3, color=BLUE_DARK,
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=BLUE_BG, edgecolor=BLUE, linewidth=0.6),
        arrowprops=dict(arrowstyle="-|>,head_length=0.26,head_width=0.14", color=BLUE, linewidth=0.85),
        zorder=8,
    )

    # Left existing primordium (P1) sink callout
    ax.annotate(
        "Existing primordium\nP1 (auxin sink)",
        xy=(-2.58, 1.12), xytext=(-2.82, 2.02),
        fontsize=6.1, color=GREEN_TXT, fontweight="bold",
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.20", facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.55),
        arrowprops=dict(arrowstyle="-|>,head_length=0.24,head_width=0.13", color=GREEN_TXT, linewidth=0.8),
        zorder=8,
    )

    # Right existing primordium (P2) sink callout
    ax.annotate(
        "Existing\nP2 (sink)",
        xy=(2.92, 0.80), xytext=(3.68, 1.52),
        fontsize=6.1, color=GREEN_TXT, fontweight="bold",
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.20", facecolor=GREEN_BG, edgecolor=GREEN, linewidth=0.55),
        arrowprops=dict(arrowstyle="-|>,head_length=0.24,head_width=0.13", color=GREEN_TXT, linewidth=0.8),
        zorder=8,
    )

    ax.text(
        0.10, -0.58, "Auxin drained\ninto stem",
        fontsize=6.0, color=GREEN_TXT, ha="center", va="center", zorder=7,
    )

    # Compact legend strip at bottom of Panel (a)
    leg_y = -1.68
    ax.add_patch(patches.FancyBboxPatch(
        (-4.52, -2.04), 9.04, 0.72,
        boxstyle="round,pad=0.05,rounding_size=0.14",
        facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.5, zorder=2,
    ))
    ax.plot((-4.28, -4.28), (leg_y - 0.16, leg_y + 0.16), color=RED, linewidth=2.2, zorder=5)
    ax.text(-4.10, leg_y, "Polar PIN1", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)

    ax.annotate(
        "", xy=(-1.92, leg_y), xytext=(-2.48, leg_y),
        arrowprops=dict(arrowstyle="-|>,head_length=0.26,head_width=0.15", color=BLUE, linewidth=1.3),
        zorder=5,
    )
    ax.text(-1.82, leg_y, "Auxin flux", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)

    ax.add_patch(patches.Rectangle(
        (0.05, leg_y - 0.14), 0.30, 0.28,
        facecolor=ORANGE, edgecolor=ORANGE_TXT, linewidth=0.6, zorder=5,
    ))
    ax.text(0.45, leg_y, "Auxin peak", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)

    ax.annotate(
        "", xy=(2.85, leg_y), xytext=(2.28, leg_y),
        arrowprops=dict(arrowstyle="-|>,head_length=0.26,head_width=0.15", color=GREEN_TXT, linewidth=1.3),
        zorder=5,
    )
    ax.text(2.95, leg_y, "Sink drain", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)


def draw_panel_b(ax):
    """Draw Panel (b): top-down view of spiral phyllotaxis (137.5 deg golden angle)."""
    ax.axis("off")
    ax.set_xlim(-4.35, 4.95)
    ax.set_ylim(-4.55, 3.85)
    ax.set_aspect("equal", anchor="S")

    cx = -0.35
    cy = 0.05
    golden_deg = 137.5
    theta0_deg = 100.0

    # Subtle outer boundary ring of apex rosette
    ax.add_patch(patches.Circle(
        (cx, cy), 3.05, facecolor="#FAFCFB", edgecolor="#D8E2DC",
        linewidth=0.6, linestyle=":", zorder=0.5,
    ))

    # Central shoot apical meristem (SAM)
    ax.add_patch(patches.Circle(
        (cx, cy), 0.56, facecolor=BLUE_BG, edgecolor=BLUE,
        linewidth=0.85, zorder=4,
    ))
    ax.text(
        cx, cy, "SAM", fontsize=6.4, fontweight="bold", color=BLUE_DARK,
        ha="center", va="center", zorder=5,
    )

    # Vogel spiral positions for I1 (k=0) and P1..P13 (k=1..13)
    organs = []
    n_organs = 14
    for k in range(n_organs):
        ang_deg = theta0_deg - k * golden_deg
        ang_rad = np.deg2rad(ang_deg)
        rad = 0.82 + 0.50 * np.sqrt(float(k))
        ox = cx + rad * np.cos(ang_rad)
        oy = cy + rad * np.sin(ang_rad)
        size = 0.24 + 0.019 * k
        label = "I1" if k == 0 else f"P{k}"
        organs.append((k, ox, oy, rad, ang_deg, size, label))

    # Subtle generative spiral connecting I1 -> P4
    k_cont = np.linspace(0.0, 4.0, 220)
    ang_cont = np.deg2rad(theta0_deg - k_cont * golden_deg)
    rad_cont = 0.82 + 0.50 * np.sqrt(k_cont)
    sx = cx + rad_cont * np.cos(ang_cont)
    sy = cy + rad_cont * np.sin(ang_cont)
    ax.plot(sx, sy, color=GREY_BAND, linewidth=0.65, linestyle=":", zorder=1.5)

    # Dashed radial rays from SAM center through I1 (k=0) and P1 (k=1) out to outer arc
    idx_i1 = 0
    idx_p1 = 1
    _k0, _x0, _y0, _r0, ang0, _s0, _l0 = organs[idx_i1]
    _k1, _x1, _y1, _r1, ang1, _s1, _l1 = organs[idx_p1]

    arc_r = 3.22
    ray_len = 3.38
    for ang_d in (ang0, ang1):
        ar = np.deg2rad(ang_d)
        ax.plot(
            (cx, cx + ray_len * np.cos(ar)),
            (cy, cy + ray_len * np.sin(ar)),
            color=RED, linewidth=0.95, linestyle="--", zorder=2.5,
        )

    # Unobstructed outer golden-angle dimension arc spanning ang1 (-37.5 deg) to ang0 (100 deg)
    arc_patch = patches.Arc(
        (cx, cy), 2.0 * arc_r, 2.0 * arc_r,
        angle=0.0, theta1=ang1, theta2=ang0,
        color=RED, linewidth=1.35, zorder=3.0,
    )
    ax.add_patch(arc_patch)

    # Arrowheads at ends of the outer golden-angle arc
    for end_deg, sign in ((ang0 - 1.5, 1.0), (ang1 + 1.5, -1.0)):
        er = np.deg2rad(end_deg)
        er_prev = np.deg2rad(end_deg - sign * 4.0)
        ax.annotate(
            "",
            xy=(cx + arc_r * np.cos(er), cy + arc_r * np.sin(er)),
            xytext=(cx + arc_r * np.cos(er_prev), cy + arc_r * np.sin(er_prev)),
            arrowprops=dict(arrowstyle="-|>,head_length=0.25,head_width=0.14", color=RED, linewidth=1.0),
            zorder=3.2,
        )

    # Draw lateral organs (oldest first so youngest stay prominent)
    for k, ox, oy, _rad, _ang, size, label in reversed(organs):
        if k == 0:
            fc = ORANGE_BG
            ec = ORANGE
            tc = ORANGE_TXT
            lw = 1.25
        elif k <= 3:
            fc = GREEN_BG
            ec = GREEN
            tc = GREEN_TXT
            lw = 1.0
        else:
            fc = GREEN_MID
            ec = GREEN_TXT
            tc = INK
            lw = 0.75

        ax.add_patch(patches.Circle(
            (ox, oy), size, facecolor=fc, edgecolor=ec,
            linewidth=lw, zorder=5,
        ))
        ax.text(
            ox, oy, label,
            fontsize=6.0,
            fontweight="bold" if k <= 3 else "normal",
            color=tc, ha="center", va="center", zorder=6,
        )

    # Golden angle label cleanly positioned beside the outer arc in open right margin
    ptr_ang = np.deg2rad(38.0)
    ax.annotate(
        "137.5°\nGolden angle",
        xy=(cx + arc_r * np.cos(ptr_ang), cy + arc_r * np.sin(ptr_ang)),
        xytext=(3.68, 2.75),
        fontsize=6.4, fontweight="bold", color=RED_TXT,
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor=RED_BG, edgecolor=RED, linewidth=0.65),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.24,head_width=0.13",
            color=RED, linewidth=0.9,
        ),
        zorder=8,
    )

    # Compact legend strip at bottom of Panel (b), matching Panel (a) height
    leg_y = -4.02
    ax.add_patch(patches.FancyBboxPatch(
        (-4.15, -4.44), 8.90, 0.84,
        boxstyle="round,pad=0.06,rounding_size=0.18",
        facecolor=GREY_BG, edgecolor=GREY_BAND, linewidth=0.5, zorder=2,
    ))

    ax.add_patch(patches.Circle((-3.75, leg_y), 0.18, facecolor=ORANGE_BG, edgecolor=ORANGE, linewidth=1.15, zorder=5))
    ax.text(-3.42, leg_y, "Future (I1)", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)

    ax.add_patch(patches.Circle((-1.10, leg_y), 0.18, facecolor=GREEN_BG, edgecolor=GREEN, linewidth=1.0, zorder=5))
    ax.text(-0.77, leg_y, "Young (P1–P3)", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)

    ax.add_patch(patches.Circle((2.05, leg_y), 0.18, facecolor=GREEN_MID, edgecolor=GREEN_TXT, linewidth=0.8, zorder=5))
    ax.text(2.38, leg_y, "Older (P4–P13)", fontsize=6.1, color=INK, ha="left", va="center", zorder=5)


def main():
    configure_style()
    arg_idx = 1
    outdir = sys.argv[arg_idx] if len(sys.argv) > arg_idx else "."
    os.makedirs(outdir, exist_ok=True)

    fig = plt.figure(figsize=(160.0 * MM, 84.0 * MM), dpi=300, facecolor=WHITE)

    ax_a = fig.add_axes((0.02, 0.03, 0.49, 0.85))
    ax_b = fig.add_axes((0.525, 0.03, 0.46, 0.85))

    draw_panel_a(ax_a)
    draw_panel_b(ax_b)

    # Horizontally aligned panel letters and titles at the top
    fig.text(0.012, 0.92, "a", fontsize=10.0, fontweight="bold", color=INK, va="bottom", ha="left")
    fig.text(
        0.265, 0.925, "Auxin flux and PIN1 polarity at the shoot apex",
        fontsize=8.0, fontweight="bold", color=INK, va="bottom", ha="center",
    )
    fig.text(0.515, 0.92, "b", fontsize=10.0, fontweight="bold", color=INK, va="bottom", ha="left")
    fig.text(
        0.755, 0.925, "Spiral phyllotaxis (137.5° golden angle)",
        fontsize=8.0, fontweight="bold", color=INK, va="bottom", ha="center",
    )

    out_stem = os.path.join(outdir, "fig50_1_auxin_phyllotaxis")
    check_and_save(fig, out_stem)
    plt.close(fig)


if __name__ == "__main__":
    main()