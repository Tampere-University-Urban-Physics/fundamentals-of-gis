### Fundamentals of Geographic Information Systems (GIS)

# Theory 4: Spatial Operations

*By Rowan van der Kaaden*

> [!NOTE]
> **Use of AI:** This material was revised with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, add images, and create diagrams. The course teacher reviewed and edited all changes and is responsible for the content.

## This theory section in a nutshell

Spatial operations take spatial data, use a geometry function to analyse the data, and produce new outputs derived from this analysis. This section covers the two analyses you will use in Exercise 4:

1. **Buffer analysis:** finding out what lies within a certain distance of something, for example how many people live within 1 km of a train station.
2. **Overlay analysis:** combining two or more layers to find out where they overlap, and to create new information from that combination, for example which areas meet several conditions at once.

The two are often used together: a buffer creates the zone, and an overlay tells you what falls inside it. The section ends with the **geometric predicates**, the rules that decide whether two features "overlap", "touch" or "lie within" each other.

## 1 Buffer analysis

**Buffer analysis** is a spatial analysis that answers questions about **proximity**: what, or who, is within a certain distance of a feature? How many schools are within 200 m of a busy road? How many shops are within 100 m of a train station? How many residents live within walking distance of a planned station?

To answer such a question, you first create a **buffer**: a new polygon that covers all the area within a set distance of a feature. Creating the buffer is only one step of the analysis. The buffer itself tells you little until you compare it with other data, for example by counting the features or residents that fall inside it.

A buffer can be drawn around any type of feature: a point, a line or a polygon (Figure 1). The distance can be:

- **Fixed:** the same distance for every feature, for example 500 m around every station.
- **Variable:** a different distance for each feature, taken from a field in the attribute table, for example a wider zone around roads with more traffic.

When buffers of different features overlap, you can **dissolve** them into one area, so that the overlapping parts are not counted twice.

![Buffers around points, a line and a polygon, and dissolved buffers](../Assets/4_Theory/4_Theory_buffer_types.png)
*Figure 1. Buffers around points, a line and a polygon. Without dissolving, each feature gets its own buffer; with dissolve, overlapping buffers are merged into one area.*

> [!IMPORTANT]
> The **Buffer** tool uses the units of the layer's coordinate reference system (CRS) and calculates on a flat plane. In a projected CRS such as ETRS-TM35FIN (EPSG:3067) the distance is in metres. In a geographic CRS such as WGS84 (EPSG:4326) it is in degrees, so a distance of `1000` would mean 1000 degrees. Even a small value in degrees does not give the same distance in every direction, because in Finland a degree of longitude is only about half as long as a degree of latitude. Reproject your data first if needed (see [Theory 2](2_Theory.md)).
>
> Measuring is different: the QGIS **Measure** tool and the `$length` and `$area` expressions calculate distances and areas on the ellipsoid when one is set in the project (*Project* > *Properties* > *General*, which is the default), so they also give results in metres for data in WGS84.

> [!NOTE]
> A buffer measures distance "as the crow flies", in a straight line in every direction. The area you can actually reach in, for example, 10 minutes of walking along streets is smaller and has an irregular shape. Such zones are called **service areas** or **isochrones**, and they are made with network analysis, not with a buffer.

The **process of buffer analysis** involves the following steps:

![The five steps of buffer analysis](../Assets/4_Theory/4_Theory_buffer_diagram.drawio_blue.png)
*Figure 2. The process of buffer analysis.*

### 1.1 Buffer analysis needs overlay analysis

Look again at the question "How many schools are within 200 m of a busy road?". Answering it takes two steps (Figure 3):

1. **Buffer:** create a 200 m buffer around the busy roads.
2. **Overlay:** compare the buffer with the schools layer, and select the schools that fall inside the buffer. In QGIS you can do this with **Select by Location**, using the geometric predicate *intersect* (see [section 2.2](#22-geometric-predicates)).

Steps 4 and 5 of the buffer analysis process above are in fact an overlay analysis, which is explained in [section 2](#2-overlay-analysis). This is why buffer and overlay analyses are so often used together.

![A road and schools, a buffer around the road, and the schools selected within the buffer](../Assets/4_Theory/4_Theory_buffer_and_overlay.png)
*Figure 3. Answering a proximity question combines a buffer analysis (step 2) with an overlay analysis (step 3).*

### 1.2 Buffer analysis in the real world

> [!TIP]
> **Real-world examples of buffer analysis**
> - **Air quality and urban planning in the Helsinki region:** HSY uses *air quality zones* along busy roads. The zone width depends on the traffic volume, so it is a variable buffer: for a road with 20 000 vehicles per weekday, the recommended distance from the road to housing is 40 m and to sensitive sites, such as kindergartens and primary schools, 80 m. Planners use these zones to decide where new homes and schools should not be built.[^1]
> - **Emergency planning:** after the accident at the Fukushima Daiichi nuclear power plant in Japan in 2011, residents within a 20 km radius around the plant were evacuated. Counting the people and buildings inside such a zone is a typical buffer analysis.
> - **Public transport planning:** planners count how many residents live within walking distance of a stop or station, to see who benefits from a new line. You will do this yourself in Exercise 4 for the stations of the Ring Rail Line in Vantaa.

Buffer analysis can be performed in any GIS software. In QGIS you can find the **Buffer** tool in the **Processing Toolbox** or under *Vector* > *Geoprocessing Tools*.

## 2 Overlay analysis

**Overlay analysis** is a technique to combine two or more spatial datasets to derive new information about their spatial relationships. The layers are placed on top of each other, and a new output layer is created that combines the geometry and the attributes of the input layers, for example only the areas where they overlap.

Overlay analysis answers questions such as: which areas meet all my conditions at the same time? Which buildings are at risk of flooding? Which parts of a planned road go through a nature reserve?

You have already used a form of overlay analysis in Exercise 1, where you combined the boarding data of the stops with the small areas they are located in (**Join attributes by location**). This section is about vector overlay; overlay with raster data follows in [Theory 5](5_Theory.md).

The **overlay analysis process** involves the following steps:

![The four steps of overlay analysis](../Assets/4_Theory/4_Theory_overlay_diagram.drawio.png)
*Figure 4. The process of overlay analysis.*

Overlay analysis is a powerful tool in GIS because it allows the combination of multiple datasets to generate new information and support decision-making. It is commonly used in land-use planning, environmental analysis, market research, demographic analysis and infrastructure development.

> [!TIP]
> **Real-world examples of overlay analysis**
> - **Site suitability:** in his book *Design with Nature* (1969), the landscape architect Ian McHarg drew factors such as slope, soils, flood risk, forests and historic sites on transparent sheets and placed them on top of each other to find the best route for a new road and the best sites for development. GIS overlay analysis is the digital version of this method. In Part 3 of Exercise 4 you will use it to find a site for a new hotel and congress centre.
> - **Flood risk in Finland:** flood hazard maps show where the water would spread in a flood. Flood risk maps are made by overlaying these hazard areas with residential buildings, transport routes and key services such as hospitals, water utilities and power stations. Based on this, 18 areas in Finland have been designated as significant flood risk areas.[^2]
> - **Environmental impact assessment:** when a new road, railway or wind farm is planned, its area is overlaid with protected areas, such as Natura 2000 sites, groundwater areas and noise-sensitive buildings, to see which of them it would affect.

### 2.1 Overlay operations

There are several types of overlay operation. They differ in which parts of the input layers end up in the output (Figure 5).

![Vector overlay methods: union, intersect, symmetrical difference, identity, clip, erase and split](../Assets/4_Theory/4_Theory_vector_overlay_methods_Saylor.jpg)
*Figure 5. Vector overlay methods. Image: Essentials of Geographic Information Systems, Saylor Academy (2012), [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/).*[^3]

| | Operation | What the output contains | Tool in QGIS |
|--|--|--|--|
| (a) | **Union** | All areas of both input layers, split where they overlap, with the attributes of both layers. | **Union** |
| (b) | **Intersection** | Only the areas where the input layers overlap, with the attributes of both layers. | **Intersection** |
| (c) | **Symmetrical difference** | Only the areas that are in one of the layers but **not** in both: the overlapping parts are left out. It is the opposite of an intersection. | **Symmetrical difference** |
| (d) | **Identity** | The extent of the input layer, with attribute information from the overlay layer added where they overlap. | No single tool |

In addition to these overlay methods, other common **multiple layer geoprocessing tools** are available:

| | Operation | What the output contains | Tool in QGIS |
|--|--|--|--|
| (e) | **Clip** | The parts of the input layer that fall inside the clip layer, like using a cookie cutter. Only the attributes of the input layer are kept. | **Clip** |
| (f) | **Erase** | The parts of the input layer that fall **outside** the erase layer: the opposite of clip. | **Difference** |
| (g) | **Split** | The input layer divided into several pieces or layers, based on the features of a split layer. | For example **Split with lines** |

> [!NOTE]
> The names of the tools differ between GIS programs. The *Erase* tool, for example, is called **Difference** in QGIS. If you cannot find a tool, read the descriptions in the **Processing Toolbox**: they explain what each tool does.

> [!TIP]
> Hungry for more? Check out this in-depth description of multiple layer analysis: <https://saylordotorg.github.io/text_essentials-of-geographic-information-systems/s11-02-multiple-layer-analysis.html>

### 2.2 Geometric predicates

**Geometric predicates** are functions used to determine the spatial relation a feature has with another, by comparing whether and how their geometries share a portion of space. You will find them in many QGIS tools that combine layers, such as **Select by Location**, **Extract by Location** and **Join attributes by location**. Don't hesitate to come back to this section when you run into them.

![Green circles 1 to 4 compared with an orange rectangle](../Assets/QGIS_docs/selectbylocation.png)
*Figure 6. Looking for spatial relations between layers. Image and descriptions below: QGIS Documentation, © QGIS Project, CC BY-SA 3.0.*[^4]

Using the figure above, we are looking for the green circles by spatially comparing them to the orange rectangle feature. Available geometric predicates are:

- **Intersect**: Tests whether a geometry intersects another. Returns 1 (true) if the geometries spatially intersect (share any portion of space: overlap or touch) and 0 if they don't. In the picture above, this will return circles 1, 2 and 3.

- **Contain**: Returns 1 (true) if and only if no points of b lie in the exterior of a, and at least one point of the interior of b lies in the interior of a. In the picture, no circle is returned, but the rectangle would be if you would look for it the other way around, as it contains circle 1 completely. This is the opposite of *are within*.

- **Disjoint**: Returns 1 (true) if the geometries do not share any portion of space (no overlap, not touching). Only circle 4 is returned.

- **Equal**: Returns 1 (true) if and only if geometries are exactly the same. No circles will be returned.

- **Touch**: Tests whether a geometry touches another. Returns 1 (true) if the geometries have at least one point in common, but their interiors do not intersect. Only circle 3 is returned.

- **Overlap**: Tests whether a geometry overlaps another. Returns 1 (true) if the geometries share space, are of the same dimension, but are not completely contained by each other. Only circle 2 is returned.

- **Are within**: Tests whether a geometry is within another. Returns 1 (true) if geometry a is completely inside geometry b. Only circle 1 is returned.

- **Cross**: Returns 1 (true) if the supplied geometries have some, but not all, interior points in common and the actual crossing is of a lower dimension than the highest supplied geometry. For example, a line crossing a polygon will cross as a line (true). Two lines crossing will cross as a point (true). Two polygons cross as a polygon (false). In the picture, no circles will be returned.

> [!TIP]
> In the schools example of [section 1.1](#11-buffer-analysis-needs-overlay-analysis), *intersect* selects every school that is at least partly inside the buffer, while *are within* only selects schools that are completely inside it. For points the result is the same, but for polygons, such as school buildings or school yards, it can make a big difference.

# Time to get your hands dirty! Move on to the [4th exercise](4_Exercise.md) to apply this new knowledge

[^1]: HSY: Air quality zones. <https://www.hsy.fi/en/air-quality-and-climate/information-for-urban-planning/air-quality-zones/>
[^2]: Vesi.fi: How are flood risks managed? <https://www.vesi.fi/en/water-topics/how-are-flood-risks-managed/>
[^3]: Essentials of Geographic Information Systems, section 7.2 Multiple Layer Analysis. Saylor Academy (2012), CC BY-NC-SA 3.0. <https://saylordotorg.github.io/text_essentials-of-geographic-information-systems/s11-02-multiple-layer-analysis.html>
[^4]: QGIS Documentation, Geometric predicates. <https://docs.qgis.org/latest/en/docs/user_manual/processing_algs/qgis/vectorselection.html#select-by-location>
