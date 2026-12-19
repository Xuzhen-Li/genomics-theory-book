"""Figure 25.4: satellite turnover routes that do not by themselves measure drive.

Usage: python -B fig25_4_satellite_turnover_routes.py OUTDIR
No random numbers.

Panel (a) is the Arabidopsis centromere cycle: a satellite array
(CEN180 in Naish et al. 2021; AthCEN178 in Wlodzimierz et al. 2023)
is homogenised into a new satellite, then invaded by ATHILA
retrotransposons that disrupt the array.
Panel (b) is human T2T centromere organisation: layered alpha-satellite
expansions, with an active CENP-A hypomethylated core and older
flanking layers (Altemose et al. 2022).
"""
import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle
import bookstyle as bs

W_MM = 176.0
H_MM = 96.0


def fx(mm):
    return mm / W_MM


def fy(mm):
    return mm / H_MM


def rbox(ax, x, y, w, h, fc, ec="#333333", lw=0.7, z=2):
    ax.add_patch(FancyBboxPatch(
        (fx(x), fy(y)), fx(w), fy(h),
        boxstyle="round,pad=0,rounding_size=0.008",
        mutation_aspect=H_MM / W_MM,
        fc=fc, ec=ec, lw=lw, transform=ax.transAxes, zorder=z,
    ))


def arrow(ax, x1, y1, x2, y2, color="#333333"):
    ax.add_patch(FancyArrowPatch(
        (fx(x1), fy(y1)), (fx(x2), fy(y2)),
        arrowstyle="-|>", mutation_scale=8, lw=0.8, color=color,
        transform=ax.transAxes, zorder=4, shrinkA=0, shrinkB=0,
    ))


def satellite_block(ax, x, y, w, h, fc, n):
    ax.add_patch(Rectangle(
        (fx(x), fy(y)), fx(w), fy(h),
        fc=fc, ec="#333333", lw=0.6, transform=ax.transAxes, zorder=3,
    ))
    gap = w / float(n)
    for i in range(1, n):
        ax.plot(
            [fx(x + i * gap), fx(x + i * gap)], [fy(y), fy(y + h)],
            color="#333333", lw=0.4, transform=ax.transAxes, zorder=4,
        )


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    bs.setup()
    plt.rcParams["font.family"] = ["Liberation Sans"]

    fig = plt.figure(figsize=(W_MM * bs.MM, H_MM * bs.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.text(fx(4.0), fy(92.5), "a", fontsize=10, fontweight="bold", va="top")
    ax.text(fx(92.0), fy(92.5), "b", fontsize=10, fontweight="bold", va="top")
    ax.text(
        fx(10.5), fy(92.5), "Arabidopsis centromere cycle",
        fontsize=8, fontweight="bold", va="top",
    )
    ax.text(
        fx(98.5), fy(92.5), "Human layered expansions",
        fontsize=8, fontweight="bold", va="top",
    )
    ax.text(
        fx(88.0), fy(5.2),
        "Turnover routes do not by themselves measure drive",
        ha="center", va="center", fontsize=7, transform=ax.transAxes,
    )

    # Panel a: CEN178 array, homogenisation, ATHILA invasion, disrupted array.
    rbox(ax, 8.0, 62.0, 34.0, 20.0, bs.BLUE_BG)
    satellite_block(ax, 11.0, 70.2, 28.0, 6.2, "#FFFFFF", 7)
    ax.text(fx(25.0), fy(65.6), "AthCEN178 / CEN180 array", ha="center",
            va="center", fontsize=7, transform=ax.transAxes, zorder=5)

    rbox(ax, 50.0, 62.0, 34.0, 20.0, "#FFFFFF")
    satellite_block(ax, 53.0, 70.4, 28.0, 6.0, bs.BLUE_BG, 7)
    ax.text(fx(67.0), fy(65.8), "homogenisation /\nnew satellite", ha="center",
            va="center", fontsize=7, transform=ax.transAxes, zorder=5,
            linespacing=1.2)

    rbox(ax, 50.0, 28.0, 34.0, 20.0, bs.RED_BG)
    satellite_block(ax, 53.0, 37.4, 8.4, 6.0, "#FFFFFF", 3)
    ax.add_patch(Rectangle(
        (fx(61.4), fy(37.4)), fx(11.2), fy(6.0),
        fc=bs.ORANGE, ec="#333333", lw=0.6,
        transform=ax.transAxes, zorder=5,
    ))
    satellite_block(ax, 72.6, 37.4, 8.4, 6.0, "#FFFFFF", 3)
    ax.text(fx(67.0), fy(40.4), "ATHILA", ha="center", va="center",
            fontsize=7, color="#000000", transform=ax.transAxes, zorder=6)
    ax.text(fx(67.0), fy(31.6), "ATHILA invasion", ha="center",
            va="center", fontsize=7, transform=ax.transAxes, zorder=5)

    rbox(ax, 8.0, 28.0, 34.0, 20.0, "#FFFFFF")
    satellite_block(ax, 11.0, 37.4, 8.4, 6.0, bs.BLUE_BG, 3)
    ax.add_patch(Rectangle(
        (fx(19.4), fy(37.4)), fx(11.2), fy(6.0),
        fc=bs.ORANGE, ec="#333333", lw=0.6,
        transform=ax.transAxes, zorder=5,
    ))
    satellite_block(ax, 30.6, 37.4, 8.4, 6.0, bs.GREY_LIGHT, 3)
    ax.text(fx(25.0), fy(40.4), "ATHILA", ha="center", va="center",
            fontsize=7, color="#000000", transform=ax.transAxes, zorder=6)
    ax.text(fx(25.0), fy(31.6), "disrupted array", ha="center",
            va="center", fontsize=7, transform=ax.transAxes, zorder=5)

    arrow(ax, 42.4, 72.0, 49.6, 72.0)
    arrow(ax, 67.0, 61.6, 67.0, 48.4)
    arrow(ax, 49.6, 38.0, 42.4, 38.0)
    arrow(ax, 25.0, 48.4, 25.0, 61.6)
    ax.text(fx(46.0), fy(55.0), "cycle", ha="center", va="center",
            fontsize=7, transform=ax.transAxes)

    ax.text(
        fx(46.0), fy(16.6),
        "Homogenisation and ATHILA invasion\nreplace satellite sequence without a drive assay",
        ha="center", va="center", fontsize=7, transform=ax.transAxes,
        linespacing=1.25,
    )

    # Panel b: layered alpha-satellite expansions with an active core.
    ax.text(fx(133.0), fy(82.4), "layered expansions", ha="center",
            va="center", fontsize=7.5, transform=ax.transAxes)

    layers = [
        (98.0, 18.0, bs.GREY_LIGHT),
        (116.0, 12.0, "#D9D3EA"),
        (128.0, 10.0, bs.BLUE_BG),
        (138.0, 12.0, "#D9D3EA"),
        (150.0, 18.0, bs.GREY_LIGHT),
    ]
    y0, h = 48.0, 16.0
    for x, w, fc in layers:
        ax.add_patch(Rectangle(
            (fx(x), fy(y0)), fx(w), fy(h),
            fc=fc, ec="#333333", lw=0.6,
            transform=ax.transAxes, zorder=3,
        ))
        n = 4 if w >= 16.0 else 3
        gap = w / float(n)
        for i in range(1, n):
            ax.plot(
                [fx(x + i * gap), fx(x + i * gap)], [fy(y0), fy(y0 + h)],
                color="#333333", lw=0.35, transform=ax.transAxes, zorder=4,
            )

    for px in (130.2, 133.0, 135.8):
        ax.add_patch(Rectangle(
            (fx(px - 0.7), fy(y0 + 6.4)), fx(1.4), fy(3.2),
            fc=bs.RED, ec="#333333", lw=0.3,
            transform=ax.transAxes, zorder=5,
        ))

    ax.plot(
        [fx(133.0), fx(133.0)], [fy(46.6), fy(42.8)],
        color="#333333", lw=0.7, transform=ax.transAxes, zorder=4,
    )
    ax.text(fx(133.0), fy(40.4), "active array", ha="center", va="center",
            fontsize=7.5, fontweight="bold", color=bs.BLUE,
            transform=ax.transAxes)
    ax.text(fx(133.0), fy(36.2), "CENP-A / hypomethylated core", ha="center",
            va="center", fontsize=7, transform=ax.transAxes)

    ax.plot(
        [fx(107.0), fx(107.0)], [fy(65.4), fy(69.2)],
        color="#333333", lw=0.7, transform=ax.transAxes, zorder=4,
    )
    ax.text(fx(107.0), fy(72.0), "older layers", ha="center", va="center",
            fontsize=7.5, fontweight="bold", transform=ax.transAxes)
    ax.plot(
        [fx(159.0), fx(159.0)], [fy(65.4), fy(69.2)],
        color="#333333", lw=0.7, transform=ax.transAxes, zorder=4,
    )
    ax.text(fx(159.0), fy(72.0), "older layers", ha="center", va="center",
            fontsize=7.5, fontweight="bold", transform=ax.transAxes)

    ax.text(
        fx(133.0), fy(24.6),
        "New satellite expands at the core;\nflanking layers are older copies",
        ha="center", va="center", fontsize=7, transform=ax.transAxes,
        linespacing=1.25,
    )
    ax.text(
        fx(133.0), fy(16.6),
        "Layered organisation records history;\nit does not measure egg bias",
        ha="center", va="center", fontsize=7, transform=ax.transAxes,
        linespacing=1.25,
    )

    print("Figure 25.4 schematic: satellite turnover routes")
    bs.save(fig, os.path.join(out, "fig25_4_satellite_turnover_routes"))


if __name__ == "__main__":
    main()
