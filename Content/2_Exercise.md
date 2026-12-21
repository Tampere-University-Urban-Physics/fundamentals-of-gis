### Fundamentals of Geographic Information Systems (GIS)

# Exercise 2: Georeferencing & digitizing

By Jonathon Taylor

*Updated by Rowan van der Kaaden* 

> [!NOTE]
> **Use of AI:** This material was revised in 2026 with the help of generative AI (Claude, by Anthropic). AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, add images, and draft the self-check and quiz questions. The course teacher reviewed and edited all changes and is responsible for the content.

## Overview & purpose
Urban areas undergo continuous development, and maps need to be updated regularly to account for new construction, demolition, and land use changes for example. In this tutorial, the objective is to **edit a GIS layer to show urban development**. In this case, we will be looking at the development of the Nokia Arena in the city centre of Tampere, Finland. 

## Objectives

By the end of this exercise, you will be able to:

- **Explain what georeferencing is** and georeference a scanned plan with ground control points
- **Judge the accuracy** of a georeferenced image
- **Edit an existing vector layer**: delete features that no longer exist and digitize new ones
- **Create a new vector layer** with its own geometry type and attribute fields, and fill it by digitizing
- **Use the attributes you created** in a map, for example as labels

## Data used

- OpenStreetMap: https://www.openstreetmap.org/
	- A free, open geographic database updated and maintained by a community of volunteers via open collaboration.
	- Used as a source for the buildings, roads, and railways.
	- © OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright)

- Tampere City Nokia arena plans (WSP, planning document of the City of Tampere)

## Completion

Complete the exercise and submit at least the following:

1. Maps of the outcome of the exercise

	- Use the tips from Exercise 1 to choose the map elements and improve your map

2. The Exercise 2 quiz on Moodle (see [section 3](#3-quiz))

Before you submit, check your map with [section 2](#2-check-your-map-before-submitting).

## 1 Exercise phases
### 1.1 Getting familiar with the data
It is good to be familiar with the area you will be working with in this exercise:
- https://en.wikipedia.org/wiki/Nokia_Arena_(Tampere)
- https://www.google.com/maps/@61.4939,23.7743,17z

1. **Download the data.** Download `2_Exercise_data.zip` from the [Github repository](https://github.com/Tampere-University-Urban-Physics/fundamentals-of-gis/tree/master/Data), save it in a folder for this exercise, and extract the contents from the zip. 

2. **Add the vector layers.** Open QGIS and load `tampere_buildings.shp`, `tampere_roads.shp`, and `tampere_railway.shp` (see Exercise 1, step 2.1 if you don't remember how). The project CRS will change to the CRS of these layers: ETRS89 / TM35FIN(E,N) (EPSG:3067).

> [!TIP]
> Select all your vector layers at once by arranging the files by file type when you are adding your layers. Click on the file type header > click on the first SHP file in the list > press and hold SHIFT key > click on the last SHP file on the list.

3. **Add satellite imagery.** Double-click *Google Satellite* under *XYZ Tiles* in the Browser panel. The layer will then show up in the Layers panel and in your map. 

> [!NOTE]
> If *Google Satellite* is not in your Browser panel: right-click *XYZ Tiles* and choose *New Connection*. Give it a name (like Google Satellite), enter this URL and press OK:
> 
> `https://mt1.google.com/vt/lyrs=s&x={x}&y={y}&z={z}`

4. **Explore the data.** Take a moment to examine the data you added. What is it about? What kind of attributes does the data have? Can you find where the Nokia Arena was built? Does the arena exist in the tampere_buildings layer? What about in the Google Satellite imagery?

> [!TIP]
> The arena is at about 328300 east, 6822050 north in ETRS89 / TM35FIN(E,N). You can see the coordinates of your mouse pointer in the status bar at the bottom of the QGIS window.

The buildings, roads and railways come from OpenStreetMap, but they show the area **before** the arena was built: there are new buildings now, and an old building has been demolished. Maps like this are updated from new aerial imagery, from surveyors' measurements, or from building plans submitted to the city. We will use the last option: a plan from the city planning department.

---

### 1.2 Georeferencing the arena plans 

In the downloaded data, there is a file, `nokia_areena_plan.tif`, that was saved from a PDF on the Tampere City website. It is a raster, but it has **no spatial information**: QGIS knows the colour of each pixel, but not where on Earth that pixel is. **Georeferencing** adds this information, by matching recognisable features in the image to the same features in data that already has coordinates (see Theory 2).

1. **See the problem for yourself.** Add `nokia_areena_plan.tif` to your map as a raster layer (*Data Source Manager* > *Raster*). If QGIS asks for a CRS, just press OK. Right-click the layer and choose *Zoom to Layer* ![](../Assets/QGIS_docs/mActionZoomToLayer.png). Where did the plan end up compared to Tampere, and what are the coordinates in the status bar? Why do you think QGIS put it there? Note down your answer, you will need it in the quiz. Then remove the layer again (right-click > *Remove Layer*).

2. **Open the Georeferencer.** From the main window, choose *Layer* > *Georeferencer*. In the *Georeferencer* window, choose *File* > *Open Raster* and select `nokia_areena_plan.tif`. 

<!-- TODO (Rowan): screenshot of the Georeferencer window with nokia_areena_plan.tif open and 4+ GCPs in the GCP table. Save as Assets/2_Exercise/QGIS_georeferencer_window.png and add: ![The Georeferencer window with the arena plan and the GCP table at the bottom](../Assets/2_Exercise/QGIS_georeferencer_window.png) -->

3. **Plan your control points.** Georeferencing works with **ground control points (GCPs)**. A GCP is a pair of coordinates for the same location: where it is in the image (in pixels), and where it is on the map (in metres in our CRS). From these pairs, QGIS calculates how to shift, rotate, scale and stretch the image so that it fits the map. Before you start clicking, look at the plan and the map side by side and choose your points:

	- **Choose features that exist in both** the plan and your map layers, and that you can pinpoint exactly: corners of buildings that already existed, road intersections, or railway crossings. The new buildings in the plan are **not** good GCPs, because they are not in your map data yet!
	- **Spread them out** over the whole image, for example one near each corner. Points that are close together fit that area well, but the rest of the image can still be off.
	- **Use at least four.** Each transformation type needs a minimum number of GCPs (the *Projective* transformation we use needs four). More points than the minimum let QGIS average out small clicking errors and show you how well each point fits.

4. **Add the GCPs.** For each point:

	- Make sure *Add Point* ![](../Assets/QGIS_docs/mActionAddGCPPoint.png) is active, and click the location in the plan in the *Georeferencer* window. Zoom in for a precise location.
	- A dialog *Enter Map Coordinates* appears. You could type the coordinates if you knew them, but it is simpler to press *From Map Canvas*. The *Georeferencer* window disappears (don't worry).
	- Click the same location on the main QGIS map canvas. The *Georeferencer* reappears with the coordinates filled in. Press OK.
	- Repeat for the other points. Each GCP appears in the *GCP table* at the bottom of the window.

5. **Set up the transformation.** Press *Transformation Settings* ![](../Assets/2_Exercise/QGIS_georeferencer_settings.png) in the *Georeferencer* toolbar, and set:

	- *Transformation type*: **Projective**. The transformation type is the mathematical method used to fit the image to your GCPs. *Projective* can shift, rotate, scale and also correct a "tilted" image (for example a plan that was scanned or photographed at a slight angle), while keeping straight lines straight. Simpler types (such as *Helmert*) only shift, rotate and scale; more flexible types (such as *Thin Plate Spline*) bend the image locally to fit every GCP exactly.
	- *Target CRS*: the project CRS, ETRS89 / TM35FIN(E,N)
	- *Output file*: an informative name, for example `arena_plan_modified.tif`, in your exercise folder

<!-- TODO (Rowan): screenshot of the Transformation Settings window with this exercise's settings (Projective, EPSG:3067, arena_plan_modified.tif, Set target resolution unticked). Save as Assets/2_Exercise/QGIS_transformation_settings.png and add: ![The Transformation Settings for this exercise](../Assets/2_Exercise/QGIS_transformation_settings.png) -->

> [!WARNING]
> Make sure **Set target resolution** is **not** ticked. QGIS then calculates a suitable pixel size from your GCPs. If you set a resolution by hand in the wrong units, the output can become enormous or a few pixels in size.

Press OK.

6. **Check the residuals.** The *GCP table* now shows a *Residual* for each point: how far (in pixels) that point is from where the transformation puts it. If one point has a much larger residual than the others, it was probably clicked in the wrong place. Select it and delete or move it.

7. **Run the georeferencing.** Press *Start Georeferencing* ![](../Assets/QGIS_docs/mGeorefRun.png) in the *Georeferencer* toolbar. QGIS shows the progress and writes the new raster to your output file.

8. **Add the result to your map.** Close the *Georeferencer* window. It may ask you to save the GCP points: this is not needed here. GCP points are saved as a `.points` file, which you would only need if you wanted to adjust or redo the same georeferencing later. Your georeferenced raster is already saved as a new file. Drag it below the building, road and railway layers to see how it fits, and save your QGIS project.

> [!TIP]
> The georeferenced raster is normally added to your map automatically (*Load in project when done* in the *Transformation Settings*). If it isn't, add it yourself with the *Data Source Manager* as a **raster** layer.

9. **Question the accuracy.** Does the plan line up with the buildings, roads and railways? It doesn't have to be perfect for this exercise, but you should know **how** good it is. Use *Measure Line* ![](../Assets/QGIS_docs/mActionMeasure.png) to measure the offset between a few building corners in the plan and in the buildings layer. How large is the error, and is that accurate enough for a map of bus stops? Would it be for an engineer designing a new road? Besides your GCPs, what other reasons could there be that the plan and the map data don't match perfectly? If the offset is clearly visible everywhere, try again with more GCPs that are better spread out.

---

### 1.3 Editing the layers

Now we will **remove a building that no longer exists, add the arena and the other new buildings**, and **create a new layer with the bus stops**.

1. **Turn on the Digitizing Toolbar.** Choose *View* > *Toolbars* and make sure *Digitizing Toolbar* is ticked. This toolbar contains the tools to edit vector layers.

![The Digitizing Toolbar](../Assets/2_Exercise/QGIS_editing_toolbar.png)

2. **Start editing the buildings.** Click tampere_buildings in the Layers panel, then press *Toggle Editing* ![](../Assets/QGIS_docs/mActionToggleEditing.png) in the *Digitizing Toolbar*.

> [!IMPORTANT]
> QGIS always edits the layer that is **selected (highlighted) in the Layers panel**, not the layer you see on top in the map. Before you delete or draw anything, check which layer is highlighted. A pencil icon next to the layer name shows that it is in editing mode.

3. **Delete the demolished building.** There is one building at the south of the arena that has been demolished.

	- Choose the *Select Features* tool ![](../Assets/2_Exercise/QGIS_select_tool.png) (if you don't see it, turn on the *Selection Toolbar* like you did for the *Digitizing Toolbar*).
	- Click the building to select it. It turns yellow.
	- Press *Delete Selected* ![](../Assets/QGIS_docs/mActionDeleteSelected.png) in the *Digitizing Toolbar*, or press *Delete* on your keyboard.

4. **Digitize the new buildings.**
	
	- Choose *Add Polygon Feature* ![](../Assets/QGIS_docs/mActionCapturePolygon.png) in the *Digitizing Toolbar*.
	- Click around the corners of each new building in the plan (e.g. the arena), gradually drawing a new polygon. Right-click to finish the polygon. You then get the opportunity to fill in its attributes: give it a name (such as `Nokia Arena` in the `name` field), then press OK.

> [!TIP]
> QGIS connects your clicks with straight lines. A building with straight walls only needs a click at each corner, but for a round shape like the arena, **the more points you click, the more accurately your polygon follows the curve**. Zoom in and take your time.

5. **Save your edits.** When you have added all the new buildings, press *Save Layer Edits* ![](../Assets/QGIS_docs/mActionSaveEdits.png) and toggle editing off.

6. **Create a new bus stop layer.** The bus stops around the arena are marked as red dots in the plan. Instead of editing an existing layer, this time we create a new one. Choose *Layer* > *Create Layer* > *New Shapefile Layer* and set:

	- *File name*: an informative name, like tampere_bus_stops, in your exercise folder
	- *Geometry type*: **Point**. When you create a layer, you choose its geometry type, and every feature in it will have that type. Points are used for things that are small at the map's scale and only need a location (bus stops, trees, sensors), lines for things with a length (roads, railways, rivers), and polygons for things with an area (buildings, parks, districts). Which type did the buildings, roads and railway layers have?
	- CRS (below *Additional dimensions*): ETRS89 / TM35FIN(E,N), the same as the other layers
	- A new field: there is already a default field called `id`. Under *New Field*, write `road_locat` as the *Name* (it will hold the name of the road where the stop is) and set the *Type* to *Text (string)*. Press *Add to Fields List*.

<!-- TODO (Rowan): screenshot of the New Shapefile Layer window for tampere_bus_stops (Point, EPSG:3067, fields id and road_locat). Save as Assets/2_Exercise/QGIS_new_shapefile_layer.png and add: ![The New Shapefile Layer window for the bus stops](../Assets/2_Exercise/QGIS_new_shapefile_layer.png) -->

Press OK. You have now made an **empty point layer**: it has a file, a CRS and two attribute fields (`id` and `road_locat`), but no features yet. In the next step you fill it by digitizing one point per bus stop, and you fill in the fields with information from the roads layer.

> [!TIP]
> Throughout this exercise, you can switch layers on and off with the check boxes in the Layers panel to keep the map readable. For the next step you only need the roads, the bus stops and the georeferenced plan, so you can hide the buildings, railway and satellite image.

7. **Digitize the bus stops.** This works like adding buildings, but now you also look up the road name of each stop with *Identify Features* ![](../Assets/QGIS_docs/mActionIdentify.png).

	- Select tampere_bus_stops in the Layers panel and toggle editing on.
	- Find a red dot in the georeferenced plan. Select the tampere_roads layer, and use *Identify Features* to click the road next to the stop. Find the road name in its attributes.
	- Select the tampere_bus_stops layer again and choose *Add Point Feature* ![](../Assets/QGIS_docs/mActionCapturePoint.png). You don't need to close the *Identify Results* panel.
	- Click on the red dot. Fill in an `id` (`1` for the first stop, `2` for the second…) and the road name in `road_locat`. Press OK.
	- Repeat this for each bus stop, then save your layer edits and toggle editing off.

> [!NOTE]
> GIS data on bus stops is already available from the City of Tampere and from OpenStreetMap. Here we make our own layer to practice how new data is created.

---

### 1.4 Map output

1. **Make the map.** You've finished your edits. Remove the georeferenced raster (you no longer need it) and make an informative map that shows the new buildings and the bus stops.

	- **Use the attributes you created**: label the bus stops with their road names (`road_locat`), and the arena with its name.
	- Change the symbology of your layers so that the new buildings and the bus stops stand out.
	- The layer names are good for saving data, but the underscores are not ideal for the legend. Rename them in the Layers panel or in the legend.
	- Do you think it would be good to keep the Google Satellite imagery in your map? Why, or why not?

2. **Choose the map elements.** Which elements you need depends on what the map is for. This map shows **where** the new buildings and bus stops are, so a reader may use it to find a bus stop or to judge how far it is from the arena:

	- A **title**, and a **legend** that tells new buildings, existing buildings and bus stops apart.
	- A **scale bar**, because distances matter on this map (how far is the nearest bus stop from the arena?).
	- A **north arrow**, to help readers who don't know Tampere to orient themselves, especially if you rotate the map.
	- The **data sources**: OpenStreetMap requires the credit "© OpenStreetMap contributors". Add the source of the satellite imagery too if you keep it.
	- Your **name**.

	Leave out anything that does not help to tell this story.

<!-- TODO (Rowan): add a screenshot of a correctly georeferenced plan on top of the buildings and roads layers, so that students can compare their result in step 1.2.9. -->

---

## 2 Check your map before submitting

Look at your exported map as if you were seeing it for the first time. There is no single correct map, so use these questions to spot problems, not as a recipe.

- [ ] Is it clear what the map shows, without reading this exercise?
- [ ] Do the new buildings and the bus stops stand out, and can you see the information you added to them?
- [ ] Does every element on the map help to tell its story, and is anything missing?
- [ ] Is all text readable, and is your name on the map?
- [ ] Did you export the map instead of taking a screenshot?

## 3 Quiz

After submitting your map, complete the **Exercise 2 quiz on Moodle**. It has multiple choice and open questions about georeferencing, ground control points, accuracy, editing and creating layers, and the choices you made for your map. Keep your QGIS project and your notes from step 1.2.1 at hand: some questions ask about your own work.

# Well done! You have updated a map yourself. Next time you see an outdated map, you know how it can be fixed.
