### Fundamentals of Geographic Information Systems (GIS)

# Introduction to Geographic Information Systems (GIS) and QGIS

*By Rowan van der Kaaden. Updated by Jonathon Taylor and Aino Huujärvi*

> [!NOTE]
> **Use of AI:** This material was revised in 2026 with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, and add images. The course teacher reviewed and edited all changes and is responsible for the content.

## What is GIS and why do we use it?

GIS, which stands for Geographic Information Systems, is a technology for **capturing, storing, analysing, and presenting geographically referenced data**. It integrates various types of information, such as maps, aerial imagery, and tabular data, into a digital framework that allows users to **view, understand, and analyse spatial patterns and relationships**.

**What does *geographically referenced* mean?** Data is geographically referenced (or *georeferenced*) when each piece of information is linked to a location on the Earth's surface. Usually this location is stored as **coordinates** in a **coordinate reference system (CRS)**, for example latitude and longitude in degrees, or metres east and north in the Finnish national system ETRS-TM35FIN (`EPSG:3067`), which you will use in the exercises. Because GIS knows *where* every record is, it can draw the data on a map and combine it with other data about the same place. For example, a list of bus stops only becomes geographic data once every stop has coordinates:

| Stop name | Boardings per day | Latitude | Longitude |
|--|--|--|--|
| `Rautatieasema` | `5400` | `61.498` | `23.773` |
| `Keskustori` | `8100` | `61.498` | `23.761` |

*Example data (the boarding numbers are made up).*

Data can also be referenced **indirectly**, through an address, a postal code, or the name of a municipality. Such data has to be linked to coordinates (for example by geocoding or a join, see below) before you can map it. You will learn more about coordinate reference systems in Theory 2.

GIS is used in a wide range of fields and industries, such as:

<!-- TODO (Rowan): add pictures for the fields below (Rowan's review comment "Add pictures"). Suggestion: one small example map per field, preferably maps students make later in this course, or openly licensed images saved in Assets/1_CrashCourse_Theory/ with a credit to the original owner. -->

-  **Urban planning**: GIS helps in analysing land use patterns, transportation networks, and infrastructure planning. It enables urban planners to make informed decisions about zoning, growth management, and resource allocation. *In this course: Exercises 2 and 4.*
-  **Environmental management**: GIS assists in monitoring and managing natural resources, such as forests, water bodies, and wildlife habitats. It aids in environmental impact assessments, conservation planning, and disaster management. *In this course: Exercises 5 and 7.*
-  **Public health**: GIS is used to analyse disease outbreaks, track the spread of infectious diseases, and plan healthcare facilities and resources. It helps in understanding health disparities, identifying high-risk areas, and optimising public health interventions. *In this course: Exercise 6.*
-  **Emergency management**: GIS plays a crucial role in disaster preparedness, response, and recovery. It helps in identifying vulnerable areas, managing evacuation routes, and coordinating emergency services during natural disasters or other crises.
-  **Transportation and logistics**: GIS is used to optimise transportation routes, analyse traffic patterns, and plan efficient logistics networks. It assists in fleet management, supply chain optimisation, and location-based services. *In this course: Exercise 1.*
-  **Natural resource and energy management**: GIS is employed in assessing and managing natural resources like forests, water resources, minerals, and energy sources. It aids in land use planning, resource exploration, and the siting of energy production such as wind farms. *In this course: Exercises 8 and 9.*
-  **Business and marketing**: GIS helps businesses in market analysis, site selection, and customer profiling. It assists in identifying target markets, optimising sales territories, and visualising market trends.

These are just a few examples of the diverse applications of GIS. This course is not tailored to a specific field: it aims to give you a fundamental skillset in GIS that you can apply in many different fields.

## GIS workflow

PPDAC is a problem-solving framework commonly used in data analysis and decision-making. It stands for **Problem, Plan, Data, Analysis, and Conclusion**. This framework provides a systematic approach to tackle complex problems and make informed decisions based on data-driven analysis. While PPDAC is not specifically tied to Geographic Information Systems (GIS), it can be applied within a GIS context to enhance the problem-solving process.

![The PPDAC cycle: Problem, Plan, Data, Analysis, Conclusion](../Assets/1_CrashCourse_Theory/GIS_PPDAC_v2.drawio.png)

*Figure 1. The PPDAC cycle: Problem, Plan, Data, Analysis, Conclusion.*

By following the PPDAC framework, you can ensure a structured and systematic approach to problem-solving within the GIS domain. It helps in organising your thoughts, guiding your analysis, and ensuring that your conclusions are based on robust data analysis.

## Spatial data
Spatial data refers to **information that is associated with specific locations or geographic extents**. Vector and raster data are the two fundamental types of spatial data used in GIS to represent and analyse spatial information. The figure below shows the same landscape as vector data and as raster data.

![The same landscape shown in the real world, as vector data and as raster data](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_vector_vs_raster.png)

*Figure 2. The same landscape shown in the real world, as vector data and as raster data.*

### Vector data

**Vector data** represents real-world features within the GIS environment. A feature is anything you can see on the landscape. Imagine you are standing on top of a hill. Looking down, you can see houses, roads, trees, rivers, and so on. Each one of these things would be a **feature** when we represent it in a GIS application. Vector features have **attributes**, which consist of text or numerical information that **describes** the features[^1]: how many people live in a building, how tall a tree is, or what the speed limit on a road is.

![Left: a landscape seen from a hill, with attributes for a building, a tree, a road, a river and a lake. Right: the same features stored as points, lines and polygons](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_vector_data.png)

*Figure 3. Left: a landscape seen from a hill, with attributes for a building, a tree, a road, a river and a lake. Right: the same features stored as points, lines and polygons.*

There are three types of vector data, and the figure above contains all of them:

-  **Points** represent specific locations, such as a tree, a bus stop, or (on a map of a whole country) a city. A point is a single pair of coordinates.
-  **Lines** represent linear features, such as roads, rivers, or boundaries. A line is defined by a series of connected points (*vertices*).
-  **Polygons** represent enclosed areas, such as buildings, lakes, land parcels, or administrative areas. A polygon is defined by a series of connected vertices that form a closed shape.

The attributes of a vector layer are stored in its **attribute table**, with one row per feature and one column (*field*) per attribute. For the buildings in the figure above, it could look like this:

| `id` | `type` | `residents` | `floors` |
|--|--|--|--|
| `1` | `House` | `4` | `2` |
| `2` | `Apartment building` | `48` | `5` |

Because vector data is stored as coordinates, it does not lose resolution when you zoom in: the GIS software simply redraws the feature. Keep in mind that the data is only as accurate as the way it was collected: a building that was digitised from a blurry aerial photo will still be in the wrong place, however far you zoom in. Vector data represents an **object view** of the world: space is empty except where there is a feature.

### Raster data

**Raster data** represents the world as a **grid of cells** (also called *pixels*), like a sheet of graph paper laid over the landscape. Imagine you are standing on the same hill as in the last example. Rather than drawing separate features, you write down in every square of the grid what is there, for example the land cover (water, field, built-up area), or a measured value such as the elevation.

![Left: a land cover raster in which each cell holds one class. Middle: an elevation raster in which each cell holds a height value. Right: a zoom showing the values stored in the cells](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_raster_data.png)

*Figure 4. Left: a land cover raster in which each cell holds one class. Middle: an elevation raster in which each cell holds a height value. Right: a zoom showing the values stored in the cells.*

Key characteristics of raster data are:

-  **Grid**: the area is divided into a regular grid of cells, and each cell represents a specific square area on the ground.
-  **Cell value**: each cell holds **one value**. This can be a category (such as land cover class `2` = water) or a measurement (such as an elevation of `93` metres, a temperature, or the reflectance measured by a satellite).
-  **Resolution**: the size of the cells, for example 10 m × 10 m. A higher resolution means smaller cells and more detail, but also larger files. The resolution is fixed, so a raster becomes blocky (*pixelated*) when you zoom in further than its cell size.

Raster data is commonly used for data that changes gradually and continuously across space, such as satellite and aerial imagery, digital elevation models (DEMs), or climate data. It is well suited for analysing continuous phenomena, interpolating values, and terrain analysis. It is less suited for representing discrete features with sharp boundaries, like the buildings in the figure above, which lose their exact shape. Raster data typically represents a **field view** of the world, where every location has a value, even if that value is zero.

### Vector or raster?

In GIS, both vector and raster data have their own strengths and applications. Vector data is well-suited for representing discrete features and precise geometries, while raster data is ideal for representing continuous surfaces and performing spatial analysis based on cell values. GIS software allows for the integration, analysis, and visualisation of both types of data, so that you can explore and understand spatial information from different perspectives.

> [!TIP]
> Don't stress about understanding vector and raster data immediately: it will become easier once you have worked with the different types of data in the exercises!

> [!NOTE]
> Hungry for more? Further reading on vector and raster data in the QGIS documentation:
> - <https://docs.qgis.org/3.44/en/docs/gentle_gis_introduction/vector_data.html>
> - <https://docs.qgis.org/3.44/en/docs/gentle_gis_introduction/raster_data.html>

## GIS analysis types
The most common GIS analysis types vary depending on the specific application and industry. However, some widely used analysis types are listed below, each with a real-life example question and an illustration. The illustrations are simplified examples made for this course.

### 1. Spatial query and selection
A spatial query selects features based on their location or their spatial relationship with other features, such as *within*, *intersects*, or *touches*. Example: *A city wants to warn the owners of all buildings that lie inside the zone that can flood during a heavy storm. Which buildings are these?* You will select features and join layers by location in Exercise 1.

![Spatial query: buildings that intersect a flood risk zone are selected](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_1_spatial_query.png)

*Figure 5. Spatial query: buildings that intersect a flood risk zone are selected.*

### 2. Spatial overlay
Overlay analysis combines two or more layers into a new layer, for example by keeping only the areas where they overlap (*intersection*), merging them (*union*), or removing one from the other (*difference*). Example: *Which land is zoned for housing but is not part of a protected nature area?* You will use overlay analysis in Exercises 4 and 5.

![Overlay: a housing zone minus protected nature areas](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_2_overlay.png)

*Figure 6. Overlay: a housing zone minus protected nature areas.*

### 3. Buffer analysis
A buffer creates a zone of a set distance around features. Example: *How many homes are within 500 m walking distance of a tram stop, and who would benefit from a new stop?* Buffers are often combined with a spatial query or overlay. You will use buffers in Exercise 4.

![Buffer: homes within 500 m of a tram stop](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_3_buffer.png)

*Figure 7. Buffer: homes within 500 m of a tram stop.*

### 4. Network analysis
Network analysis models movement along a network, such as streets, railways, or pipes. It includes finding the shortest or fastest route, *service areas* (everything that can be reached within a certain time), and the closest facility. Example: *What is the fastest route for an ambulance from the hospital to an accident, and which areas can an ambulance reach within 10 minutes?*

![Network analysis: the fastest route avoids congested streets](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_4_network.png)

*Figure 8. Network analysis: the fastest route avoids congested streets.*

### 5. Spatial interpolation
Interpolation estimates values at locations where nothing was measured, based on the values measured at nearby locations. It turns point measurements into a continuous surface (a raster). Example: *A city has only a few air quality measuring stations. What is the air quality in the neighbourhoods between them?* You will interpolate air quality data in Exercise 7.

![Spatial interpolation: a continuous surface estimated from seven measuring stations](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_5_interpolation.png)

*Figure 9. Spatial interpolation: a continuous surface estimated from seven measuring stations.*

### 6. Hot spot analysis
Hot spot analysis uses statistics to find clusters of high values (*hot spots*) or low values (*cold spots*) that are unlikely to be the result of chance. Example: *Where do bicycle accidents cluster, so that the city knows which junctions to make safer first?*

![Hot spot analysis: grid cells with statistically significant clusters of bicycle accidents](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_6_hotspot.png)

*Figure 10. Hot spot analysis: grid cells with statistically significant clusters of bicycle accidents.*

### 7. Density analysis
Density analysis calculates how many features (or how much of a value) there are per unit of area, often as a smooth surface called a *heatmap*. Unlike hot spot analysis, it shows *where* things are concentrated, but does not test whether this concentration is statistically significant. Example: *Where are restaurants concentrated in the city?* or *What is the population density per district?* You will make a heatmap with Kernel Density Estimation in Exercise 6.

![Density analysis: a heatmap of restaurant locations](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_7_density.png)

*Figure 11. Density analysis: a heatmap of restaurant locations.*

### 8. Geocoding and geolocation
Geocoding converts addresses or place names into coordinates, so that they can be shown on a map; *reverse geocoding* converts coordinates into an address. Geolocation means determining where something is in the real world, for example the position of a phone from GPS, Wi-Fi, or mobile network signals. Example: *A health centre has a list of patient addresses. Geocoding turns them into points, so that it can map how far patients travel.*

![Geocoding: a list of addresses becomes points on a map](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_8_geocoding.png)

*Figure 12. Geocoding: a list of addresses becomes points on a map.*

### 9. Spatial regression
Spatial regression explores how variables are related across space, taking into account that things that are close to each other tend to be more alike (*spatial autocorrelation*). It can be used to explain spatial patterns or to predict values. Example: *How do housing prices relate to the distance to the city centre, and how much extra do people pay to live near a lake?*

![Spatial regression: housing price per square metre against distance to the city centre](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_9_regression.png)

*Figure 13. Spatial regression: housing price per square metre against distance to the city centre.*

### 10. Thematic mapping and cartography
Thematic mapping presents data and analysis results as informative maps, charts, and graphs, so that readers can see spatial patterns at a glance. A common example is a *choropleth map*, in which areas are coloured by a value. Example: *Show the population density of each district for a city council meeting.* You will make a choropleth map in Exercise 1, and a map at the end of every exercise.

![Thematic map: a choropleth map of population density by district](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_analysis_10_thematic_map.png)

*Figure 14. Thematic map: a choropleth map of population density by district.*

These are some common GIS analysis types, but the field of GIS offers a vast range of analysis techniques and tools that can be tailored to specific needs and applications.

## What is QGIS?
In short, QGIS is a GIS application that can be used for many kinds of GIS analyses. There are other GIS applications, the most common of which is ArcGIS Pro by Esri. We use QGIS in this course because it is **free and open-source**, which means it is accessible to everyone, in contrast to ArcGIS Pro, which is proprietary software that requires a paid licence.

So, you're going to need QGIS for this course! Please take a moment now to make sure you have it installed: <https://qgis.org/download/>

> [!TIP]
> We recommend installing the **Long Term Release (LTR)** version, since it should have the fewest errors. Alternatively, you can use the Latest Release, with the latest features, but also the latest errors :'). More information on installing QGIS: <https://qgis.org/resources/installation-guide/>

> [!IMPORTANT]
> The exercises in this course have been developed for the **English** language installation of QGIS.

You can find more information about using QGIS here: <https://qgis.org/resources/hub/>

## What is a good map?

There is no checklist that makes every map good. **A good map is a map that contains all the information its readers need to achieve the goal of the map, and nothing that distracts from it.** So before you start, ask yourself:

1. **What is the goal of the map?** What should the reader see, understand, or decide after looking at it?
2. **Who is the audience?** Experts, policy makers, or the general public? Do they know the area?
3. **What does the reader need to reach that goal?** Choose the map elements based on this.

The data itself always needs clear symbology that represents it correctly (more about this below). Whether you need the other map elements depends on the goal and the audience:

| Map element | When is it needed? | Example |
|--|--|--|
| **Title** or caption | Almost always, so the reader knows what the map shows. In a report, a figure caption can take its place. | "Population density in Tampere, 2025" |
| **Legend** | When the symbols or colours are not self-explanatory. | A choropleth map needs a legend; a map with one labelled point may not. |
| **Scale bar** | When the reader needs to judge distances or sizes. On world maps, the scale varies across the map, so a single scale bar can be misleading. | An accessibility map showing walking distances. |
| **North arrow** | When the orientation is not obvious, for example when the map is rotated or used for navigating in the field. Often left out of maps of well-known areas where north is up. | A hiking map; usually not a map of Finland. |
| **Data sources and credits** | Always. Many data licences require it, and it lets readers judge the data. | "Data: © OpenStreetMap contributors" |
| **Coordinate reference system** | When readers might measure from the map or combine it with other data, for example in a scientific report. | "ETRS-TM35FIN (`EPSG:3067`)" |
| **Inset (locator) map** | When the readers may not know where the area is. | A map of a Tampere neighbourhood for an international audience. |

It is important to keep in mind that **maps are images that are inherently selective and result from choices made by a cartographer**. There is no such thing as an "objective map". In reality, maps always emphasise some elements while ignoring others (or pushing them into the "background"), and there's power involved. The fact that maps are images also means that a map is often accompanied by a caption that tells readers what they are expected to see on the map. Making good captions is a skill in itself, as captions influence the way in which people interpret maps (as well as the reality the maps attempt to depict).

Another important thing to keep in mind is to **make your maps accessible to all readers, including those who have some form of colour blindness**. This is relatively simple, since QGIS has a built-in tool to simulate a few types of colour blindness, under *View* > *Preview Mode*:

![QGIS preview mode simulating colour blindness](../Assets/1_CrashCourse_Theory/1_CrashCourse_theory_QGIS_color_blindness.png)

*Figure 15. QGIS preview mode simulating colour blindness.*

> [!TIP]
> You can get colour advice for your maps from ColorBrewer: <https://colorbrewer2.org/>

### A bad map and a better map

Below is an example of a (purposely made) bad map of air pollution across Great Britain. Have a look and try to list all the things that you think are bad about it.

![A purposely bad map of air pollution in Great Britain](../Assets/2_Theory/bad_map.png)

*Figure 16. A purposely bad map of air pollution in Great Britain.*

There's a lot going on there, and just by looking at it you may instinctively feel that it doesn't quite make sense. How many of these things did you notice?
- It does not look good. Not at all.
- Where did the data come from? There should be some kind of acknowledgement of it somewhere...
- The legend title doesn't make sense. This is in fact a map of fine particulate matter (particles with a diameter of 2.5 µm or less, known as PM2.5), but from the title you would not get that. There aren't even units.
- The numbers in the legend have a huge number of significant figures. No measurement device on Earth can measure a value this precisely. Do viewers really need this kind of precision anyway?
- In addition to being ugly, the colours don't make sense. We have (kind of) established that this is a map of air pollution concentrations, but the colours are random and don't show any kind of sequence from low to high concentrations.
- Why is the outline red?!
- There is no scale bar or north arrow. For a map of a whole country for a general audience, you could argue about the north arrow, but some indication of scale helps readers who don't know Great Britain.

We can do better than this. We can choose colours that are appropriate for the data, whether it is **sequential** (like our air pollution data), **diverging** (values above and below a central value or midpoint), or **qualitative** (like categories). We can also choose an appropriate number of classes, so that there are not too many different categories. Again, ColorBrewer (<https://colorbrewer2.org/>) is a really useful reference for finding good colours for the type of data you want to show. Visit ColorBrewer and play with the different sequential, diverging, and qualitative suggestions. Some show variations by changing the hue (particularly diverging or qualitative schemes), while sequential schemes also have options that only change the lightness of the colour.

Below is a (hopefully) improved version of our ugly map. Notice how the issues we identified have been corrected? Let's aim for good maps.

![An improved map of air pollution in Great Britain](../Assets/2_Theory/good_map.png)

*Figure 17. An improved map of air pollution in Great Britain.*


# Time to get your hands dirty! Move on to the [Crash Course exercise](1_Exercise.md) to get started with (Q)GIS

[^1]: <https://docs.qgis.org/3.44/en/docs/gentle_gis_introduction/vector_data.html>
