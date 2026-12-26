### Fundamentals of Geographic Information Systems (GIS)

# Exercise 5: Modelling optimal cultivation areas

<!-- TODO (Rowan): add the original authors of this exercise here, in the same style as the other exercises, e.g. "By ... for ... at the ... University." -->

*Updated by Rowan van der Kaaden* 

> [!NOTE]
> **Use of AI:** This material was revised with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, add images, and draft the self-check and quiz questions. The course teacher reviewed and edited all changes and is responsible for the content.

## Overview & purpose
In this exercise you will work with **raster data** and use it to answer a practical question: **which parts of the study area are best suited for cultivation?** You will combine three factors: soil type, slope and distance to water bodies.

A suitability analysis like this shows where conditions for crops, irrigation and drainage are favourable, and where land is prone to erosion or too close to water. Farmers, land use planners and policymakers use this kind of analysis to decide where to prioritise agriculture, choose suitable crops, use water efficiently and manage land sustainably.

## Objectives

The study area is Muurla, a district of Salo, a city between Turku and Helsinki. By the end of this exercise, you will be able to:

- **Use a digital elevation model (DEM)**: clip it to a study area and derive a hillshade and slope from it
- **Convert vector data to raster** and choose which attribute the raster cells get
- **Reclassify rasters** into classes that fit the question you are asking
- **Combine rasters in an overlay analysis** with the *Raster calculator*, using weights for factors of different importance
- **Visualise raster data** in a map collection, with a symbology that fits the data

## Data used

- Elevation model 10 m, National Land Survey of Finland (NLS), downloaded from [PaITuli](https://paituli.csc.fi/download.html) (CSC)
	- © National Land Survey of Finland, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Soil types (`Muurla_soil.shp`) and water bodies (`Bodies_of_Water.shp`) of the study area
	<!-- TODO (Rowan): confirm the source. The fields (TUNNUS, PINTA, POHJA) suggest the Geological Survey of Finland (GTK) superficial deposits map 1:20 000; if so, add "© Geological Survey of Finland (GTK), CC BY 4.0". -->
- Study area frame (`Muurla_Frame.shp`)

## Completion

Complete the exercise and submit at least the following:

1. A collection of maps showing the criteria and the final suitability (see [section 1.6](#16-map-output))

	- Use what you learned in the previous exercises to choose the map elements and improve your maps

2. The Exercise 5 quiz on Moodle (see [section 3](#3-quiz))

Before you submit, check your maps with [section 2](#2-check-your-map-before-submitting).

## 1 Exercise phases

This exercise focuses on raster data and raster analysis. You have already gotten used to working with vector data. Even though the world of raster might feel slightly complicated at first, it is just as simple once you get accustomed to it.

### 1.1 Getting to know the digital elevation model

![A digital elevation model (left) and a hillshade made from it, with the water bodies on top (right)](../Assets/5_Exercise/5_Exercise_DEM_hillshade.drawio.png)

1. **Download the data.** Download `5_Exercise_data.zip` from the [Github repository](https://github.com/Tampere-University-Urban-Physics/fundamentals-of-gis/tree/master/Data), save it in a folder for this exercise, and extract the contents from the zip. 

2. **Download the DEM.** The digital elevation model (DEM) is not in the zip: download it from PaITuli.
	- Open https://paituli.csc.fi/download.html and select:
		- *Producer*: National Land Survey of Finland
		- *Data*: Elevation model
		- *Scale*: 10 m x 10 m
	- Type `L3343` in the search bar. You might have to change the mode from *Move* to *Select map sheets*.
	- Download it as a zip file. Think about where to save it.

3. **Add and clip the DEM.** Add the DEM to QGIS (what type of data is this, and how do you add it?). The DEM is a large raster and rather heavy to process, so clip it to our study area, `Muurla_Frame` (remember clipping from the previous theory?).
	- Since we are clipping a raster, we need the *Clip raster by mask layer* tool. Open it from the **Processing Toolbox**.
	- Set the *Input layer* to your DEM and the *Mask layer* to `Muurla_Frame`, and press *Run*.
	- Make the result permanent: right-click the layer and choose *Export* > *Save as...*. Temporary raster layers don't have the *Make permanent* option. You can then remove the temporary layer, and remove or hide the original full-size DEM.

![The icons next to a layer name show that a layer is temporary, or that it has no CRS](../Assets/5_Exercise/5_Exercise_icons_diagram.drawio.png)

> [!TIP]
> This exercise creates many layers. Give your files and layers informative names and save them in your exercise folder, so that you can still tell them apart at the end. For example, `HS_Muurla_def` for a hillshade of Muurla with default settings and `HS_Muurla_Az180` for one with an azimuth of 180°.

4. **Make a hillshade.** A DEM can be used to create a hillshade: a relief that gives the surface a 3D effect. Hillshades are mostly used in visualisation.
	- Open the *Hillshade* tool and use your clipped DEM as the *Elevation layer*.
	- Try out the default settings first. Then change the *Azimuth* and *Vertical angle*: these set from which direction and angle the light hits the ground.
	- Keep the hillshade you think looks best, make it permanent, and remove your test layers.

5. **Calculate the slope.** A DEM can also tell you how steep the surface is. Open the *Slope* tool and use your clipped DEM, with the default settings.

	What are the **maximum** and the **mean** slope of the study area? Note them down, you will need them in the quiz.

> [!TIP]
> The *Layer Properties* of a raster contain information about the layer, including statistics. The *Raster layer statistics* tool in the **Processing Toolbox** also calculates them.

---

### 1.2 Converting vector data to raster

It is common in GIS that data has to be converted from one type to another, because some analyses only work with a certain data type. For the raster overlay analysis later in this exercise, the soil layer `Muurla_soil.shp` has to be a raster too.

1. **Explore the soil attributes.** Open the attribute table of `Muurla_soil`. A raster cell can hold only one value, so you have to choose which field the raster gets. The soil types are stored as codes (explained in [section 1.4](#14-ranking-the-suitable-areas)) in two fields with Finnish names: `PINTA` (surface) and `POHJA` (bottom, base). Which of the two describes the soil that crops grow in?

2. **Rasterize the soil.** Open the *Rasterize (Vector to Raster)* tool.
	- Use `Muurla_soil` as the input, and the field you chose in step 1 as the *Field to use for a burn-in value*.
	- Set the *Output raster size units* to *Georeferenced units*, and the resolution to the same as the resolution of the DEM. What is the resolution of the DEM?
	- Run the tool and make the result permanent.

![The soil layer as vector polygons (left) and as a raster (right)](../Assets/5_Exercise/5_Exercise_vector_to_raster.drawio.png)

---

### 1.3 Defining the unsuitable areas

Southwest Finland is sometimes called the bread-basket of Finland, because of its plentiful fields and agricultural productivity. Your task is to classify Muurla based on its suitability for cultivation, with these criteria:

- Good or moderate soil
- Slope < 15°
- A minimum distance of 10 m from bodies of water
- The soil is twice as important as the slope

You already clipped the DEM, calculated the slope and converted the soil to raster, so some steps are done. The flow chart below shows all steps of the analysis.

```mermaid
flowchart LR
    soil(["Muurla_soil"]) --> soilr["Soil raster<br/>(1.2)"] --> soilrank["Soil rank 0-3<br/>(1.4)"]
    dem(["DEM"]) --> clip["Clipped DEM<br/>(1.1)"] --> slope["Slope<br/>(1.1)"]
    clip -.-> hs["Hillshade (1.1)<br/>for the maps only"]
    slope --> slrank["Slope rank 0-3<br/>(1.4)"]
    slope --> bad["Bad slopes 0/1<br/>(1.3)"]
    water(["Bodies_of_Water"]) --> buf["10 m water buffer<br/>(1.3)"] --> bufr["Water buffer raster<br/>(1.3)"] --> wrec["Water buffer 0<br/>(1.3)"]
    bad --> unsuit["Unsuitable areas<br/>merged and clipped (1.3)"]
    wrec --> unsuit
    unsuit --> calc["Raster calculator (1.5)"]
    slrank --> calc
    soilrank --> calc
    calc --> final["Final rank 0-3<br/>(1.5)"]

    classDef input fill:#dae8fc,stroke:#6c8ebf,color:#000
    classDef step fill:#ffffff,stroke:#6c8ebf,color:#000
    classDef unsuitable fill:#f8cecc,stroke:#b85450,color:#000
    classDef result fill:#d5e8d4,stroke:#82b366,color:#000
    class soil,dem,water input
    class soilr,clip,slope,hs,buf,bufr,step step
    class bad,wrec,unsuit unsuitable
    class soilrank,slrank,calc,final result
```

The water buffer and the bad slopes get the value `0`. In the last step, you **multiply** by this layer, so that every unsuitable cell ends up as `0`, whatever its soil or slope.

1. **Buffer the water.** Make a 10-metre buffer around `Bodies_of_Water`, without dissolving (see Exercise 4).

2. **Rasterize the buffer.** Convert the buffer to a raster with the same tool and settings as in [section 1.2](#12-converting-vector-data-to-raster). Use `PINTA` as the field: in this layer it is `3` (water) everywhere.

3. **Reclassify the water buffer.** Here, reclassifying means that the water buffer cells get the value `0`: not suitable for cultivation.
	- Open the *Reclassify by table* tool and use the water buffer raster as the input.
	- Fill in the *Reclassification table* as in the picture below. Run the tool and save the output.

![The reclassification table for the water buffer: values from 0 to 3 become 0](../Assets/5_Exercise/5_Exercise_water_reclassification.png)

4. **Find the bad slopes.** Use *Reclassify by table* again, now with the slope raster as the input. Give slopes under 15° the value `1` and slopes of 15° or more the value `0`. What do you think the values `1` and `0` mean in this analysis?

> [!IMPORTANT]
> By default, a class in *Reclassify by table* includes its maximum but not its minimum (*Range boundaries*: `min < value <= max`). A completely flat cell, with a slope of exactly `0`, then falls in no class and keeps its value `0`: it would become unsuitable! Under *Advanced parameters*, set *Range boundaries* to `min <= value < max`, so that `0` up to (but not including) `15` becomes `1`. Use a maximum for the steep class that is higher than the maximum slope you found in step 1.1.5.

> [!TIP]
> Put the layers you make for the unsuitable areas in a **group** in the Layers panel (right-click in the Layers panel > *Add Group*, then drag the layers in). This keeps your Layers panel tidy, and you can switch all of them on or off at once. Make groups for the suitable areas and the final result too.

5. **Combine the unsuitable areas.** Open the *Merge* tool (**Processing Toolbox** > *GDAL* > *Raster miscellaneous* > *Merge*).
	- Select the reclassified water buffer and the bad slopes as the input layers, and leave the rest on default.
	- The result has a border with the value `0` around it: *Merge* uses the combined extent of all inputs, and the water buffer reaches 10 m outside the study area. Clip the result to `Muurla_Frame` again (see step 1.1.3) and save it.

Compare your result with the picture below: water bodies, their buffers and steep slopes are `0` (black), the rest is `1` (white).

![The unsuitable areas: value 0 (black) is unsuitable](../Assets/5_Exercise/5_Exercise_unsuitable.png)

> [!TIP]
> If the water bodies are not `0` in your result, try changing the order of the input layers in *Merge*: where layers overlap, the last layer in the list ends up on top.

---

### 1.4 Ranking the suitable areas

Now that you have the unsuitable areas, rank the rest: the higher the rank, the better the land fits cultivation. You have used *Reclassify by table* three times now, so you can do these steps on your own.

1. **Rank the slopes.** Reclassify the slope raster with these classes. Think about which *Range boundaries* you need (see section 1.3).

| Slope | Slope rank |
|--|--|
| 0° up to 3° | `3` |
| 3° up to 7° | `2` |
| 7° up to 15° | `1` |
| 15° or more | `0` |

2. **Rank the soil.** Reclassify the soil raster from [section 1.2](#12-converting-vector-data-to-raster) with the soil ranks below. This time the classes are single values instead of ranges: which *Range boundaries* do you need so that, for example, the class from `17` to `17` contains the value `17`?

| Code | Soil type | Soil rank |
|--|--|--|
| `3` | Water | `0` |
| `4` | Ballast | `0` |
| `11` | Sphagnum peat | `1` |
| `12` | Coarse sand | `2` |
| `13` | Silt | `2` |
| `14` | Medium sand | `1` |
| `15` | Gravelly till | `0` |
| `16` | Sandy till | `1` |
| `17` | Clay | `3` |
| `18` | Fine sand | `3` |
| `19` | Rock | `0` |
| `21` | Sedge peat | `2` |
| `22` | Muddy silt | `2` |

> [!NOTE]
> For simplicity, we did not make an unsuitable soil layer, only the soil rank. Areas with rock, for example, get a low rank, but they are not completely unsuitable if they are on a suitable slope. This is fine for this exercise, but keep it in mind. As an optional task, add the unsuitable soils to the unsuitable areas and compare the results.

---

### 1.5 Combining into the final suitability

1. **Calculate the suitability.** Open the *Raster calculator* and use the expression below. Change the layer names to the names of your layers: the unsuitable areas from section 1.3, and the slope rank and soil rank from section 1.4.

	```
	"unsuitable_merged_clipped@1" * ((0.33 * "slope_ranking@1") + (0.66 * "soil_ranking_reclassified@1"))
	```

	- Why are the slope rank and the soil rank multiplied by `0.33` and `0.66`? And why is everything multiplied by the unsuitable areas?
	- Set the *Reference layer(s)* to your clipped DEM. Why do you think this is necessary?
	- Run the calculation and save the output.

2. **Classify the result.** The result has values from `0` to almost `3`. Reclassify it into four classes: `0` (unsuitable), and ranks `1`, `2` and `3` for the values above `0` up to `1`, above `1` up to `2`, and above `2` up to `3`.

3. **Check against reality.** You should now see the optimal cultivation areas. Add a basemap (*XYZ Tiles* or QuickMapServices) and compare: do your optimal areas match the real fields in the area? Where don't they, and why could that be?

---

### 1.6 Map output

For a suitability analysis, it is common to make a **map collection** that shows the criteria and the final result. Make maps of:

- the soil types
- the terrain (hillshade)
- the slopes, with the unsuitable gradients highlighted
- the water bodies (these can be combined with the terrain or the slopes)
- the final suitability (final rank)

Feel free to add other maps. Base maps are usually not used for this type of map.

Visualise the rasters as you think fits best. You can change the symbology of raster layers too: should a layer show **continuous values**, or **categories**? Which colours fit soil types, slopes or suitability? Searching for "suitability map cultivation" or "soil type map colours" can give you inspiration.

Decide yourself which map elements each map needs, and which elements the maps in your collection can share.

---

## 2 Check your map before submitting

There is no single correct map collection. Look at your exported maps as if you were seeing them for the first time.

- [ ] Can a reader tell what each map shows, and how the maps relate to each other?
- [ ] Does the symbology fit the data on each map?
- [ ] Can you explain why each map element is there?
- [ ] Is everything readable, credited and exported, with your name on it?

## 3 Quiz

After submitting your maps, complete the **Exercise 5 quiz on Moodle**. It has multiple choice and open questions about [Theory 5](5_Theory.md) and about this exercise: the DEM and its derivatives, raster conversion, reclassification, the overlay analysis and the choices you made for your maps. Keep your QGIS project and your notes from step 1.1.5 at hand: some questions ask about your own work.

# Well done! You have built your first raster suitability model. The same approach works for many other questions, from finding sites for solar panels to mapping flood risk.
