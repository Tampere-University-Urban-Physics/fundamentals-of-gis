### Fundamentals of Geographic Information Systems (GIS)

# Theory 5: Digital Elevation Model, Hillshade, and raster overlay analysis

*By Rowan van der Kaaden*

> [!NOTE]
> **Use of AI:** This material was revised in 2026 with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, and add images. The course teacher reviewed and edited all changes and is responsible for the content.

Let's get back to rasters. As discussed before, rasters are gridded data where each pixel (cell) represents some information. We can think of aerial photographs as rasters, where each pixel of the photo tells us the colour of the ground. Or, maybe the pixels tell us the height of the ground, or some kind of climate variable like temperature. Rasters represent the field view, where the geographical space (each pixel) is filled with some value.

In this section, we look at rasters that describe the **height of the Earth's surface**, what you can derive from them (hillshade, slope, contours), and how you can combine several rasters in an analysis. Most of the examples come from Muurla (a district of Salo, in Southwest Finland), the same area you will work with in Exercise 5.

## Digital Elevation Model (DEM)
There are various ways to represent three-dimensional surfaces in GIS. A **Digital Elevation Model (DEM)** is a digital representation of the topography of an area, typically stored as a raster: a grid where every cell holds one elevation value. Because each location has only one height value, a DEM cannot show overhangs or caves. For that reason, DEMs are sometimes called 2.5D rather than truly 3D.

A raster grid is not the only way to store elevation. The two other common ones are:

- **Contour lines**: vector lines that connect points of equal elevation (more about these [below](#contours)).
- **Triangulated Irregular Network (TIN)**: a vector surface made of triangles drawn between measured points. Where the terrain is complex, you can use more points (and smaller triangles); where it is flat, a few large triangles are enough.

The figure below shows the same 1.2 km × 1.2 km area in Muurla stored in these three ways.

![The same area in Muurla as a raster DEM, as contour lines and as a TIN](../Assets/5_Theory/5_Theory_elevation_models.png)
*Own figure, made from the Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA).*

DEM data is collected using various methods, including remote sensing techniques such as LiDAR (Light Detection and Ranging, also called laser scanning), radar, or photogrammetry. These methods involve sending out signals or capturing images from different perspectives to measure the height of the Earth's surface at specific points. The measured points are then interpolated to create a continuous raster of elevation values.

The figure below shows a DEM of Finland. You can see the low coastal areas in the west and south, and the higher terrain in Lapland.

![Digital elevation model of Finland](../Assets/5_Theory/5_Theory_DEM_finland.png)
<!-- TODO (Rowan): add the data source / credit for this DEM of Finland (e.g. "Data: National Land Survey of Finland, CC BY 4.0"). -->

> [!TIP]
> In Finland, the National Land Survey (Maanmittauslaitos) publishes elevation models made from airborne laser scanning as open data, with a cell size of up to 2 m. Students can download them through [PaITuli](https://paituli.csc.fi/), which is also where the DEM in Exercise 5 comes from.

DEMs are used for visualising and analysing terrain, mapping landforms, calculating slope and aspect, hydrological modelling, and determining visibility and line of sight. Some real-world examples:

- **Flood mapping**: the Finnish Environment Institute and the regional authorities use elevation models to map which areas would be under water at different flood levels. Municipalities use these maps when they decide where new houses may be built.
- **Visibility of wind farms**: in the environmental impact assessment of a wind farm, a DEM is used to calculate from where the turbines will be visible (a *viewshed analysis*).
- **Infrastructure planning**: engineers use DEMs to plan the route of roads, railways and pipelines, and to estimate how much soil must be moved.
- **Forestry and agriculture**: slope and wetness indices calculated from DEMs show where heavy machinery can drive and where the ground stays wet.

### DEM, DSM and DTM
The term DEM is used in different ways. Sometimes it is a generic term for any elevation model, and sometimes it means the same as a DTM. It is therefore good to know the two more specific terms:

- A **Digital Surface Model (DSM)** represents the elevation of the Earth's surface **including** all the objects on it, such as buildings and trees. A city would have a very variable DSM because of the buildings.
- A **Digital Terrain Model (DTM)** represents the bare ground, **without** any objects on it.

![Cross-section comparing a digital surface model and a digital terrain model](../Assets/5_Theory/5_Theory_DSM_DTM.png)
*Own figure.*

Which one you need depends on the question. To model where rainwater flows over the ground, you need a DTM. To calculate how much sunlight reaches the roofs of buildings (for example for solar panels), or whether a new building blocks the view, you need a DSM. Laser scanning can produce both: the first return of the laser pulse comes from the top of trees and roofs (DSM), and the last return often from the ground (DTM).

> [!IMPORTANT]
> Always check which type of elevation model your data is. For example, the global Copernicus DEM used for the Muurla figures in this section is actually a DSM: in forested areas, it shows the height of the treetops rather than the ground.

### Sinks
A **sink** (also called a pit or depression) is a cell, or a group of cells, that is lower than all its neighbours, so water flowing into it has no way out. Some sinks are real, such as lakes, quarries, or kettle holes left by the glaciers. Many others are errors (artefacts) in the data, for example:

- small measurement errors or rounding of elevation values,
- road and railway embankments: the culvert under the road is not visible in the DEM, so the embankment acts like a dam,
- in a DSM, an open field surrounded by tall forest looks like a pit.

Sinks cause problems in hydrological analyses, such as calculating flow direction, flow accumulation, and watersheds, because the modelled water gets "stuck" in them. **Filling sinks** is therefore a common preprocessing step. Two common approaches exist:

- **Filling** raises the elevation of the cells in the sink up to the level of its lowest outlet (the *spill point*), so water can flow out.
- **Breaching** lowers (cuts through) the barrier that blocks the flow, for example an embankment, which is often more realistic.

![A sink in a cross-section before and after filling, and the areas raised by filling sinks in Muurla](../Assets/5_Theory/5_Theory_sinks.png)
*Own figure, made from the Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA).*

In the map on the right, the blue areas were raised by filling. Notice how large some of them are: many are open fields surrounded by forest, which look like pits in this DSM. This is a good example of why you should know your data before you analyse it.

> [!TIP]
> Want to learn more about why and when filling sinks is necessary? Watch for example this video: <https://www.youtube.com/watch?v=6rcx4OwnryI>

### Hillshade
The **hillshade** technique creates a shaded relief image of a DEM. It simulates how the terrain would look when lit by the sun from a certain direction, which gives a strong sense of depth and makes the landforms easy to see.

The hillshade is calculated from the slope and aspect (the direction a slope faces) of each cell, and the position of the light source, given as:

- **Azimuth**: the compass direction the light comes from. A common default is 315°, i.e. from the northwest.
- **Altitude**: the angle of the light above the horizon. A common default is 45°.

Slopes facing the light are bright, and slopes facing away are dark.

> [!NOTE]
> Light from the northwest is not realistic in the northern hemisphere, where the sun never shines from the north at midday. It is used because most people perceive the relief correctly when the light comes from the top left of the map. With light from the southeast, valleys can look like ridges and ridges like valleys.

![Hillshade of Finland](../Assets/5_Theory/5_Theory_hillsade_finland.png)
<!-- TODO (Rowan): add the data source / credit for this hillshade of Finland. -->

A hillshade is often shown together with the DEM: you put the coloured DEM on top of the hillshade and make it partly transparent. The colours then show the elevation, and the shading shows the shape of the terrain.

![DEM, hillshade, and the DEM on top of the hillshade for Muurla](../Assets/5_Theory/5_Theory_hillshade_muurla.png)
*Own figure, made from the Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA).*

Real-life examples of hillshades:

- **Topographic and outdoor maps**: many topographic maps, hiking maps and ski maps use relief shading as a background, so map readers can see the terrain at a glance.
- **Archaeology**: hillshades of laser scanning data reveal features that are hard to see on the ground, because the laser also reaches the ground below the trees. This is how, for example, the remains of thousands of Maya structures were mapped under the rainforest in Guatemala, and how old charcoal kilns, tar pits, and trenches are found in Finnish forests.
- **Geology**: hillshades show landforms such as eskers, drumlins and fault lines, for example the landforms left behind by the ice sheet in Finland.

### Slope
A DEM provides the data needed to calculate the **slope** of the terrain, i.e. how steep the ground is in each cell. Slope is calculated from the elevation differences between a cell and its neighbours and is usually expressed in degrees (0° = flat, 90° = vertical) or in percent (rise ÷ run × 100, so 100% = 45°).

![Slope calculated from the DEM of Muurla, as continuous values and in classes](../Assets/5_Theory/5_Theory_slope.png)
*Own figure, made from the Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA).*

As the figure shows, a slope raster is often classified into a few classes that are relevant for a decision. Real-life examples:

- **Agriculture**: steep fields are hard to cultivate with machines and are prone to erosion. In Exercise 5, you will use slope as one of the criteria for finding the best areas for cultivation.
- **Accessibility**: accessibility guidelines often limit ramps to a gradient of about 1:12 (8%, under 5°). Slope maps of a city can show which streets are difficult for wheelchair users or people with a pram.
- **Natural hazards**: most snow avalanches start on slopes of about 30–45°, so avalanche warning maps highlight these slopes. Slope is also a key factor in landslide risk maps.
- **Construction and infrastructure**: building on steep slopes is more expensive, and roads and railways have a maximum gradient.

### Contours
You have probably seen **contour lines** on topographic maps, such as hiking or orienteering maps. Contour lines connect points of equal elevation, usually at a fixed interval (for example every 5 m). They are a vector way to show elevation. Their spacing also shows the slope: lines that are close together mean a steep slope, and lines that are far apart mean a gentle slope. Closed circles show peaks (or depressions).

![A hill cut at every 5 m, the resulting contour lines, and the contour lines of an area in Muurla](../Assets/5_Theory/5_Theory_contours.png)
*Own figure, the right panel made from the Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA).*

Real-life examples:

- **Orienteering and hiking maps**: orienteers navigate largely by the contour lines, which typically have an interval of 5 m on orienteering maps.
- **Construction and landscape design**: site plans use contour lines (often at 0.5–1 m intervals) to show the existing terrain and the planned new ground level.

In QGIS, you can create contour lines from a DEM with the **Contour** tool.

## Raster analysis
Just like with vectors, we can do analyses and calculations with rasters. In raster analysis, you combine and analyse one or more raster layers to derive new information. Each raster layer is a grid of cells, and each cell contains a value that represents an attribute or a measurement. When you combine two or more rasters, the values of the cells **in the same location** are combined cell by cell, using a rule or an operation. This is why the rasters need to have the same cell size, extent and coordinate reference system. In QGIS, the **Raster Calculator** is commonly used for this.

The most common operations used in raster analysis are:

### 1. Overlay operations
Overlay operations combine two or more raster layers into a new output layer. Examples:

- *Union*: keeps the cells that have a value in **any** of the input layers (A OR B). For example: which areas are restricted for building, because they are either protected or in a flood zone?
- *Intersection*: keeps only the cells that have a value in **all** input layers (A AND B). For example: which areas are both protected and in a flood zone?
- *Difference*: compares the values of the same cells in two layers and outputs the difference, often the change over time. For example: subtracting a DEM from 2020 from a DEM from 2024 shows where the ground has been lowered (a gravel pit, erosion) or raised (a new embankment, a landfill). The same is done with repeated laser scans to measure how glaciers melt or how much material a landslide moved.

![Union, intersection and difference of small example rasters](../Assets/5_Theory/5_Theory_overlay_operations.png)
*Own figure.*

### 2. Mathematical operations
Mathematical operations calculate with the values of the cells in the same location in different layers. Common operations include addition, subtraction, multiplication and division, and statistics such as the mean, median or standard deviation of several layers. Examples:

- **Weighted overlay**: in a suitability analysis, each criterion is ranked and the rankings are summed, with a higher weight for the more important criteria. In Exercise 5, the soil is twice as important as the slope (see the figure below).
- **Vegetation index**: the NDVI, which shows how green and healthy vegetation is, is calculated from two bands of a satellite image: NDVI = (NIR − Red) / (NIR + Red).
- **Height of objects**: subtracting a DTM from a DSM (DSM − DTM) gives the height of buildings and trees, for example to estimate the amount of wood in a forest.

![A weighted sum of a soil rank and a slope rank raster](../Assets/5_Theory/5_Theory_math_operations.png)
*Own figure.*

### 3. Boolean operations
Boolean operations use conditions (for example `slope < 15`) and Boolean logic (AND, OR, NOT) to decide for each cell whether a condition is true (`1`) or false (`0`). They create binary or categorical output layers based on criteria, and they can also be used to reclassify raster data. Examples:

- **Suitability**: which cells have a slope under 15° AND are not water? This is the kind of criterion you will use in Exercise 5.
- **Simple flood model**: which cells have an elevation below the expected flood water level? (`DEM < 3` gives `1` for the cells that would be under water at a water level of 3 m.)

![Boolean operations on a slope raster and a water raster](../Assets/5_Theory/5_Theory_boolean_operations.png)
*Own figure.*

> [!TIP]
> You can combine Boolean and mathematical operations. Multiplying a raster by a `0`/`1` layer keeps the values where the condition is true and sets the rest to `0`. You will use this trick in Exercise 5 to remove the unsuitable areas.

Raster analysis is used in many GIS applications, such as land suitability analysis, environmental modelling, habitat analysis, urban planning, and natural resource management. It lets you integrate very different datasets, such as DEMs, satellite images, land cover maps and soil maps, to support decisions.

# Time to get your hands dirty! Move on to the [5th exercise](5_Exercise.md) to apply this new knowledge
