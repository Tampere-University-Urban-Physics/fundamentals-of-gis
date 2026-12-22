### Fundamentals of Geographic Information Systems (GIS)

# Exercise 4: Vector buffer & overlay analysis

*Adapted from the EEB-313 course (Helsinki University) by Rowan van der Kaaden and Jonathon Taylor* 

> [!NOTE]
> **Use of AI:** This material was revised with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, add images, and draft the self-check and quiz questions. The course teacher reviewed and edited all changes and is responsible for the content.

## Overview & purpose

A key part of urban planning and geospatial analysis is identifying suitable locations for new developments. For example, when planning a new school, you may want to know how many school-age children live nearby and where there is free land to build on. If you work for a business, you may want to find areas that could be good candidates to open a new store, based on the residents, their demographics, and their connection to public transport. GIS can help support these decisions.

The Ring Rail Line, also known as “Kehärata”, is a railway line that was opened in 2015 in the Helsinki capital region. The new rail route created a connection between Helsinki-Vantaa Airport and the Helsinki region commuter traffic network by joining the existing Vantaankoski and Main line branches. The approximately 18-kilometer-long Ring Rail Line connects to the existing rail network at the Vantaankoski and Hiekkaharju stations, and the track between Viinikkala and Ruskeasanta goes in an underground tunnel.

For the 2015 opening, altogether five new stations were constructed at Leinelä, Helsinki-Vantaa Airport, Aviapolis, Kivistö and Vehkala. Reservations were also made for four additional stations at Petas, Viinikkala, Ruskeasanta and Lapinkylä, to be built later in a second phase. Of these, the Aviapolis and Airport stations are located underground. Similarly, the reserved stations of Ruskeasanta and Viinikkala would be located underground.

The Ring Rail Line improves the accessibility of the airport area and the suburbs along the route, cuts down the journey times for over 12 million airport passengers per year, and was estimated to create employment for over 60 000 people.

<!-- TODO (Rowan): vayla.fi is blocked in Claude's environment, so this map could not be copied into the repo yet. Save it as Assets/4_Exercise/Keharata_map.jpg and change the link below to ../Assets/4_Exercise/Keharata_map.jpg -->
![Map of the Ring Rail Line with its overground and tunnel sections, stations and station reservations](https://vayla.fi/documents/25230764/35593193/Keh%C3%A4rata_kartta.jpg/a9017019-18d8-4a4d-a601-88b08a32fe87?t=1451313857883)
*Map: © Väylävirasto (Finnish Transport Infrastructure Agency). Legend in English: Pintarata = overground, Tunneli = tunnel, Asema = station, Asemavaraus = station reservation, Nykyiset asemat = current stations, Hämeenlinnanväylän parannus = improvement of Hämeenlinnanväylä.*

## Objectives

By the end of this exercise, you will be able to:

- **Find and download open data** yourself, and prepare it for analysis (filter, export, reproject, split features)
- **Organise a project with many layers** using layer groups and clear layer names
- **Use buffers** to answer questions about proximity, such as how many people live near a station
- **Choose and combine overlay tools** (intersection, difference) to find areas that meet several requirements
- **Decide yourself** which map elements your maps need, based on their purpose

## Data used

- Helsinki Region Transport (HSL): [HSL:n linjat](https://hri.fi/data/en/dataset/hsl-n-linjat) (public transport lines), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
	- You download this yourself in [section 1.1](#11-collecting-and-organising-the-data)
- `4_Exercise_data.zip`: stations, railways, roads, built-up areas, the airport area, aircraft noise zones, municipality borders, and residents per building in the capital region

<!-- TODO (Rowan): add the sources and licences of the layers in 4_Exercise_data.zip (Väylävirasto? City of Vantaa? HSY/SeutuCD for Capital_region_people?). -->

## Completion

Complete the exercise and submit at least the following:

1. Two maps of the outcome of the exercise: the Ring Rail Line ([section 1.2](#12-mapping-the-ring-rail-line)) and the suitable areas for the hotel & congress center ([section 1.4](#14-finding-a-location-for-a-new-airport-hotel--congress-center))

	- This time, you decide which map elements each map needs (see [section 1.5](#15-map-outputs))

2. The Exercise 4 quiz on Moodle (see [section 3](#3-quiz))

Before you submit, check your maps with [section 2](#2-check-your-maps-before-submitting).

## 1 Exercise phases

### 1.1 Collecting and organising the data

1. **Download the exercise data.** Download `4_Exercise_data.zip` from the [Github repository](https://github.com/Tampere-University-Urban-Physics/fundamentals-of-gis/tree/master/Data), save it in a folder for this exercise, extract it, and add all the layers to a new QGIS project.

2. **Organise your layers in groups.** This exercise uses a lot of layers, and you will create many more. **Layer groups** keep the Layers panel tidy: a group works like a folder, which you can expand, collapse, and switch on and off at once.

	- Press *Add Group* ![](../Assets/QGIS_docs/mActionAddGroup.png) at the top of the Layers panel (or right-click an empty part of the panel > *Add Group*) and give the group a name.
	- Drag layers into the group, or select several layers (Ctrl + click), right-click and choose *Group Selected*.
	- Start with, for example, the groups `Input data`, `Ring Rail Line`, `Analysis`, and `Archive`. Put the layers you no longer need in `Archive` and switch the group off, instead of removing them straight away: you may need them again.

> [!TIP]
> Give every new layer a clear name as soon as you create it (for example `stations_planned_buffer_1km` instead of `Buffered`), and keep short notes of what each layer contains. You will thank yourself in [section 1.4](#14-finding-a-location-for-a-new-airport-hotel--congress-center), and it is good practice for future work too.

3. **Add a basemap while you work.** Add a basemap, for example *OpenStreetMap* or *Google Satellite* under *XYZ Tiles* (Exercise 2) or one from the QuickMapServices plugin (Exercise 1, section 1.3). It helps you see where things are, and you can immediately see whether your layers line up with it. If a layer ends up in the wrong place, check its CRS.

4. **Explore the data.** What does each layer describe? Which geometry types and attributes do they have? In which CRS are they? Think of a layer order that makes the map readable while you work.

5. **Collect the Ring Rail Line data yourself.** The exercise data does not contain the railway line itself. In real projects, you often have to find data yourself, so you will download it from the open data of Helsinki Region Transport (HSL).

	- Go to the [HSL:n linjat](https://hri.fi/data/en/dataset/hsl-n-linjat) page in the Helsinki Region Infoshare (HRI) catalogue, and follow the link to the dataset on HSL's open data site.
	- The dataset contains all of HSL's public transport lines (more than 1000). Use the **filters** on the dataset page to keep only the lines you need: commuter **train** lines, in **one direction**, that are **in use**. Look at the attributes (such as `JL_LAJI`, `VERKKO`, `SUUNTA` and `AIK_VOIM`) and watch the map as you tick values: which values leave only the railway network?
	- Download the filtered data as a **Shapefile** and save it in your exercise folder.

<!-- TODO (Rowan): the HSL dataset link did not work during your review. Check that the HRI page still links to a working HSL dataset (Claude could not open HSL's site), and update the link if needed. -->

![The HSL:n linjat dataset on HSL's open data site, with all lines and the Download button](../Assets/4_Exercise/4_Exercise_data.png)
*The HSL:n linjat dataset on HSL's open data site (screenshot).*

![The dataset filtered to the commuter train lines](../Assets/4_Exercise/4_Exercise_data_selection.png)
*After filtering you should see only the commuter train lines, about 25 records (screenshot).*

> [!NOTE]
> The downloaded file may have a strange name like `HSL%3An_linjat.shp`: `%3A` is how a web address writes the character `:` (from *HSL:n linjat*). Give it a clear name, such as `HSL_train_lines.shp` (rename all files of the shapefile, or export it with a new name in QGIS).

> [!IMPORTANT]
> Open data portals change, and datasets are sometimes moved or removed. If you can't find or download the data, download `4_Exercise_HSL_lines.zip` from the [Github repository](https://github.com/Tampere-University-Urban-Physics/fundamentals-of-gis/tree/master/Data) instead. It contains the same train lines as `HSL_train_lines.shp`.

---

### 1.2 Mapping the Ring Rail Line

1. **Keep only the Ring Rail Line.** Add your HSL train lines to the project and inspect the features: what do you notice? There are duplicate entries for the Ring Rail Line, and many lines that we don't need. Go through the attribute table, selecting rows one by one, and find the entry that describes the full Ring Rail Line. Export it to a new layer (as in Exercise 3), and move the original layer to your `Archive` group.

> [!IMPORTANT]
> The HSL data uses a different CRS from the rest of the exercise data. When you export the Ring Rail Line, save it in **ETRS89 / TM35FIN(E,N) (EPSG:3067)**, like the other layers. Why does this matter for the buffers you will make later?

2. **Split the line into overground and underground sections.** For the map we want to show the underground part of the line as separate sections.

	- Use the **Split Features** tool on your Ring Rail Line layer. Where do you find it? Look in the menus and toolbars, or type its name in the search bar at the bottom left of the QGIS window (Ctrl + K). Searching for tools is a skill you will use a lot.
	- Use the satellite imagery and the map in the [Overview](#overview--purpose) to find where the track goes underground and where it comes back up, and split the line at those points. You might want to give the line a bright symbol first, to see it better while editing.
	- Add a field that tells whether each section is overground or underground, and fill it in. This can be text (such as `overground` / `underground`) or a number (such as `1` / `0`).
	- Save your edits and toggle editing off.

> [!TIP]
> Stuck with splitting? This video shows how it works: [How to Split and Merge Lines in QGIS](https://www.youtube.com/watch?v=vLL4hdDO1zU).

3. **Prepare the stations.** Look at the `Railway_stations` and `Ring_rail_line_stations` layers. For the map we only want the stations on the Ring Rail Line, divided into existing (before 2015), new, and planned stations.

	- Make a layer with only the existing stations that are on the Ring Rail Line. You know two ways to do this: deleting features (Exercise 2) or exporting selected features (Exercise 3). Which one keeps your original data safe? It is easier to see the stations if you switch the satellite imagery off.
	- `Ring_rail_line_stations` already has a `Stage` field that tells which stations are new and which are planned. Look at its values: the data was made before the line opened in 2015. What would be a better label for these stations in your legend today?
	- Optional: convert the stations from polygons to points with the *Centroids* tool. At this scale, points are easier to see and to label.

4. **Make the Ring Rail Line map.** The purpose of this map is to show a reader who doesn't know the area **how the Ring Rail Line runs, where it goes underground, and which of its stations are existing, new, or planned**. Plan your map for that purpose:

	- Use your new field and the `Stage` field to symbolise the overground and underground sections and the different kinds of stations.
	- Choose a basemap that gives context but doesn't compete with your data, for example a light grey basemap from QuickMapServices (such as *CartoDB Positron*) or *OpenStreetMap*. Does satellite imagery work well here?
	- Only include what helps to tell this story. Do you need the other railways, roads or the airport?
	- Optionally, label the stations with their names (`Name` field).

You will finish this map in [section 1.5](#15-map-outputs).

---

### 1.3 Who lives near the new stations?

The Ring Rail Line improves the commuter traffic network and the accessibility of the suburbs along the track, but how does this show in real numbers? Find out **how many people live within 1 kilometre** of:

- (a) the **planned** stations only, and
- (b) **all** Ring Rail Line stations (new and planned stations combined).

Write down your answers: the Moodle quiz asks for them.

1. **Buffer the planned stations.** Use the *Buffer* tool (*Processing Toolbox*) to make a 1 km buffer around the planned stations in `Ring_rail_line_stations`. To buffer only the planned stations, select them first and tick *Selected features only* in the *Buffer* tool.

2. **Count the residents.** `Capital_region_people` contains the number of residents per building.

	- Which buildings are within the buffer? Think back to the geometric predicates in Theory 4: which predicate do you need? Select the buildings with *Select by Location*.
	- Use *Basic Statistics for Fields* (*Processing Toolbox*) on the selected buildings to get the total number of residents. Which field holds the number of residents? Look it up in the [Appendix](#appendix-capital_region_people-fields). The total is the `SUM` in the results.

3. **Repeat for all stations.** Make a 1 km buffer around **all** Ring Rail Line stations and count the residents again. Keep this buffer: you will need it in [section 1.4](#14-finding-a-location-for-a-new-airport-hotel--congress-center).

> [!TIP]
> Temporary layers (with the ![](../Assets/QGIS_docs/mIndicatorMemory.png) icon) disappear when you close QGIS. Save the buffers you want to keep as files, with clear names, in your exercise folder.

The Ring Rail Line is likely to make the nearby areas more attractive for housing. This also raises the question of the noise caused by aircraft around Helsinki-Vantaa Airport. Thanks to new technology, the aircraft noise levels have slightly dropped in recent years.

4. **Count the residents in the noise zones.** Find out approximately how many people live:

	- in or above the **50 dB** zone in **2006**, and
	- in or above the **55 dB** zone in **2010**.

This time you don't need a buffer: the noise zones already exist as polygons in `Aircraft_noise2006` and `Aircraft_noise2010`.

> [!TIP]
> Select the right noise zones in the attribute table first, and then use *Selected features only* in *Select by Location*.

---

### 1.4 Finding a location for a new airport hotel & congress center

You work in a team that has to find an optimal location for a new **Airport Hotel & Congress Center** in the Helsinki-Vantaa Airport area, based on accessibility. Your task is to follow the requirements below and make a map of the possible location(s), to be shown at the company meeting.

| **The requirements are as follows** |
|:---|
| The Hotel & Congress Center has to be located within a maximum **distance of 2 kilometres from the airport area** (but not inside the airport area itself). |
| The Hotel & Congress Center has to be easily accessible, so it must be located **within a radius of 1 kilometre from Ring Rail Line stations**. |
| It has to be **within a radius of 500 metres from the road network**. |
| The Hotel & Congress Center has to be **outside the ≥ 55 dB noise zones** caused by the airport traffic. |
| The Hotel & Congress Center **cannot be built on already built-up areas**. |
| The Hotel & Congress Center requires **at least 5000 m² of free building space**. |

> [!TIP]
> Write the requirements down on a piece of paper (or a note on your computer) and cross them off as you go. It is easy to lose track in a multi-step analysis.

This sounds complicated, but you can do it step by step: first find the areas that are **close enough** to everything (buffers and overlap), then remove the areas that are **not allowed**, and finally remove the areas that are **too small**.

1. **Make the buffers.** You need one buffer for each distance requirement:

	- 2 km around the airport area (`Hki_Vnt_Airport_Area`). In the *Buffer* tool, you can switch the distance unit to kilometres if you want.
	- 1 km around all Ring Rail Line stations: you already made this in [section 1.3](#13-who-lives-near-the-new-stations), so reuse it.
	- 500 m around the roads (`Vantaa_Roads_Euref`).

> [!TIP]
> The roads layer has thousands of features, so its buffer has thousands of overlapping polygons. Tick *Dissolve result* in the *Buffer* tool to merge them into one polygon: this makes the next steps much faster. Dissolve removes the boundaries between overlapping or adjacent polygons.

![The dissolved 500 m buffer around the roads](../Assets/4_Exercise/step3_roads_buffer.png)
*Your road buffer could look something like this, depending on the order and symbology of your layers.*

2. **Find where the buffers overlap.** The hotel must be close to the airport **and** to a station **and** to a road, so you are looking for the areas where all three buffers overlap. Look back at the overlay operations in Theory 4: which operation keeps only the areas that are common to all inputs? Find the matching tool in the *Processing Toolbox* and run it.

> [!TIP]
> Most overlay tools combine two layers at a time, so you would run the tool twice: first with two buffers, then with that result and the third buffer. Many of them also have a *(multiple)* version, which takes all the overlay layers in one run.

![The overlapping area of the three buffers](../Assets/4_Exercise/intersection.png)
*Your result could look something like this.*

3. **Remove the areas that are not allowed.** Go back to the requirements: which areas can the hotel **not** be built on? Remove all of them from your result with the *Difference* tool (called *Erase* in Theory 4). Use the **Difference (multiple)** tool to remove several layers in one run, instead of running *Difference* again for each layer.

> [!IMPORTANT]
> - *Difference (multiple)* uses all features of each overlay layer. If you only want some features of a layer (for example only certain noise zones), save those as their own layer first.
> - The roads are lines, which have no area, so they can't remove anything. If you don't want the hotel on top of a road, make a narrow buffer around the roads, about the width of a road, and use that.

<!-- TODO (Rowan): which noise data should students use here, 2006, 2010 or both? The requirement does not say. -->

![The suitable areas after removing the areas that are not allowed](../Assets/4_Exercise/differences.png)
*Your result could look something like this.*

4. **Separate the areas.** You should now have an idea of the areas that fit most of the requirements. The catch: if you use *Identify Features* or the attribute table, you will notice that areas that look separate are in fact one feature, split into pieces by the *Difference* tool (a **multipart** feature). We can't remove areas that are too small until each piece is its own feature. Find a tool that converts multipart features into single-part features, and run it.

5. **Remove the areas that are too small.** Keep only the areas with at least 5000 m² of free building space. Use the *Extract by Expression* tool with an expression for the area of each feature (you wrote expressions in Exercise 1).

---

### 1.5 Map outputs

Make your two final maps: the **Ring Rail Line** map from [section 1.2](#12-mapping-the-ring-rail-line), and a map of the **suitable areas for the new Airport Hotel & Congress Center** for the company meeting.

This time, **you decide which map elements each map needs**. Before you start each map, write down in one sentence what it is for and who will read it. Then, for every element (title, legend, scale bar, north arrow, basemap, labels, data sources, inset map, …), ask yourself: does it help this reader to understand this map? Think back to the map design guidelines in Exercises 1 to 3.

A few things to consider:

- Only include the layers that help to communicate the result. Which layers did you need for the analysis, but not for the map? Is it useful to show the requirements (such as stations, roads or noise zones) on the hotel map, so that the reader understands why these areas were chosen?
- Rename the layers so that a reader understands them, and check the legend for file names.
- Your name and the data sources belong on every map.

---

## 2 Check your maps before submitting

Look at each exported map as if you were seeing it for the first time, and as the reader you wrote down in section 1.5.

- [ ] Does the map do what you wrote it was for?
- [ ] Is every element on the map there for a reason, and is nothing missing that the reader needs?
- [ ] Can the reader tell the different categories apart (overground and underground, existing, new and planned stations, suitable areas)?
- [ ] Are all text and labels readable, and are your name and the data sources on the map?

## 3 Quiz

After submitting your maps, complete the **Exercise 4 quiz on Moodle**. It asks for the numbers of residents you calculated in section 1.3, and has multiple choice and open questions about [Theory 4](4_Theory.md) and about this exercise: buffers, overlay tools, collecting and preparing data, and the choices you made in your analysis and maps. Keep your QGIS project and your notes at hand.

## Appendix: Capital_region_people fields

The main fields of `Capital_region_people` (one point per building):

<!-- TODO (Rowan): please check these field descriptions against the metadata of the dataset. -->

| Field | Description |
|:--|:--|
| `KUNTA` | Municipality code (`049` Espoo, `091` Helsinki, `092` Vantaa, `235` Kauniainen) |
| `ASYHT` | Persons in total in the building |
| `MIEHET`, `NAISET` | Men, women |
| `RUOTS` | Swedish-speaking residents |
| `ULKOKANS` | Foreign citizens |
| `MUUNKIEL` | Residents with a native language other than Finnish or Swedish |
| `IKA0` … `IKA85YLI` | Residents by age (single years up to 24, then 5-year groups, `IKA85YLI` = 85 and over) |

# Well done! You have used buffers and overlays to answer real planning questions. Many location decisions start with an analysis just like this one.
