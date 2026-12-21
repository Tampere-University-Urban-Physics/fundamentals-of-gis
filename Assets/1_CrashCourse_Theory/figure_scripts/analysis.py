import sys, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Patch, FancyArrowPatch
from matplotlib.lines import Line2D
from shapely.geometry import Point, LineString, Polygon, box, MultiPoint
from shapely.ops import unary_union
OUT = sys.argv[1]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
rng = np.random.default_rng(7)
SEL = "#e69138"; BASE = "#cccccc"; WATER = "#6fa8dc"; ROAD = "#666666"

def setup(n=2, w=10, h=4.4, ratios=None):
    fig, axs = plt.subplots(1, n, figsize=(w, h), dpi=150, gridspec_kw=dict(width_ratios=ratios) if ratios else None)
    for a in np.atleast_1d(axs):
        a.set_xticks([]); a.set_yticks([]); a.set_aspect("equal")
        for s in a.spines.values(): s.set_color("#999999")
    return fig, axs
def poly(ax, g, **kw):
    for p in getattr(g, "geoms", [g]):
        ax.add_patch(MPoly(np.array(p.exterior.coords), closed=True, **kw))
def save(fig, name, title):
    fig.suptitle(title, fontsize=12, x=0.01, ha="left")
    fig.tight_layout(); fig.savefig(f"{OUT}/1_CrashCourse_theory_{name}.png", facecolor="white"); plt.close(fig)
def lim(ax, a=0, b=100):
    ax.set_xlim(a, b); ax.set_ylim(a, b)
def buildings(n=40, seed=1):
    r = np.random.default_rng(seed); out = []
    while len(out) < n:
        x, y = r.uniform(4, 92, 2); w, h = r.uniform(3, 6, 2)
        b = box(x, y, x + w, y + h)
        if all(not b.buffer(1).intersects(o) for o in out): out.append(b)
    return out

# 1 spatial query / selection
def f1():
    fig, axs = setup(2)
    river = LineString([(0, 55), (30, 60), (55, 48), (100, 52)])
    zone = river.buffer(16)
    bs = [b for b in buildings(45, 3)]
    for ax, sel in zip(axs, [False, True]):
        poly(ax, zone, fc="#cfe2f3", ec="#3d85c6", lw=1, ls="--")
        ax.plot(*river.xy, color=WATER, lw=5)
        for b in bs:
            hit = sel and b.intersects(zone)
            poly(ax, b, fc=SEL if hit else BASE, ec="#555555", lw=0.6)
        lim(ax)
    axs[0].set_title("Input: buildings + flood risk zone", fontsize=10)
    axs[1].set_title("Result: buildings that intersect the zone", fontsize=10)
    axs[1].legend(handles=[Patch(fc=SEL, ec="#555555", label="Selected building"), Patch(fc="#cfe2f3", ec="#3d85c6", ls="--", label="Flood risk zone")],
                  loc="lower right", fontsize=8, framealpha=0.9)
    save(fig, "analysis_1_spatial_query", "1. Spatial query: which buildings lie inside the flood risk zone?")

# 2 overlay
def f2():
    fig, axs = setup(3, w=12, h=4.4)
    housing = unary_union([box(10, 10, 60, 70), box(45, 40, 90, 90)])
    nature = unary_union([Point(30, 60).buffer(22), Point(75, 30).buffer(18)])
    poly(axs[0], housing, fc="#f6b26b", ec="#b45f06", lw=1); axs[0].set_title("Layer A: zoned for housing", fontsize=10)
    poly(axs[1], nature, fc="#93c47d", ec="#38761d", lw=1); axs[1].set_title("Layer B: protected nature", fontsize=10)
    poly(axs[2], housing, fc="none", ec="#b45f06", lw=0.8, ls="--"); poly(axs[2], nature, fc="none", ec="#38761d", lw=0.8, ls="--")
    poly(axs[2], housing.difference(nature), fc=SEL, ec="#783f04", lw=1)
    axs[2].set_title("Result: A minus B (Difference)", fontsize=10)
    for a in axs: lim(a)
    save(fig, "analysis_2_overlay", "2. Overlay: where is land zoned for housing that is not protected nature?")

# 3 buffer
def f3():
    fig, axs = setup(2)
    tram = LineString([(0, 20), (40, 45), (70, 55), (100, 90)])
    stops = [Point(tram.interpolate(d, normalized=True)) for d in (0.15, 0.45, 0.75)]
    buf = unary_union([s.buffer(14) for s in stops])
    homes = [Point(p) for p in rng.uniform(3, 97, (70, 2))]
    for ax, show in zip(axs, [False, True]):
        if show: poly(ax, buf, fc="#d9d2e9", ec="#674ea7", lw=1, alpha=0.8)
        ax.plot(*tram.xy, color=ROAD, lw=2.5)
        for s in stops: ax.plot(s.x, s.y, "s", color="#674ea7", ms=8, mec="white")
        for h in homes:
            ax.plot(h.x, h.y, "o", ms=4.5, color=SEL if (show and buf.contains(h)) else "#999999")
        lim(ax)
    axs[0].set_title("Input: tram line, stops and homes", fontsize=10)
    axs[1].set_title("Result: 500 m buffer around each stop", fontsize=10)
    axs[1].legend(handles=[Line2D([], [], marker="s", ls="", color="#674ea7", label="Tram stop"),
                           Line2D([], [], marker="o", ls="", color=SEL, label="Home within 500 m"),
                           Patch(fc="#d9d2e9", ec="#674ea7", label="Buffer")], loc="lower right", fontsize=8, framealpha=0.9)
    save(fig, "analysis_3_buffer", "3. Buffer: which homes are within 500 m of a tram stop?")

# 4 network
def f4():
    import heapq
    fig, axs = setup(2)
    n = 6; xs = np.linspace(10, 90, n)
    nodes = {(i, j): (xs[i] + rng.uniform(-3, 3), xs[j] + rng.uniform(-3, 3)) for i in range(n) for j in range(n)}
    edges = {}; slow = set()
    for (i, j) in nodes:
        for di, dj in ((1, 0), (0, 1)):
            k = (i + di, j + dj)
            if k in nodes and rng.random() > 0.12:
                jam = rng.random() < 0.2
                d = np.hypot(*np.subtract(nodes[(i, j)], nodes[k])) * (3 if jam else 1)
                edges[((i, j), k)] = d; edges[(k, (i, j))] = d
                if jam: slow.update({((i, j), k), (k, (i, j))})
    src, dst = (0, 0), (5, 4)
    dist = {src: 0}; prev = {}; pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, 1e9): continue
        for (a, b), w in edges.items():
            if a == u and d + w < dist.get(b, 1e9):
                dist[b] = d + w; prev[b] = u; heapq.heappush(pq, (d + w, b))
    path = [dst]
    while path[-1] != src: path.append(prev[path[-1]])
    for ax, show in zip(axs, [False, True]):
        for (a, b) in edges:
            if a < b:
                ax.plot(*zip(nodes[a], nodes[b]), color="#e06666" if (a, b) in slow else "#888888", lw=2 if (a, b) in slow else 1.6, zorder=1)
        if show: ax.plot(*zip(*[nodes[p] for p in path]), color=SEL, lw=5, zorder=2, solid_capstyle="round")
        ax.plot(*nodes[src], "P", ms=13, color="#cc0000", mec="white", zorder=3)
        ax.plot(*nodes[dst], "*", ms=16, color="black", mec="white", zorder=3)
        lim(ax)
    axs[0].set_title("Input: street network (red = congested)", fontsize=10)
    axs[1].set_title("Result: fastest route", fontsize=10)
    axs[1].legend(handles=[Line2D([], [], marker="P", ls="", color="#cc0000", ms=9, label="Hospital"),
                           Line2D([], [], marker="*", ls="", color="black", ms=11, label="Accident"),
                           Line2D([], [], color=SEL, lw=4, label="Fastest route")], loc="lower right", fontsize=8, framealpha=0.9)
    save(fig, "analysis_4_network", "4. Network analysis: what is the fastest ambulance route?")

def idw_field(pts, vals, n=100, p=2):
    xs = np.linspace(0.5, 99.5, n); X, Y = np.meshgrid(xs, xs)
    d = np.sqrt((X[..., None] - pts[:, 0]) ** 2 + (Y[..., None] - pts[:, 1]) ** 2) + 1e-6
    w = 1 / d ** p; return (w * vals).sum(-1) / w.sum(-1)

# 5 interpolation
def f5():
    fig, axs = setup(2)
    pts = np.array([[15, 20], [30, 75], [50, 50], [80, 30], [70, 85], [90, 60], [20, 45]])
    vals = np.array([8, 12, 25, 18, 10, 14, 9])
    Z = idw_field(pts, vals)
    for ax in axs: lim(ax)
    im = axs[1].imshow(Z, origin="lower", extent=(0, 100, 0, 100), cmap="YlOrRd", vmin=5, vmax=26)
    for ax in axs:
        ax.scatter(pts[:, 0], pts[:, 1], c=vals, cmap="YlOrRd", vmin=5, vmax=26, s=90, edgecolors="black", zorder=3)
        for (x, y), v in zip(pts, vals): ax.text(x + 3, y + 3, str(v), fontsize=9, weight="bold")
    axs[0].set_title("Input: 7 measuring stations (NO\u2082, µg/m³)", fontsize=10)
    axs[1].set_title("Result: estimated surface (IDW)", fontsize=10)
    fig.colorbar(im, ax=axs[1], fraction=0.046, pad=0.03).set_label("NO\u2082 (µg/m³)")
    save(fig, "analysis_5_interpolation", "5. Spatial interpolation: what is the air quality between the stations?")

def clustered_points(centres, n_bg=60, n_cl=40, spread=6):
    pts = [rng.uniform(2, 98, (n_bg, 2))]
    for c in centres: pts.append(rng.normal(c, spread, (n_cl, 2)))
    p = np.vstack(pts); return p[(p > 0).all(1) & (p < 100).all(1)]

# 6 hotspot
def f6():
    fig, axs = setup(2)
    pts = clustered_points([(30, 65), (72, 30)], n_bg=80, n_cl=35)
    n = 10; H, _, _ = np.histogram2d(pts[:, 1], pts[:, 0], bins=n, range=[[0, 100], [0, 100]])
    # Getis-Ord Gi* with queen neighbours incl. self
    xbar = H.mean(); s = H.std(); N = n * n
    Z = np.zeros_like(H)
    for i in range(n):
        for j in range(n):
            nb = H[max(0, i - 1):i + 2, max(0, j - 1):j + 2]; w = nb.size
            Z[i, j] = (nb.sum() - xbar * w) / (s * np.sqrt((N * w - w ** 2) / (N - 1)))
    cls = np.digitize(Z, [-2.58, -1.96, 1.96, 2.58])  # 0 cold99,1 cold95,2 ns,3 hot95,4 hot99
    from matplotlib.colors import ListedColormap
    cmap = ListedColormap(["#2166ac", "#92c5de", "#f7f7f7", "#f4a582", "#b2182b"])
    axs[1].imshow(cls, origin="lower", extent=(0, 100, 0, 100), cmap=cmap, vmin=-0.5, vmax=4.5)
    for k in np.linspace(0, 100, n + 1):
        axs[1].axhline(k, color="#bbbbbb", lw=0.4); axs[1].axvline(k, color="#bbbbbb", lw=0.4)
    for ax in axs:
        ax.scatter(pts[:, 0], pts[:, 1], s=6, c="black"); lim(ax)
    axs[0].set_title("Input: bicycle accidents", fontsize=10)
    axs[1].set_title("Result: hot spots (Getis-Ord Gi*)", fontsize=10)
    axs[1].legend(handles=[Patch(fc="#b2182b", label="Hot spot, 99 % confidence"), Patch(fc="#f4a582", label="Hot spot, 95 % confidence"),
                           Patch(fc="#f7f7f7", ec="#999999", label="Not significant")], loc="upper left", bbox_to_anchor=(1.02, 1), fontsize=8, frameon=False)
    save(fig, "analysis_6_hotspot", "6. Hot spot analysis: where do bicycle accidents cluster more than expected by chance?")

# 7 density
def f7():
    fig, axs = setup(2)
    pts = clustered_points([(50, 55), (25, 25)], n_bg=30, n_cl=50, spread=8)
    xs = np.linspace(0.5, 99.5, 100); X, Y = np.meshgrid(xs, xs); r = 12
    D = np.zeros_like(X)
    for x, y in pts:
        d2 = ((X - x) ** 2 + (Y - y) ** 2) / r ** 2; D += np.where(d2 < 1, (1 - d2) ** 2, 0)  # quartic kernel
    im = axs[1].imshow(D, origin="lower", extent=(0, 100, 0, 100), cmap="magma_r")
    axs[0].scatter(pts[:, 0], pts[:, 1], s=8, c="#a61c00")
    for ax in axs: lim(ax)
    axs[0].set_title("Input: restaurants", fontsize=10)
    axs[1].set_title("Result: density surface (Kernel Density / heatmap)", fontsize=10)
    fig.colorbar(im, ax=axs[1], fraction=0.046, pad=0.03, ticks=[]).set_label("low \u2192 high density")
    save(fig, "analysis_7_density", "7. Density analysis: where are restaurants concentrated?")

# 8 geocoding
def f8():
    fig, axs = setup(2, ratios=[1, 1.1])
    axs[0].axis("off"); axs[0].set_xlim(0, 10); axs[0].set_ylim(0, 10)
    rows = [("Address", "Lat, Lon"), ("Kalevantie 4, Tampere", "61.49°N, 23.78°E"), ("Hämeenkatu 1, Tampere", "61.50°N, 23.77°E"), ("Keskustori, Tampere", "61.50°N, 23.76°E")]
    for k, (a, b) in enumerate(rows):
        y = 8.5 - k * 1.5
        axs[0].text(0.2, y, a, fontsize=9.5, weight="bold" if k == 0 else None)
        axs[0].text(7.0, y, b if k else b, fontsize=9.5, weight="bold" if k == 0 else None, color="black" if k == 0 else SEL)
    axs[0].text(0.2, 1.4, "Geocoding turns the address text into coordinates.\nReverse geocoding does the opposite.\n(Map is schematic.)", fontsize=9)
    ax = axs[1]
    for k in range(9):
        ax.axhline(10 + k * 10, color="#dddddd", lw=3, zorder=0); ax.axvline(10 + k * 10, color="#dddddd", lw=3, zorder=0)
    locs = [(75, 30), (55, 62), (30, 58)]
    for i, (x, y) in enumerate(locs, 1):
        ax.plot(x, y, "o", ms=14, color=SEL, mec="black"); ax.text(x, y, str(i), ha="center", va="center", fontsize=8, weight="bold")
    for i, (a, b) in enumerate(rows[1:], 1):
        axs[0].text(-0.3, 8.5 - i * 1.5 + 0.05, f"{i}", fontsize=9, color=SEL, weight="bold")
    lim(ax); ax.set_title("Result: points on the map", fontsize=10)
    save(fig, "analysis_8_geocoding", "8. Geocoding: from a list of addresses to points on a map")

# 9 spatial regression
def f9():
    fig, axs = setup(2)
    axs[1].set_aspect("auto")
    n = 10; xs = (np.arange(n) + 0.5) * 10; X, Y = np.meshgrid(xs, xs)
    dist = np.hypot(X - 50, Y - 50) / 10  # km from centre
    lake = (np.hypot(X - 80, Y - 80) < 25)
    price = 5200 - 550 * dist + 900 * lake + rng.normal(0, 250, X.shape)
    im = axs[0].imshow(price, origin="lower", extent=(0, 100, 0, 100), cmap="PuBu")
    axs[0].plot(50, 50, "*", ms=14, color="black", mec="white"); axs[0].text(56, 44, "City centre", fontsize=8, color="white", weight="bold")
    lim(axs[0]); axs[0].set_title("Map: price per m² by area", fontsize=10)
    fig.colorbar(im, ax=axs[0], fraction=0.046, pad=0.03).set_label("€/m²")
    axs[1].scatter(dist[~lake], price[~lake], s=14, c="#3d85c6", label="Area")
    axs[1].scatter(dist[lake], price[lake], s=14, c=SEL, label="Area near the lake")
    b = np.polyfit(dist.ravel(), price.ravel(), 1); xx = np.linspace(0, dist.max(), 10)
    axs[1].plot(xx, np.polyval(b, xx), color="black", lw=1.5, label="Regression line")
    axs[1].set_xlabel("Distance to city centre (km)"); axs[1].set_ylabel("€/m²"); axs[1].set_xticks([0, 2, 4, 6]); axs[1].set_yticks([2000, 3000, 4000, 5000, 6000])
    axs[1].legend(fontsize=8); axs[1].set_title("Model: price vs. distance (+ location effects)", fontsize=10)
    save(fig, "analysis_9_regression", "9. Spatial regression: how does distance to the centre relate to housing prices?")

# 10 thematic map
def f10():
    fig, ax = plt.subplots(figsize=(7, 4.6), dpi=150)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal")
    vor_pts = rng.uniform(5, 95, (14, 2))
    from shapely.ops import voronoi_diagram
    cells = voronoi_diagram(MultiPoint([tuple(p) for p in vor_pts]), envelope=box(0, 0, 100, 100))
    frame = box(0, 0, 100, 100)
    dens = []
    for c in cells.geoms:
        cc = c.intersection(frame).centroid; dens.append(max(200, 6000 - 95 * np.hypot(cc.x - 45, cc.y - 55) + rng.normal(0, 400)))
    bins = [0, 1000, 2000, 3000, 4000, 1e9]; cols = ["#fef0d9", "#fdcc8a", "#fc8d59", "#e34a33", "#b30000"]
    labs = ["< 1 000", "1 000 – 2 000", "2 000 – 3 000", "3 000 – 4 000", "> 4 000"]
    for c, d in zip(cells.geoms, dens):
        poly(ax, c.intersection(frame), fc=cols[np.digitize(d, bins) - 1], ec="white", lw=1)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100)
    ax.legend(handles=[Patch(fc=c, label=l) for c, l in zip(cols, labs)], title="Residents per km²", loc="upper left", bbox_to_anchor=(1.02, 1), fontsize=8, title_fontsize=9, frameon=False)
    ax.plot([5, 25], [5, 5], color="black", lw=3); ax.text(15, 7, "0     1 km", ha="center", fontsize=8)
    ax.annotate("N", xy=(92, 95), xytext=(92, 82), ha="center", fontsize=11, weight="bold", arrowprops=dict(arrowstyle="-|>", color="black", lw=1.5))
    fig.text(0.62, 0.08, "Data: fictional example", fontsize=8, color="#555555")
    fig.suptitle("10. Thematic mapping: population density by district (choropleth map)", fontsize=12, x=0.01, ha="left")
    fig.tight_layout(); fig.savefig(f"{OUT}/1_CrashCourse_theory_analysis_10_thematic_map.png", facecolor="white"); plt.close(fig)

for f in (f1, f2, f3, f4, f5, f6, f7, f8, f9, f10): f()
