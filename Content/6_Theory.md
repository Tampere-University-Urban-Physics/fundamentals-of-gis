### Fundamentals of Geographic Information Systems (GIS)

# Theory 6: Thiessen polygons and heatmapping (kernel density estimation)

*By Rowan van der Kaaden*

> [!NOTE]
> **Use of AI:** This material was revised in 2026 with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, and add images. The course teacher reviewed and edited all changes and is responsible for the content.

## Heatmap analysis

![A point layer (left) and the heatmap created from it (right). The dense cluster of points shows up as a bright hotspot.](../Assets/6_Theory/6_Theory_points_vs_heatmap.png)

*Figure 1. The same point features shown as points (a) and as a heatmap (b). Where many points lie close together, the heatmap shows a hotspot.*

Spatial phenomena tend to vary in intensity across a geographical area. When the occurrence of a certain phenomenon is significantly higher in one area than in the surrounding area, you could describe it as a "hotspot" for that phenomenon. For instance, cities are hotspots of buildings and human activity, forests are hotspots of trees etc. If you work for the police, you may use GIS to locate crime hotspots. There are many ways to locate these hotspots: interpolation, cluster analysis, and heatmap analysis, to name a few. Today we're taking a look at heatmaps and heatmap analysis.

As the name would suggest, heatmaps describe the "heat", or intensity, of the phenomenon in question. Heatmaps are generated from point feature data and form a raster layer. In its most basic form, the value of each pixel tells how many point features there are near that pixel, within a certain, user-specified **radius**, and how close they are. Points close to the pixel count more than points near the edge of the radius, and points outside the radius do not count at all. The radius has a big effect on the result: a small radius shows many small, local hotspots, while a large radius smooths them into a few broad ones (Figure 2).

![The same points turned into heatmaps with a radius of 50 m, 150 m and 400 m. The larger the radius, the smoother the heatmap.](../Assets/6_Theory/6_Theory_radius_effect.png)

*Figure 2. Heatmaps of the same points with three different radii (the cyan circle shows the radius). Colours are scaled separately for each map.*

A slightly more advanced form of heatmap can be given a **weight** (a numeric field from the point features' attribute table) that influences the pixel values. A point with weight 10 then counts as much as 10 points without a weight.

For instance, two heatmaps are created from the same point feature layer of bus stops (Figure 3). One heatmap wasn't given a weight, so every bus stop counts equally and the heatmap only shows where there are many bus stops close together, within e.g. 500 metres. The other was given a weight, e.g. the daily number of passengers, from the attribute table of the bus stops layer. Now the bus stops with many daily passengers count more than quiet bus stops, so the hotspots show where many people use public transport, not just where there are many stops.

![Two heatmaps of the same bus stops. Without a weight, the hotspots are where stops are dense. With passenger numbers as weight, the hotspot is around the two busiest stops.](../Assets/6_Theory/6_Theory_weighted_vs_unweighted.png)

*Figure 3. Heatmaps of the same bus stops without a weight (a) and weighted by the daily number of passengers (b). The circle size shows the number of passengers.*

A more advanced form of heatmap also lets you change the **kernel shape**. The kernel is the mathematical function that decides how much a point contributes to the pixels around it, depending on their distance (and the point's weight). Because of this, the method behind heatmaps is called **kernel density estimation (KDE)**, and in QGIS the tool is called *Heatmap (Kernel Density Estimation)*.

> [!TIP]
> In QGIS you can make a heatmap in two ways. The **Heatmap** renderer in a point layer's *Symbology* only *shows* the points as a heatmap on screen. The *Heatmap (Kernel Density Estimation)* tool in the **Processing Toolbox** creates a new raster layer with density values that you can analyse further.

### What happens in kernel density estimation?

When applying the kernel method, QGIS draws a circular neighbourhood with the chosen radius around each point (not around each cell) and then applies a kernel function. For most kernel shapes, its value is highest at the location of the point and drops to 0 at the edge of the neighbourhood (Figure 4). Think of a kernel as a smoothly curved surface, like a small hill, that is fitted over each point.

![Left: one point with a circular kernel around it, brightest at the point and fading to the radius. Right: cross-sections of the kernel shapes available in QGIS.](../Assets/6_Theory/6_Theory_kernel_shapes.png)

*Figure 4. The kernel around a single point seen from above (a) and as a cross-section through the point (b). QGIS offers the kernel shapes in (b); quartic is the default. The uniform kernel gives every point within the radius the same value.*

When a kernel is applied to each point, the effect is like that of an elevation surface: the density value of each cell is calculated by adding up the values of all the kernels that overlap the cell centre (Figure 5). Where many kernels overlap, the "hills" pile up into a hotspot. The kernel method generally creates a smoother-looking surface than simply counting the points in each cell[^1].

![A row of raster cells with four points. Each point has its own kernel curve, and the density curve is the sum of these kernels. Three points close together create a high peak.](../Assets/6_Theory/6_Theory_kernel_sum.png)

*Figure 5. A cross-section through a heatmap. The density in each cell is the sum of the kernels of all points within the radius of that cell.*

> [!TIP]
> To understand the basic idea of kernel density estimation, you can watch this 9-minute video (Point Pattern Analysis Part 5: Kernel Density Estimation): https://www.youtube.com/watch?v=PBZVTjmhl74
>
> If you still have difficulty understanding this concept, try out this video: https://www.youtube.com/watch?v=x5zLaWT5KPs
>
> Otherwise, don't worry about it for now and move on!

## Thiessen polygons/Voronoi diagram

Thiessen polygons, also known as Voronoi polygons or Voronoi diagrams, are a method used to divide a space into regions based on proximity to a set of input points. Each polygon contains exactly one input point and covers the area that is closer to that point than to any other input point.

Here's how Thiessen polygons work (Figure 6):

1. **Input points**: The first step is to have a set of input points. These points can represent any geographic feature, such as cities, weather stations, or sampling locations.

2. **Neighbouring points**: For each input point, the neighbouring points around it are identified. Imagine drawing lines between each point and its neighbours (in GIS this network of triangles is called a Delaunay triangulation). Distance is measured as the straight-line (Euclidean) distance.

3. **Construction of polygons**: Halfway along each line between two neighbouring points, a perpendicular line (a *perpendicular bisector*) is drawn. Every location on this line is equally far from both points. These bisectors form the boundaries of the polygons, so each polygon encloses the area closest to its own input point.

4. **Polygon attributes**: Each Thiessen polygon is linked to the input point it was created from, so the attributes of the input points can be transferred to their polygons. For example, if the input points represent weather stations, the Thiessen polygons show which area each station represents (Figure 7).

![Three panels: input points; lines between neighbouring points with their perpendicular bisectors; the resulting coloured Thiessen polygons.](../Assets/6_Theory/6_Theory_voronoi_steps.png)

*Figure 6. Constructing Thiessen polygons: the input points (1), the lines between neighbouring points and their perpendicular bisectors (2), and the resulting polygons (3).*

Thiessen polygons have various applications in GIS analysis and spatial modelling. They can be used for proximity analysis, such as determining service areas or catchment areas around facilities, assuming people use the nearest facility. They are also a simple interpolation method (*nearest neighbour* interpolation): every unsampled location inside a polygon gets the value measured at that polygon's input point (Figure 7). This is quick and easy, but the values change abruptly at the polygon borders instead of gradually.

![Thiessen polygons around weather stations, coloured by the rainfall measured at each station.](../Assets/6_Theory/6_Theory_voronoi_stations.png)

*Figure 7. Thiessen polygons used for nearest neighbour interpolation: each polygon gets the rainfall measured at its weather station.*

> [!TIP]
> In QGIS you can create Thiessen polygons with the *Voronoi polygons* tool in the **Processing Toolbox** (*Vector geometry*)[^2].

# Time to get your hands dirty! Move on to the [6th exercise](6_Exercise.md) to apply this new knowledge

*Figures 1–7 were made for this course with synthetic (made-up) data.*

[^1]: Text based on: Albrecht, J. *Kernel density calculations*. GTECH 361 lecture notes, Hunter College, CUNY. http://www.geography.hunter.cuny.edu/~jochen/gtech361/lectures/lecture11/concepts/Kernel%20density%20calculations.htm
[^2]: QGIS Project. *QGIS User Guide: Vector geometry, Voronoi polygons*. https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorgeometry.html#voronoi-polygons
