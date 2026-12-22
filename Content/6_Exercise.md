### Fundamentals of Geographic Information Systems (GIS)

# Exercise 6: Finding the source of a historic disease outbreak

By Jonathon Taylor

*Updated by Rowan van der Kaaden* 

> [!NOTE]
> **Use of AI:** This material was revised with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, add images, and draft the self-check and quiz questions. The course teacher reviewed and edited all changes and is responsible for the content.

## Overview & purpose
This exercise uses data from a historical event in London, which many people consider to be the original use of mapping to understand disease transmission. In the 1800s, London was a rapidly growing city, with huge amounts of migration from rural England to the city. However, the city lacked modern infrastructure, and disease and over-crowding were rife.

In 1854, there was a large cholera outbreak in London, with 120 deaths within three days in the Soho area of the city. Public health officials in the city were convinced that many diseases, including cholera, were spread by "miasma" or "bad air", a medical theory long abandoned now. A doctor and scientist in London, John Snow, was convinced that it was spread through contaminated water, but needed evidence to support his theory and convince city officials to close contaminated water pumps. To do this, he surveyed households in the area, plotted the locations of households with deaths, and used this quantitative data to develop a theory about the contaminated water source.

Henry Whitehead, the local priest, knew the area and residents in Soho well, and initially did not agree with John Snow's theory about the contaminated water pump because he knew of residents who drank from the well and did not get sick. He began his own study, interviewing residents using a qualitative social science approach, and eventually came to agree with the theory about the contaminated pump. Crucially, it was Whitehead's interviews that uncovered how the well became contaminated.

![John Snow's map of the 1854 cholera outbreak in Soho, London](../Assets/6_Exercise/Snow_cholera_map.jpg)
*John Snow's map of the 1854 cholera outbreak in Soho, from* On the Mode of Communication of Cholera *(2nd edition, 1855). Public domain.*

In this exercise, you will recreate one of the most famous epidemiological studies with modern GIS tools. The research question is:

- **Which water pump was the source of the 1854 cholera outbreak in London?**

## Objectives

By the end of this exercise, you will be able to:

- **Turn a table with coordinates into a spatial layer** and reproject it
- **Georeference a historic map** on your own, and judge how well it fits
- **Use proximity (Thiessen/Voronoi polygons) and a weighted mean centre** to link events to their most likely source
- **Make a heatmap** (kernel density estimation) and **explain the effect of a weight field** on it
- **Decide yourself** which layers, styles and map elements answer a research question

## Data used

- `deathAddresses.csv`: the addresses of households with cholera deaths in 1854, with the number of deaths (`Num_Cases`) and coordinates in WGS 84 (`xcoord`, `ycoord`)
- `Water_Pumps.geojson`: the locations of the water pumps in the area. GeoJSON is another standard format for vector data, commonly used to send data between web applications.
- `Study_Area.shp`: the area of interest
- `Snow-cholera-map-1.tif`: a scan of John Snow's original map, **without** spatial information
- `Snow-cholera-map-1_modified.tif`: the same map, already georeferenced. Use it only to check your own result, or if your georeferencing fails.
- A basemap of modern London from *XYZ Tiles* (your choice)

John Snow's map comes from *On the Mode of Communication of Cholera* (2nd edition, 1855) and is in the public domain.

<!-- TODO (Rowan): confirm and add the source/credit of deathAddresses.csv, Water_Pumps.geojson and Study_Area.shp (digitized from Snow's map; original dataset unknown to Claude). -->
<!-- TODO (Rowan): add the unreferenced Snow-cholera-map-1.tif to 6_Exercise_data.zip before merging (a copy without georeferencing is in the project files, exercise6/Snow-cholera-map-1.tif). Claude did not change the ZIP because of the LFS setting in .gitattributes. -->

## Completion

Complete the exercise and submit at least the following:

1. Map(s) of the outcome of the exercise that answer the research question

2. The Exercise 6 quiz on Moodle (see [section 3](#3-quiz)). Some questions ask about what you noticed during the exercise, such as what the black bars on John Snow's map mean (step 1.2.4). Note down your answers as you go.

Before you submit, check your map with [section 2](#2-check-your-map-before-submitting).

## 1 Exercise phases

From this exercise on, the instructions tell you **what** to do more than **how**. If you don't remember how to do something, look back at the earlier exercises.

### 1.1 Getting familiar with the data

1. **Download the data.** Download `6_Exercise_data.zip` from the [Github repository](https://github.com/Tampere-University-Urban-Physics/fundamentals-of-gis/tree/master/Data), save it in a folder for this exercise, and extract it. Start a new QGIS project and save it in the same folder.

2. **Add the study area and a basemap.** Add `Study_Area.shp` and style it so that only its outline is visible. Then add a basemap of modern London from *XYZ Tiles*. What is the project CRS now?

3. **Add the deaths as points.** Data often does not come as a spatial dataset, but as a table, for example from observations during fieldwork. As long as the table has coordinates, GIS can turn each row into a point.

	- Open `deathAddresses.csv` in a text editor or spreadsheet first. Which columns does it have, and which of them hold the coordinates?
	- In QGIS, open the *Data Source Manager* > *Delimited Text*, and browse to `deathAddresses.csv`.
	- Check that QGIS recognised the file correctly: comma-delimited, the first row holds the field names, `xcoord` is the X field and `ycoord` is the Y field.
	- Set the *Geometry CRS* to EPSG:4326 - WGS 84: the coordinates are longitudes and latitudes in degrees. Press *Add*.

<!-- TODO (Rowan): screenshot of the Delimited Text tab with deathAddresses.csv (CSV, first record has field names, X = xcoord, Y = ycoord, EPSG:4326) and the sample data visible. Save as Assets/6_Exercise/QGIS_delimited_text.png and add: ![The Delimited Text settings for deathAddresses.csv](../Assets/6_Exercise/QGIS_delimited_text.png) -->

4. **Reproject the deaths.** The deaths are in a geographic CRS in degrees, while the study area and the pumps are in WGS 84 / UTM zone 30N (EPSG:32630) in metres. Reproject the deaths layer to EPSG:32630 and save the result as a **file** with an informative name, not as a temporary layer.

> [!WARNING]
> Use the **reprojected** deaths layer for all the analysis in this exercise. Tools such as the heatmap use distances in the units of the layer's CRS. In EPSG:4326, a radius of `50` means 50 **degrees**, not 50 metres.

5. **Show the number of deaths.** Style the reprojected deaths with graduated symbols based on `Num_Cases`. Choose the method, classes and sizes that you think show best which addresses had many deaths.

---

### 1.2 Georeferencing John Snow's map

Things have changed in this part of London since 1854. John Snow's own map shows the streets as they were, but `Snow-cholera-map-1.tif` is a plain scan: it has no spatial information yet.

1. **Georeference the map** onto your basemap, like you did in Exercise 2. This time you decide yourself which GCPs, transformation type and target CRS to use. Give the output an informative name.

> [!TIP]
> Many streets in Soho still follow the same lines as in 1854. Street corners and junctions that you can find both in the old map and in the basemap make good GCPs.

2. **Judge your result.** Does the map line up with the modern streets and with the deaths? Add `Snow-cholera-map-1_modified.tif` and compare it with your own result. Where do they differ, and by about how much? If your georeferencing failed, continue with `Snow-cholera-map-1_modified.tif`.

3. **Make it readable.** Order your layers in a way that makes sense, and make the old map partly transparent (*Layer Properties* > *Transparency*) so that you can see the modern city underneath.

4. **Look closely.** Zoom in on an area with many deaths. Besides the streets, John Snow drew black bars perpendicular to the streets. What do you think they represent? Note down your answer: you will need it in the quiz.

---

### 1.3 Finding the source of the outbreak

1. **Add the water pumps.** Add `Water_Pumps.geojson` and open its attribute table. What information is stored for each pump?

2. **Find the area closest to each pump.** Thiessen polygons divide space into regions based on proximity: every location inside a polygon is closer to the point (here, the pump) that the polygon was made from than to any other point (see Theory 6). In QGIS, they are called *Voronoi polygons*. Create Voronoi polygons from the pumps with the *Processing Toolbox*, and set the *Buffer region* to `50`%. What does this setting do?

3. **Which pump has the most deaths nearby?** First look at the map: which polygon do you think contains the most deaths? Use *Identify Features* ![](../Assets/QGIS_docs/mActionIdentify.png) to find the name of its pump and note it down. Then check your guess by counting the deaths in each polygon with a tool of your choice. Remember that one address can have several deaths.

> [!TIP]
> You already know one way to combine the information of two layers from Exercise 1. The *Processing Toolbox* also has tools that count points in polygons; look at their parameters.

4. **Find the centre of the deaths.** Another way to find the source is the **spatial mean** of the deaths: the average x- and y-coordinate of all deaths. Use the *Mean coordinate(s)* tool with `Num_Cases` as the weight field, so that an address with five deaths counts five times. Which pump is the mean centre closest to?

---

### 1.4 Heatmaps of the deaths

A heatmap shows how dense a phenomenon is as colour. The *Heatmap (Kernel Density Estimation)* tool fits a smooth "hill" over every point and adds the hills together, which results in a raster that reveals hotspots (see Theory 6).

1. **Make a heatmap without a weight.** Run the heatmap tool on the reprojected deaths, without a weight field. Try a few values for the radius and the pixel size. What do they change, and which values work for an area of this size? Which values did you choose?

2. **Compare it with your other results.** Style the heatmap with a colour ramp, and put the deaths, the mean centre and the pumps on top of it. Do the hotspot, the mean centre and the pump with the most deaths nearby point to the same place?

3. **Make a heatmap with a weight.** Run the tool again with the same radius and pixel size, but now with `Num_Cases` as the weight (under *Advanced Parameters*). Give it the same style as the first heatmap.

4. **Compare the two heatmaps.** Switch between them. What changed, where, and why? What do the values in each heatmap mean? Which heatmap gives the fairer picture of the outbreak?

> [!TIP]
> Heatmap values often have many decimals. You can round them in the legend in *Layer Properties* > *Symbology* > *Legend Settings* > *Number Format*.

---

### 1.5 Map output

1. **Make the map(s).** Make a map, or more than one, that answers the research question: which pump was the source of the outbreak, and how do your results show it? You decide which of your layers (deaths, pumps, Voronoi polygons, mean centre, heatmaps, old map, basemap) are needed, and whether one map or several tell the story best.

2. **Choose the map elements.** Decide yourself which map elements your map needs, based on what the map is for and who will read it. Leave out anything that does not help to tell the story, and be ready to explain your choices in the quiz.

---

## 2 Check your map before submitting

- [ ] Does the map answer the research question on its own?
- [ ] Can a reader see why you came to your conclusion?
- [ ] Can you explain why each element on the map is there?
- [ ] Are your name and the data sources on the map?

## 3 Quiz

After submitting your map, complete the **Exercise 6 quiz on Moodle**. It has multiple choice and open questions about [Theory 6](6_Theory.md) and about this exercise: importing and reprojecting data, georeferencing, Voronoi polygons, the mean centre, heatmaps and weights, and the choices you made for your map. Keep your QGIS project and your notes at hand: some questions ask about your own work.

# Well done! You have repeated John Snow's analysis with modern GIS tools, and used several methods to find the source of an outbreak.
