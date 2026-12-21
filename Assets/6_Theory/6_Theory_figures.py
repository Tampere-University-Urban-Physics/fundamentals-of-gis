# Generates the figures of Theory 6 from synthetic data.
# Usage: python 6_Theory_figures.py <output folder>   (needs numpy, scipy, matplotlib)
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from scipy.spatial import Voronoi, Delaunay, voronoi_plot_2d
import sys
OUT = sys.argv[1]
rng = np.random.default_rng(6)
plt.rcParams.update({"font.size": 11, "axes.titlesize": 12, "figure.dpi": 100})
PT = dict(s=14, c="black", edgecolor="white", linewidth=0.5, zorder=5)

def quartic(d, r):
    u = np.clip(d / r, 0, 1); return np.where(d < r, (1 - u**2)**2, 0.0)
def kernels(d, r):
    u = d / r; inside = (u < 1).astype(float)
    return {"Quartic (QGIS default)": (1-u**2)**2*inside,
            "Triangular": (1-u)*inside,
            "Epanechnikov": (1-u**2)*inside,
            "Triweight": (1-u**2)**3*inside,
            "Uniform": inside}

def kde(pts, r, w=None, n=300, ext=(0, 1000, 0, 1000)):
    xs = np.linspace(ext[0], ext[1], n); ys = np.linspace(ext[2], ext[3], n)
    X, Y = np.meshgrid(xs, ys); Z = np.zeros_like(X)
    w = np.ones(len(pts)) if w is None else w
    for (px, py), wi in zip(pts, w):
        Z += wi * quartic(np.hypot(X - px, Y - py), r)
    return Z

def style(ax, title=None):
    ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal")
    ax.set_xlim(0, 1000); ax.set_ylim(0, 1000)
    if title: ax.set_title(title)

def save(fig, name):
    fig.savefig(f"{OUT}/{name}", dpi=150, bbox_inches="tight", facecolor="white"); plt.close(fig)

# synthetic point pattern: two clusters + background
pts = np.vstack([rng.normal([300, 650], 60, (60, 2)), rng.normal([700, 300], 90, (40, 2)),
                 rng.uniform(50, 950, (35, 2))])
pts = pts[(pts > 20).all(1) & (pts < 980).all(1)]

# 1 points vs heatmap
fig, axs = plt.subplots(1, 2, figsize=(9, 4.6))
axs[0].scatter(*pts.T, **PT); style(axs[0], "a) Point features")
Z = kde(pts, 150)
im = axs[1].imshow(Z, origin="lower", extent=(0, 1000, 0, 1000), cmap="magma")
axs[1].scatter(*pts.T, s=5, c="white", alpha=.6, zorder=5); style(axs[1], "b) Heatmap (kernel density)")
cb = fig.colorbar(im, ax=axs[1], fraction=.046, pad=.03); cb.set_label("Density (low → high)"); cb.set_ticks([])
axs[1].annotate("hotspot", (300, 650), (480, 880), color="white", fontsize=11,
    arrowprops=dict(arrowstyle="->", color="white"))
save(fig, "6_Theory_points_vs_heatmap.png")

# 2 radius effect
fig, axs = plt.subplots(1, 3, figsize=(12, 4.3))
for ax, r in zip(axs, [50, 150, 400]):
    ax.imshow(kde(pts, r), origin="lower", extent=(0, 1000, 0, 1000), cmap="magma")
    ax.scatter(*pts.T, s=4, c="white", alpha=.6, zorder=5)
    ax.add_patch(Circle((880, 120), r, fill=False, ec="cyan", lw=1.5, zorder=6))
    ax.plot(880, 120, "c+", zorder=6)
    style(ax, f"Radius {r} m")
save(fig, "6_Theory_radius_effect.png")

# 3 unweighted vs weighted (bus stops with passengers)
stops = np.vstack([rng.uniform(100, 900, (30, 2))])
pax = rng.integers(50, 400, len(stops)).astype(float)
pax[[3, 11]] = [5000, 3500]   # two busy hub stops
fig, axs = plt.subplots(1, 2, figsize=(9, 4.6))
for ax, w, t in [(axs[0], None, "a) No weight: every stop counts as 1"),
                 (axs[1], pax, "b) Weighted by daily passengers")]:
    ax.imshow(kde(stops, 200, w), origin="lower", extent=(0, 1000, 0, 1000), cmap="magma")
    ax.scatter(*stops.T, s=10 + pax / 25, facecolor="none", edgecolor="white", lw=1, zorder=5)
    style(ax, t)
fig.text(.5, .08, "Circle size = daily passengers at the bus stop", ha="center")
save(fig, "6_Theory_weighted_vs_unweighted.png")

# 4 one kernel: top view + profile + shapes
fig, axs = plt.subplots(1, 2, figsize=(10, 4.2), gridspec_kw=dict(width_ratios=[1, 1.4]))
X, Y = np.meshgrid(np.linspace(-1.3, 1.3, 300), np.linspace(-1.3, 1.3, 300))
axs[0].imshow(quartic(np.hypot(X, Y), 1), extent=(-1.3, 1.3, -1.3, 1.3), origin="lower", cmap="magma")
axs[0].add_patch(Circle((0, 0), 1, fill=False, ec="cyan", lw=1.5, ls="--"))
axs[0].plot(0, 0, "o", c="white", mec="black"); axs[0].annotate("", (1, 0), (0, 0),
    arrowprops=dict(arrowstyle="->", color="cyan")); axs[0].text(.5, .07, "radius", color="cyan", ha="center")
axs[0].set_xticks([]); axs[0].set_yticks([]); axs[0].set_title("a) Kernel around one point (top view)")
d = np.linspace(-1.3, 1.3, 600)
for k, v in kernels(np.abs(d), 1).items():
    axs[1].plot(d, v, lw=2.4 if "default" in k else 1.4, label=k)
axs[1].axvline(-1, c="grey", ls=":"); axs[1].axvline(1, c="grey", ls=":")
axs[1].set_xticks([-1, 0, 1]); axs[1].set_xticklabels(["−radius", "point", "+radius"])
axs[1].set_ylabel("Kernel value"); axs[1].set_ylim(0, 1.1); axs[1].legend(fontsize=9, loc="upper left", bbox_to_anchor=(1.01, 1), frameon=False)
axs[1].set_title("b) Cross-section: kernel shapes in QGIS")
save(fig, "6_Theory_kernel_shapes.png")

# 5 summing kernels in 1D
fig, ax = plt.subplots(figsize=(9, 3.8))
x = np.linspace(0, 10, 800); p1 = [2.0, 3.2, 3.8, 7.5]; r = 1.6
tot = np.zeros_like(x)
for p in p1:
    k = quartic(np.abs(x - p), r); tot += k; ax.plot(x, k, "--", c="tab:orange", lw=1)
ax.plot(x, tot, c="tab:red", lw=2.5, label="Density surface = sum of the kernels")
ax.plot([], [], "--", c="tab:orange", label="Kernel of one point")
ax.scatter(p1, np.zeros(4), c="black", zorder=5, s=40, label="Point features", clip_on=False)
cells = np.arange(.5, 10, 1)
for c in cells: ax.axvline(c - .5, c="lightgrey", lw=.8, zorder=0)
ax.scatter(cells, np.interp(cells, x, tot), marker="s", c="tab:blue", zorder=6, label="Value stored in each cell centre")
ax.set_xlim(0, 10); ax.set_ylim(0, 2.3); ax.set_xticks([]); ax.set_ylabel("Density")
ax.set_xlabel("Distance along a row of raster cells"); ax.legend(fontsize=9, loc="upper right")
save(fig, "6_Theory_kernel_sum.png")

# 6 voronoi construction
vp = rng.uniform(150, 850, (12, 2))
far = np.array([[-3000, -3000], [-3000, 4000], [4000, -3000], [4000, 4000]])
vor = Voronoi(np.vstack([vp, far])); tri = Delaunay(vp)
fig, axs = plt.subplots(1, 3, figsize=(12, 4.3))
axs[0].scatter(*vp.T, **{**PT, "s": 30}); style(axs[0], "1) Input points")
axs[1].triplot(vp[:, 0], vp[:, 1], tri.simplices, c="lightgrey", lw=1)
voronoi_plot_2d(vor, ax=axs[1], show_points=False, show_vertices=False, line_colors="tab:blue", line_width=1.2)
axs[1].scatter(*vp.T, **{**PT, "s": 30}); style(axs[1], "2) Lines to neighbours (grey)\nand their perpendicular bisectors (blue)")
cols = plt.cm.Set3(np.arange(len(vp)) % 12)
for i in range(len(vp)):
    reg = vor.regions[vor.point_region[i]]
    axs[2].fill(*vor.vertices[reg].T, color=cols[i], ec="black", lw=1)
axs[2].scatter(*vp.T, **{**PT, "s": 30}); style(axs[2], "3) Thiessen (Voronoi) polygons")
save(fig, "6_Theory_voronoi_steps.png")

# 7 nearest-neighbour use: stations with rainfall
rain = rng.integers(20, 80, len(vp))
fig, ax = plt.subplots(figsize=(5.2, 4.8))
cm = plt.cm.Blues; nrm = plt.Normalize(10, 90)
for i in range(len(vp)):
    reg = vor.regions[vor.point_region[i]]
    ax.fill(*vor.vertices[reg].T, color=cm(nrm(rain[i])), ec="black", lw=1)
    ax.text(vp[i, 0], vp[i, 1] + 25, f"{rain[i]} mm", ha="center", fontsize=9,
            bbox=dict(boxstyle="round,pad=.15", fc="white", ec="none", alpha=.8))
ax.scatter(*vp.T, marker="^", s=45, c="black", zorder=5); style(ax, "Rainfall measured at weather stations,\nassigned to each station's polygon")
save(fig, "6_Theory_voronoi_stations.png")
