"""Fixed-area trust regions for the positive definite quadratic in Figure 2."""

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np


RADIUS = 1.2
LEVEL_RADIUS = 2.0
CURVATURE = np.array([0.2, 5.0])
angle = np.deg2rad(18.0)
ROTATION = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
HESSIAN = (ROTATION * CURVATURE) @ ROTATION.T


def level_curve(radius, angles):
    """Points with x.T H x = radius**2 in the original coordinates."""
    unit = np.array([np.cos(angles), np.sin(angles)])
    return ROTATION @ (radius * unit.T / np.sqrt(CURVATURE)).T


def disk_step(center):
    """Solve the Euclidean trust-region subproblem by multiplier bisection."""
    if np.linalg.norm(center) <= RADIUS:
        return -center
    gradient = HESSIAN @ center
    lo, hi = 0.0, np.linalg.norm(gradient) / RADIUS
    identity = np.eye(2)
    for _ in range(80):
        mid = (lo + hi) / 2
        step = -np.linalg.solve(HESSIAN + mid * identity, gradient)
        if np.linalg.norm(step) > RADIUS:
            lo = mid
        else:
            hi = mid
    return -np.linalg.solve(HESSIAN + hi * identity, gradient)


def draw_geometry(width, disk_color, ellipse_color):
    """Build both panels with the palette and publication style of the manuscript."""
    fig, axes = plt.subplots(1, 2, figsize=(width, 1.92))
    fig.subplots_adjust(left=.012, right=.986, bottom=.20, top=.81, wspace=.09)
    phi = np.linspace(0, 2 * np.pi, 401)
    centers = level_curve(LEVEL_RADIUS, np.deg2rad([90, 0, 225])).T
    h = np.sqrt(np.prod(CURVATURE))
    distance_fraction = min(1.0, np.sqrt(h) * RADIUS / LEVEL_RADIUS)
    gap_fraction = 1 - (1 - distance_fraction)**2
    level_color = "#49515B"
    align = ["right", "center", "left"]
    for panel, ax in enumerate(axes):
        ellipsoid = panel == 1
        color = ellipse_color if ellipsoid else disk_color
        for level in [1.34, 2.8]:
            ax.plot(*level_curve(level, phi), color="#CFD3D6", lw=.55, zorder=1)
        ax.plot(*level_curve(LEVEL_RADIUS, phi), color=level_color, lw=1.05, zorder=2)
        if ellipsoid:
            end_level = (1 - distance_fraction) * LEVEL_RADIUS
            ax.plot(*level_curve(end_level, phi), color=color, ls=(0, (1, 1.5)), lw=1.15, zorder=4)
            boundary = level_curve(np.sqrt(h) * RADIUS, phi)
            offsets = [(-3, 12), (5, 13), (10, -12)]
        else:
            boundary = RADIUS * np.array([np.cos(phi), np.sin(phi)])
            offsets = [(-3, 17), (5, 17), (9, -15)]
        for i, center in enumerate(centers):
            step = -distance_fraction * center if ellipsoid else disk_step(center)
            endpoint = center + step
            region = boundary + center[:, None]
            ax.fill(*region, color=color, alpha=.055, linewidth=0)
            ax.plot(*region, color=color, lw=.95, ls="-" if ellipsoid else (0, (4, 2)), zorder=3)
            ax.annotate("", endpoint, center, zorder=5,
                        arrowprops=dict(arrowstyle="-|>", color=color, lw=1.05,
                                        mutation_scale=7.8, shrinkA=0, shrinkB=0))
            ax.plot(*center, "o", color=color, ms=3.4, mec="white", mew=.45, zorder=6)
            label = rf"$x_c^{{({i+1})}}$"
            if not ellipsoid:
                fraction = 1 - (endpoint @ HESSIAN @ endpoint) / LEVEL_RADIUS**2
                label += "  " + (f"{100*fraction:.0f}%" if i == 0 else f"{100*fraction:.1f}%")
            ax.annotate(label, center, xytext=offsets[i], textcoords="offset points",
                        ha=align[i], va="bottom" if i < 2 else "top", fontsize=8, zorder=8)
        if ellipsoid:
            anchor = level_curve(end_level, np.deg2rad(289))
            ax.annotate(f"{100*gap_fraction:.0f}%", anchor, xytext=(1.9, -1.48),
                        ha="left", va="center", fontsize=8.5, color=color, zorder=7,
                        arrowprops=dict(arrowstyle="-", lw=.55, color=color, shrinkB=1))
        ax.plot(0, 0, marker="*", ms=5.7, color="#89723F", mec="white", mew=.35, zorder=7)
        ax.set(xlim=(-6.0, 7.05), ylim=(-3.0, 3.02), aspect="equal")
        ax.set_axis_off()
        title = r"(b)  Hessian metric, $M=H/h$" if ellipsoid else r"(a)  Euclidean ball, $M=I$"
        ax.set_title(title, loc="left", fontsize=9.5, pad=5)
    handles = [
        Line2D([], [], lw=1.05, color=level_color, label="Starting level set"),
        Line2D([], [], lw=1.15, ls=(0, (1, 1.5)), color=ellipse_color,
               label="Level set after the step in (b)"),
        Line2D([], [], marker="*", ls="", ms=6.6, color="#89723F", label=r"Minimizer $x^*$"),
    ]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, .005),
               ncol=3, fontsize=8, columnspacing=1.65, handlelength=1.8, handletextpad=.55)
    return fig
