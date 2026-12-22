import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Patch, Circle
from matplotlib.lines import Line2D
from shapely.geometry import LineString, Polygon, Point, box
from shapely.affinity import scale
import sys
OUT = sys.argv[1]

C = dict(water="#6fa8dc", road="#9e9e9e", roadline="#5f5f5f", building="#e06666", roof="#b04848",
         grass="#b6d7a8", forest="#6aa84f", tree="#38761d", trunk="#7f6000", sky="#dbeafe", field="#ffe599")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})

# ---- scene in metres (x east, y north) ----
river = LineString([(0, 150), (40, 145), (80, 155), (120, 140), (160, 128), (200, 125)])
river_poly = river.buffer(6, cap_style=2)
lake = scale(Point(165, 175).buffer(1), 28, 14)
roads = [LineString([(95, 0), (95, 200)]), LineString([(0, 75), (200, 75)])]
roads_poly = roads[0].buffer(4, cap_style=2).union(roads[1].buffer(4, cap_style=2))
buildings = [  # (polygon, height, residents, floors, name)
    (box(30, 30, 50, 45), 7, 4, 2, "House"),
    (box(125, 25, 160, 50), 16, 48, 5, "Apartment building"),
    (box(40, 95, 60, 112), 7, 3, 2, "House"),
    (box(130, 90, 150, 105), 10, 12, 3, "Terraced house"),
    (box(60, 30, 75, 45), 7, 5, 2, "House"),
]
trees = [(15, 60, "birch", 14), (20, 15, "spruce", 18), (80, 110, "birch", 12), (115, 100, "oak", 16),
         (175, 60, "pine", 20), (185, 95, "birch", 15), (70, 60, "maple", 11), (115, 15, "spruce", 17),
         (10, 120, "pine", 19), (180, 20, "birch", 13)]
field = box(0, 160, 120, 200).difference(river_poly.buffer(3))

# ---- simple perspective camera ----
cam = np.array([100.0, -45.0, 120.0]); tgt = np.array([100.0, 105.0, 0.0])
fwd = tgt - cam; fwd /= np.linalg.norm(fwd)
right = np.cross(fwd, [0, 0, 1]); right /= np.linalg.norm(right)
up = np.cross(right, fwd)
def proj(x, y, z=0.0):
    v = np.array([x, y, z]) - cam
    d = v @ fwd
    return np.array([v @ right / d, v @ up / d]), d
def P(coords, z=0.0):
    return np.array([proj(x, y, z)[0] for x, y in coords])
def depth(x, y, z=0): return proj(x, y, z)[1]

def draw_ground(ax, geom, **kw):
    geoms = getattr(geom, "geoms", [geom])
    for g in geoms:
        ax.add_patch(MPoly(P(np.array(g.exterior.coords)), closed=True, **kw))

def hill_view(ax):
    ax.set_facecolor(C["sky"])
    draw_ground(ax, box(-400, -10, 600, 900), fc="#93c47d", ec="none")
    draw_ground(ax, box(0, 0, 200, 200), fc=C["grass"], ec="none")
    draw_ground(ax, field, fc=C["field"], ec="none")
    draw_ground(ax, lake, fc=C["water"], ec="#3d85c6", lw=0.8)
    draw_ground(ax, river_poly, fc=C["water"], ec="none")
    draw_ground(ax, roads_poly, fc=C["road"], ec="none")
    objs = []
    for poly, h, *_ in buildings:
        x0, y0, x1, y1 = poly.bounds
        corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        faces = []
        for i in range(4):
            a, b = corners[i], corners[(i + 1) % 4]
            faces.append(([(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], h), (a[0], a[1], h)], "#cc4125" if i in (0, 2) else "#a61c00"))
        faces.append(([(x, y, h) for x, y in corners], C["roof"]))
        for f, col in faces:
            cx = np.mean([p[0] for p in f]); cy = np.mean([p[1] for p in f]); cz = np.mean([p[2] for p in f])
            objs.append((depth(cx, cy, cz), "face", f, col))
    for x, y, sp, h in trees:
        objs.append((depth(x, y, h / 2), "tree", (x, y, h), None))
    objs.sort(key=lambda o: -o[0])
    for d, kind, g, col in objs:
        if kind == "face":
            ax.add_patch(MPoly(np.array([proj(*p)[0] for p in g]), closed=True, fc=col, ec="#661100", lw=0.6))
        else:
            x, y, h = g
            b = proj(x, y, 0)[0]; sc = abs(proj(x + 1, y, 0)[0][0] - b[0])
            t = b + np.array([0, h * 0.45 * sc])
            ax.plot([b[0], t[0]], [b[1], t[1]], color=C["trunk"], lw=2.2, solid_capstyle="butt")
            ax.add_patch(Circle((t[0], t[1] + h * 0.2 * sc), h * 0.28 * sc, fc=C["tree"], ec="#274e13", lw=0.6))
    corners = P([(0, 0), (200, 0), (200, 200), (0, 200)])
    ax.set_xlim(corners[:, 0].min() - 0.02, corners[:, 0].max() + 0.02)
    ax.set_ylim(corners[:, 1].min() - 0.02, corners[:, 1].max() + 0.08)
    ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])

def map_view(ax, labels=True):
    ax.set_facecolor("white")
    ax.add_patch(MPoly(np.array(lake.exterior.coords), fc=C["water"], ec="#1c4587", lw=1))
    ax.plot(*river.xy, color="#1c4587", lw=3)
    for r in roads: ax.plot(*r.xy, color="#444444", lw=3)
    for poly, *_ in buildings:
        ax.add_patch(MPoly(np.array(poly.exterior.coords), fc=C["building"], ec="#661100", lw=1))
    tx = [t[0] for t in trees]; ty = [t[1] for t in trees]
    ax.scatter(tx, ty, s=45, c=C["tree"], edgecolors="white", linewidths=0.8, zorder=5)
    ax.set_xlim(0, 200); ax.set_ylim(0, 200); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color("#999999")

def callout(ax, xy, text, xytext):
    ax.annotate(text, xy=xy, xytext=xytext, textcoords="data", fontsize=8.5,
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#444444", lw=0.8),
                arrowprops=dict(arrowstyle="-", color="#222222", lw=1), ha="left", va="center", zorder=20)

def fig_vector():
    fig = plt.figure(figsize=(13, 5.4), dpi=150)
    ax1 = fig.add_axes([0.01, 0.02, 0.56, 0.88]); ax2 = fig.add_axes([0.63, 0.2, 0.33, 0.7])
    hill_view(ax1)
    ax1.set_title("1. What you see from the hill: features with attributes", fontsize=12, loc="left")
    # callouts
    xl0, xl1 = ax1.get_xlim(); yl0, yl1 = ax1.get_ylim(); W = xl1 - xl0; H = yl1 - yl0
    def frac(fx, fy): return (xl0 + fx * W, yl0 + fy * H)
    callout(ax1, proj(142, 25, 16)[0], "Apartment building\nresidents: 48, floors: 5", frac(0.68, 0.08))
    callout(ax1, proj(40, 30, 7)[0], "House\nresidents: 4, floors: 2", frac(0.02, 0.10))
    callout(ax1, proj(175, 60, 0)[0] + np.array([0, 0.03]), "Tree\nspecies: pine, height: 20 m", frac(0.74, 0.42))
    callout(ax1, proj(95, 40, 0)[0], "Road\nname: Mäkitie, speed limit: 40 km/h", frac(0.30, 0.02))
    callout(ax1, proj(40, 146, 0)[0], "River\nname: Kylmäoja, width: 12 m", frac(0.02, 0.62))
    callout(ax1, proj(165, 175, 0)[0], "Lake\nname: Pikkujärvi, area: 1.2 ha", frac(0.70, 0.80))
    map_view(ax2)
    ax2.set_title("2. The same features as vector data", fontsize=12, loc="left")
    handles = [Line2D([], [], marker="o", ls="", color=C["tree"], ms=7, label="Points: trees"),
               Line2D([], [], color="#444444", lw=3, label="Lines: roads"),
               Line2D([], [], color="#1c4587", lw=3, label="Lines: river"),
               Patch(fc=C["building"], ec="#661100", label="Polygons: buildings"),
               Patch(fc=C["water"], ec="#1c4587", label="Polygons: lake")]
    ax2.legend(handles=handles, loc="upper left", bbox_to_anchor=(1.0, 1.0), fontsize=8, frameon=False) if False else None
    leg = fig.add_axes([0.61, 0.0, 0.38, 0.18]); leg.axis("off")
    leg.legend(handles=handles, loc="upper left", ncol=2, fontsize=9, frameon=False)
    fig.savefig(f"{OUT}/1_CrashCourse_theory_vector_data.png", facecolor="white", bbox_inches="tight", pad_inches=0.15); plt.close(fig)

def landcover_grid(n=20):
    cell = 200 / n; g = np.zeros((n, n), int)  # 0 grass,1 field,2 water,3 road,4 building,5 forest(tree)
    for i in range(n):
        for j in range(n):
            c = box(j * cell, i * cell, (j + 1) * cell, (i + 1) * cell); a = c.area
            if c.intersection(lake).area > a * 0.4 or c.intersection(river_poly).area > a * 0.35: g[i, j] = 2
            elif any(c.intersection(p).area > a * 0.3 for p, *_ in buildings): g[i, j] = 4
            elif c.intersection(roads_poly).area > a * 0.3: g[i, j] = 3
            elif any(c.intersects(Point(x + 0.01, y + 0.01).buffer(4)) for x, y, *_ in trees): g[i, j] = 5
            elif c.intersection(field).area > a * 0.5: g[i, j] = 1
    return g
LC = ["Grass", "Field", "Water", "Road", "Built-up", "Tree cover"]
LCC = [C["grass"], C["field"], C["water"], C["road"], C["building"], C["tree"]]

def elevation(n=20):
    xs = (np.arange(n) + 0.5) * 200 / n; X, Y = np.meshgrid(xs, xs)
    d = np.array([[river.distance(Point(x, y)) for x in xs] for y in xs])
    z = 92 + 0.11 * d + 0.04 * np.maximum(0, 120 - Y) + 3 * np.exp(-((X - 40) ** 2 + (Y - 40) ** 2) / 1500)
    return np.round(z).astype(int)

def fig_raster():
    from matplotlib.colors import ListedColormap
    n = 20; g = landcover_grid(n); z = elevation(n)
    ZMIN, ZMAX = z.min(), z.max()
    fig, axs = plt.subplots(1, 3, figsize=(14, 5.4), dpi=150, gridspec_kw=dict(width_ratios=[1, 1, 0.8]))
    ax = axs[0]
    ax.imshow(g, origin="lower", extent=(0, 200, 0, 200), cmap=ListedColormap(LCC), vmin=-0.5, vmax=5.5)
    for k in np.linspace(0, 200, n + 1):
        ax.axhline(k, color="white", lw=0.4); ax.axvline(k, color="white", lw=0.4)
    ax.set_title("Land cover raster:\neach cell holds one class", loc="left", fontsize=11)
    ax.legend(handles=[Patch(fc=c, label=f"{i} = {l}") for i, (c, l) in enumerate(zip(LCC, LC))], loc="upper center",
              bbox_to_anchor=(0.5, -0.02), ncol=3, fontsize=8, frameon=False)
    ax2 = axs[1]
    im = ax2.imshow(z, origin="lower", extent=(0, 200, 0, 200), cmap="viridis", vmin=ZMIN, vmax=ZMAX)
    for k in np.linspace(0, 200, n + 1):
        ax2.axhline(k, color="white", lw=0.3); ax2.axvline(k, color="white", lw=0.3)
    ax2.set_title("Elevation raster:\neach cell holds a height value", loc="left", fontsize=11)
    cb = fig.colorbar(im, ax=ax2, orientation="horizontal", fraction=0.05, pad=0.04); cb.set_label("Elevation (m above sea level)")
    # zoom window
    i0, j0, k = 13, 2, 5
    for a in (ax, ax2):
        a.add_patch(MPoly(np.array([(j0 * 10, i0 * 10), ((j0 + k) * 10, i0 * 10), ((j0 + k) * 10, (i0 + k) * 10), (j0 * 10, (i0 + k) * 10)]), fill=False, ec="black", lw=2))
        a.set_xticks([]); a.set_yticks([]); a.set_aspect("equal")
    ax3 = axs[2]; ax3.axis("off"); ax3.set_xlim(0, 10); ax3.set_ylim(-1, 11.5)
    ax3.set_title("Zoom (black square):\nthe values stored in the cells", loc="left", fontsize=11)
    for r in range(k):
        for c in range(k):
            gi, gj = i0 + r, j0 + c
            ax3.add_patch(MPoly([(c, r + 6), (c + 1, r + 6), (c + 1, r + 7), (c, r + 7)], fc=LCC[g[gi, gj]], ec="white"))
            ax3.text(c + 0.5, r + 6.5, str(g[gi, gj]), ha="center", va="center", fontsize=9)
            ax3.add_patch(MPoly([(c, r), (c + 1, r), (c + 1, r + 1), (c, r + 1)], fc=plt.cm.viridis((z[gi, gj] - ZMIN) / (ZMAX - ZMIN)), ec="white"))
            ax3.text(c + 0.5, r + 0.5, str(z[gi, gj]), ha="center", va="center", fontsize=8.5,
                     color="white" if (z[gi, gj] - ZMIN) / (ZMAX - ZMIN) < 0.6 else "black")
    ax3.text(5.4, 8.5, "Land cover class\n(see legend)", va="center", fontsize=9)
    ax3.text(5.4, 2.5, "Elevation (m)", va="center", fontsize=9)
    ax3.text(0, -0.8, "Cell size (resolution): 10 m × 10 m", fontsize=9)
    fig.tight_layout(); fig.savefig(f"{OUT}/1_CrashCourse_theory_raster_data.png", facecolor="white"); plt.close(fig)

def fig_compare():
    from matplotlib.colors import ListedColormap
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.8), dpi=150)
    hill_view(axs[0]); axs[0].set_title("Real world", fontsize=12)
    map_view(axs[1]); axs[1].set_title("Vector: points, lines and polygons", fontsize=12)
    g = landcover_grid(20)
    axs[2].imshow(g, origin="lower", extent=(0, 200, 0, 200), cmap=ListedColormap(LCC), vmin=-0.5, vmax=5.5)
    for k in np.linspace(0, 200, 21):
        axs[2].axhline(k, color="white", lw=0.3); axs[2].axvline(k, color="white", lw=0.3)
    axs[2].set_xticks([]); axs[2].set_yticks([]); axs[2].set_title("Raster: a grid of cells", fontsize=12)
    fig.tight_layout(); fig.savefig(f"{OUT}/1_CrashCourse_theory_vector_vs_raster.png", facecolor="white"); plt.close(fig)

fig_vector(); fig_raster(); fig_compare()
