### Fundamentals of Geographic Information Systems (GIS)

# Theory 3: Socio-spatial differentiation and data processing

*By Rowan van der Kaaden*

> [!NOTE]
> **Use of AI:** This material was revised with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, and add images. The course teacher reviewed and edited all changes and is responsible for the content.

## Background information

### What is socio-spatial differentiation?

**Socio-spatial differentiation** is the **unequal distribution of social groups and resources across space**. Cities and regions are not the same everywhere: they consist of neighbourhoods, districts or zones that each have their own social, economic and cultural features. Areas can differ in, for example:

- income levels and employment opportunities
- educational attainment
- housing conditions
- access to amenities and services, such as health care, schools or green space
- ethnic or language composition

![Three maps of the same fictional city, showing the share of low-income residents, the share of residents with only basic education, and green space within walking distance. Each map shows a different pattern.](../Assets/3_Theory/3_Theory_socio-spatial_differentiation.png)

*Figure 1. One fictional city, three indicators. The city differs from area to area in many ways at once, and the patterns do not always overlap.*

### Spatial segregation

When social groups are not only different but also **live apart from each other**, we speak of **spatial segregation**. Certain groups may concentrate in specific areas because of historical, economic or cultural factors, while others may be excluded from certain spaces or resources. Segregation can lead to differences in quality of life, opportunities and social contacts between groups.

Segregation is a question of **where** people live, not of **how many** there are of each group. Figure 2 shows two cities with exactly the same population: in one city the groups are mixed, in the other they live in separate halves.

![Two grids of 100 households, both half group A and half group B. In the mixed city the two colours are scattered; in the segregated city each group fills one half.](../Assets/3_Theory/3_Theory_spatial_segregation.png)

*Figure 2. The same population with two different spatial patterns. Statistics for the whole city cannot tell these two cities apart: only a map can.*

Understanding socio-spatial differentiation helps to find areas with higher levels of deprivation or exclusion, and to design policies that make cities and regions more inclusive and equitable.

The photo series [*Unequal Scenes*](https://www.theguardian.com/cities/gallery/2016/jun/23/south-africa-divided-cities-apartheid-photographed-drone) by Johnny Miller shows what segregation can look like from above: drone photos of South African cities, where informal settlements and wealthy neighbourhoods lie side by side, often separated by only a road or a fence[^1].

![Drone photo of Kya Sands and Bloubosrand in Johannesburg: an informal settlement and a wealthy suburb separated by a single road.](https://i.guim.co.uk/img/media/2f4f21ad8cfc3328301f1f250c322dc60977e9fc/0_0_3984_2232/master/3984.jpg?width=1900&quality=85&auto=format&fit=max&s=8806dda696925420d60bc36b1a138263)

*Kya Sands/Bloubosrand, from Unequal Scenes: Segregation of urban spaces in South Africa by Johnny Miller. Photograph: Johnny Miller/Millefoto/Rex/Shutterstock*[^1]

<!-- This photo is a licensed Shutterstock image, so it is shown from The Guardian's server and not copied into this repository. -->

### How GIS helps

GIS is a powerful tool to analyse and understand socio-spatial differentiation. By **combining spatial data with social and demographic data**, GIS lets researchers and planners study the relationship between social groups and the places they live in. Step by step, this often goes as follows (Figure 3):

1. **Map the pattern.** Map a variable such as income, education or ethnic composition to see how it varies across the area, and where the concentrations are.
2. **Add other layers.** Add information such as public transport networks, health centres, schools or green space.
3. **Combine them to find the possible impact.** Overlay the layers to find, for example, the areas where many low-income residents live far from a health centre. These are the areas where inequality may affect people's daily lives the most, and where help is needed first.

![Three maps of a fictional city: first the share of low-income residents, then the distance to the nearest health centre, and finally the combination, which highlights the low-income areas more than 1 km from a health centre.](../Assets/3_Theory/3_Theory_pattern_to_impact.png)

*Figure 3. From a socio-spatial pattern to its possible impact, in three steps.*

With such analyses, researchers can study how neighbourhood characteristics relate to, for example, health, educational opportunities or crime rates. A well-known example comes from the United States: in the 1930s, the federal Home Owners' Loan Corporation (HOLC) graded neighbourhoods for mortgage lending, and neighbourhoods with many Black or immigrant residents were often given the lowest grade ("redlining"). Researchers overlaid these historical maps with satellite measurements of land surface temperature in 108 US cities. The neighbourhoods with the lowest grade are today on average about 2.6 °C hotter than those with the highest grade, mainly because they have less tree cover and more pavement[^2].

### Monitoring policies

GIS is also used to **monitor and evaluate policies** that aim to reduce socio-spatial differentiation. By mapping the same indicator for the same areas at different times, planners can see whether the situation in the target areas improves compared to the rest of the city (Figure 4).

![Two maps of a fictional city before and after a ten-year programme in a marked target area, and a line chart in which the share of low-income residents falls in the target area while it stays level in the whole city.](../Assets/3_Theory/3_Theory_policy_monitoring.png)

*Figure 4. Monitoring a policy: the same indicator mapped before and after a programme, and compared over time with the rest of the city.*

Two examples from Finland:

- **Positive discrimination funding in Helsinki.** The City of Helsinki gives extra funding to schools whose catchment areas have, for example, many adults with only basic education, low incomes, or many pupils who speak a language other than Finnish or Swedish at home. These indicators are calculated for the area around each school with spatial data, and a study by the VATT Institute for Economic Research used them to evaluate the effect of the funding on pupils' later education[^3].
- **Suburban regeneration in Helsinki.** The City of Helsinki focuses extra investment on a few suburban areas (Malmi, Malminkartano-Kannelmäki, Mellunkylä and Meri-Rastila). Mapping indicators such as income, education and unemployment over time shows whether the differences with the rest of the city become smaller.

<!-- TODO Rowan: add a link to the City of Helsinki page on suburban regeneration (kaupunkiuudistus) if you want students to read more. -->

A real example of a socio-spatial differentiation study with grid data is the segregation report of the Tampere City Region[^4], which mapped the lowest and highest levels of wellbeing in 250 x 250 m grid cells based on unemployment, median income and the proportion of highly educated people. Another example can be found here: http://hdl.handle.net/10138/301865

<!-- TODO Rowan: add the title and author of the study at hdl.handle.net/10138/301865 (Helda could not be checked from here). -->

## Spatial data sources

Before you can analyse anything, you need data. This section is about where spatial data comes from, the file formats it comes in, and how to judge whether it fits your analysis.

### Where does spatial data come from?

Spatial data is available from many sources. A lot of it is freely available as **open data**, but some is restricted, for example for commercial reasons, privacy or security. Common providers are national governmental institutions, cities and municipalities, universities and research institutes, crowd-sourced projects and even some companies. It is good to practise **open science** with GIS as well, and make your data and research as accessible as possible.

Examples of data sources are:

| Provider | Data | Note |
|--|--|--|
| City of Tampere | https://kartat.tampere.fi/oskari/?lang=en | Various datasets related to the city |
| Statistics Finland | https://stat.fi/en/services/statistical-data-services/geographic-data | Statistical data, including the Grid Database you use in Exercise 3 |
| National Land Survey of Finland | https://www.maanmittauslaitos.fi/en/maps-and-spatial-data | Topographic data, elevation, aerial images and more for Finland |
| Paituli | https://paituli.csc.fi/ | Collection of various Finnish data providers, mostly governmental institutes |
| Protected Planet | https://www.protectedplanet.net/ | Worldwide collection of protected areas |
| OpenStreetMap | https://www.openstreetmap.org/about | Community-maintained data |
| Natural Earth | https://www.naturalearthdata.com/ | Various international datasets |

<!-- TODO (Rowan): check that the City of Tampere link still works (could not be checked from here) and whether the National Land Survey row should stay. -->

### File formats

Spatial data comes in many file formats. QGIS can open almost all of them, but it helps to recognise the most common ones:

| Format | Extension | Type | Good to know |
|--|--|--|--|
| Shapefile | `.shp` (+ `.shx`, `.dbf`, `.prj`, ...) | Vector | Developed by Esri (the company behind ArcGIS), but openly documented and supported by almost all GIS software. One layer is spread over several files that must stay together. Has limits, for example field names of at most 10 characters and one geometry type per file. |
| GeoPackage | `.gpkg` | Vector and raster | Open standard (OGC) and the default format of QGIS. One file can hold many vector and raster layers, without the limits of the shapefile. |
| GeoJSON | `.geojson` | Vector | Text-based, common in web maps and web services. Normally in WGS84. |
| KML / KMZ | `.kml`, `.kmz` | Vector | Format of Google Earth, now also an open standard. KMZ is a zipped KML. |
| CSV | `.csv` | Table | A plain table. It can become a point layer if it has coordinate columns (for example `x` and `y`, or `lat` and `lon`). |
| GeoTIFF | `.tif`, `.tiff` | Raster | The most common raster format. A normal TIFF image with the location and CRS stored inside the file. |
| JPEG 2000 | `.jp2` | Raster | Compressed images, often used for aerial and satellite images. |
| NetCDF | `.nc` | Raster | Stores many layers (for example time steps or variables), common for climate and weather data. |

> [!NOTE]
> A normal picture, such as a `.png` or `.jpg` saved from a PDF, has no location information. GIS does not know where it belongs on the Earth, so it first needs to be **georeferenced** (see Theory 2 and Exercise 2).

### Downloading data or connecting to it online

You can download a dataset and save it on your own computer, as we do in the exercises. This is convenient, but it takes up space and the data does not get updated unless you download it again (and spatial data changes often). Sometimes saving the data on your own computer is not even allowed. That is why many providers also offer **web services**: QGIS connects to a server and gets the data from there every time you use it. The data then stays up to date, but you need a working internet connection, and the map can be slow or empty when the server has problems. Common types of web services are:

- **WMS (Web Map Service):** the server draws a map image of the area and scale you are looking at. You can view it, but not use the values behind it in analysis.
- **WMTS (Web Map Tile Service):** like WMS, but the map is cut into ready-made image tiles, which makes it faster. Background maps are often WMTS.
- **XYZ tiles:** a simple kind of tile service in which each tile is found by its zoom level (Z) and position (X, Y). OpenStreetMap and Google Satellite background maps are XYZ tiles; you used Google Satellite in Exercise 2.
- **WFS (Web Feature Service):** the server sends the actual vector features with their attributes. You can use them in analysis or save them as a file.
- **WCS (Web Coverage Service):** the server sends actual raster data with its values, for example elevation, that you can use in analysis.

In QGIS you can add these via *Layer* > *Data Source Manager*, or in the **Browser** panel.

### Be critical of your data

It is important to **be critical of the data you use!** Ask questions like:

- **Who** made this data, and why?
- How **accurate** is it?
- How **old** is it? Is it still up to date?
- Which **CRS** is it in?
- What does the **licence** allow, and how should I credit it?

> [!CAUTION]
> Be particularly careful when you combine data from different sources: they might differ in CRS, scale, units, accuracy, date or definitions. Making them fit together is part of **data preparation** (see below).

## Dataset

In the exercise of this theory section you do a socio-spatial differentiation analysis yourself. You will:

- use **Statistics Finland's Grid Database**: a grid of 250 x 250 m cells, each of which holds statistics about the people who live in it
- study the **level of education** and **income** in the Helsinki metropolitan area
- find the grid cells where both are low

You can find more information on the dataset here: https://stat.fi/en/services/statistical-data-services/geographic-data/grid-database. The data you need for the exercise is in the exercise data ZIP.

### Raster or vector?

In Theory 1 you learned that **raster data** is a grid of cells, where each cell holds a value and that value is shown as a colour. Digital images (JPEG, PNG, GIF…) are rasters too: each pixel stores a number, and its colour shows that number.

The Grid Database **looks** like a raster, but it is stored as **vector data**: every cell is a separate square **polygon** with its own row in the attribute table (Figure 5). A raster has one value per cell in each band, while each polygon of the Grid Database has more than 100 attributes. So even though it looks like a raster, you process it with **vector** tools: selections, expressions, the field calculator and graduated symbology.

![Left: a 4 x 4 raster with one number in each cell. Right: a 4 x 4 grid of numbered polygons with an attribute table that holds several fields per cell, including -1 values for a cell with fewer than 10 adults.](../Assets/3_Theory/3_Theory_raster_vs_vector_grid.png)

*Figure 5. A raster stores one value per cell; a vector grid stores a polygon for each cell with a whole row of attributes. The field names are from the Grid Database.*

> [!TIP]
> Whenever you start working with new data, ask yourself: What type of data is this, raster or vector? Do I need it to be raster or vector for my analysis? Which tools can process it?

## Data preparation

### Why?

Preparing the data is a regular step before any GIS analysis, and this exercise is no exception. In the Grid Database, some values are `-1`. There cannot be −1 people in an area: `-1` means **no data**. When fewer than 10 adults live in a grid cell, Statistics Finland hides the education and income values, because with so few people it would be easy to find out the education or income of individual people (data privacy protection).

What happens if you analyse the data without excluding these `-1` values? GIS software does not know that `-1` means "no data": it treats it as a normal number. In this exercise you divide the cells into classes based on their values, so the `-1` values would end up in the calculations and give wrong class boundaries.

There are also other reasons to prepare data:

![Six reasons to prepare data: data quality, data format and compatibility, data integration, data standardization, data aggregation or disaggregation, and data cleaning and filtering.](../Assets/3_Theory/3_Theory_data_preperation_reasons.drawio.png)

### How?

In this exercise, you use **expressions** to select the grid cells with valid data (the cells without `-1` in the fields you need) and calculate new fields only for those cells. These are the typical steps of data preparation for GIS analysis:

![Nine data preparation steps: data collection, data cleaning, coordinate system alignment, data format conversion, attribute table management, spatial join and integration, standardization, data filtering and selection, and data validation.](../Assets/3_Theory/3_Theory_data_preperation_methods.drawio.png)

You already did some of these in earlier exercises: for example, you did a **spatial join** in Exercise 1 and worked with **coordinate systems** in Exercise 2.

## Data classification

**Data classification** is **grouping data into classes based on common characteristics or values**. In GIS, it is mostly used to show the values of features on a map: instead of giving every value its own colour, you divide the values into a few classes and give each class a colour.

The classification method has a big effect on what a map shows. Figure 6 shows the same data, divided into four classes with the six classification modes of QGIS (*Graduated* symbology): the maps look very different.

![The same fictional city map divided into four classes with six classification methods, each with a histogram of the values and the class breaks.](../Assets/3_Theory/3_Theory_classification_methods_compared.png)

*Figure 6. The same data in four classes with the six classification modes of QGIS. Under each map, the histogram shows how many cells have each value, with the class breaks as dashed lines.*

| Mode in QGIS | How it divides the data | Good for | Example |
|---|---|---|---|
| **Equal Count (Quantile)** | Every class holds the **same number** of features. | Comparing features with each other, ranking; limits the effect of outliers. | The 25 % of grid cells with the lowest income (used in Exercise 3) |
| **Equal Interval** | The range from the lowest to the highest value is cut into classes of the **same width**. | Data that is spread evenly over the range; values that are easy to read. | Temperature classes of 5 °C |
| **Logarithmic Scale** | Class breaks grow by the same factor (e.g. 1, 10, 100, 1000). | Data with a very wide range, from very small to very large values. | Population of municipalities, from 100 to 600 000 |
| **Natural Breaks (Jenks)** | Breaks are placed where the values naturally **group together**: small differences within classes, large differences between them. | Showing the natural groups in the data. | Groups of similar neighbourhoods |
| **Pretty Breaks** | Breaks are rounded to "nice" numbers (multiples of 1, 2, 5, 10…). | Maps for a general audience: a legend that is easy to read. | 0–10 %, 10–20 %, 20–30 % |
| **Standard Deviation** | Breaks are based on how far the values are from the **mean**, in standard deviations. | Showing which features are above or below average, and by how much. | Areas with much higher income than average |

Choose a method based on the type of data, the question you want to answer, and who will read the map. In Exercise 3, you use **Equal Count (Quantile)** to find the grid cells with the lowest education and income levels.

> [!IMPORTANT]
> The classification method can change the story your map tells. Always check the histogram of your data, and say in the legend or text which method you used.

## Expressions

In GIS, an **expression** is a small formula that calculates, tests or changes something for each feature in a layer. You already used expressions in Exercise 1:

- to calculate the area of each small area in km²: `$area / 1000000`
- to select the small areas under 5 km²: `"Area_km2" < 5`
- to calculate the boardings per km²: `"Boardings_sum" / "Area_km2"`

Expressions are built from three kinds of building blocks:

- **Fields and variables**: the values that the expression works with. A **field** is a column of the attribute table, written in double quotes, such as `"Area_km2"`. A **variable** holds a value that QGIS provides, such as the name of the layer (`@layer_name`) or the number of the current row (`@row_number`).
- **Operators**: symbols that compare or combine values, for example `+ - * /` for calculations, `= < > <= >= <>` for comparisons, and `AND`, `OR`, `NOT` to combine conditions.
- **Functions**: ready-made operations with a name, followed by brackets. For example `$area` gives the area of a feature, `round("Area_km2", 1)` rounds a value to 1 decimal, and `upper("name")` writes a text in capitals.

Values that you type yourself are written as numbers (`5`, `13.64`) or, for text, in single quotes (`'Helsinki'`).

Expressions are used in many places in QGIS:

1. **Calculating new attributes** in the *Field Calculator*, for example the population density:
	```
	"population" / ($area / 1000000)
	```
2. **Selecting and filtering features** with *Select by Expression* or a layer filter, for example the grid cells where at least one adult lives and the education data is not hidden:
	```
	"ko_ika18y" > 0 AND "ko_perus" >= 0
	```
3. **Changing and combining data**, for example joining two text fields into one label:
	```
	"street" || ' ' || "house_number"
	```
4. **Labels and symbology**, for example showing a label only for large areas, or giving a feature a colour based on a calculation.

In Exercise 3 you use expressions to clean up the data, calculate proportions and reclassify the data into quantiles. The reclassification uses a **conditional statement**: it checks each `WHEN` from top to bottom and gives the feature the value after `THEN` for the first condition that is true. One of the expressions you will use is:

```
CASE
	WHEN "educa_perc" < 13.64 THEN 1
	WHEN "educa_perc" >= 13.64 AND "educa_perc" < 20 THEN 2
	WHEN "educa_perc" >= 20 AND "educa_perc" < 28.747 THEN 3
	WHEN "educa_perc" >= 28.747 THEN 4
END
```

> [!TIP]
> What do you think is the purpose of this expression? Try reading it aloud: "When `educa_perc` is smaller than 13.64, then 1; when it is 13.64 or more and smaller than 20, then 2…"

# Time to get your hands dirty! Move on to the [3rd exercise](3_Exercise.md) to apply this new knowledge

*Figures 1–6 were made for this course with synthetic (made-up) data.*

[^1]: Miller, J. (2016). *Unequal Scenes: Segregation of urban spaces in South Africa*. The Guardian. https://www.theguardian.com/cities/gallery/2016/jun/23/south-africa-divided-cities-apartheid-photographed-drone
[^2]: Hoffman, J. S., Shandas, V., & Pendleton, N. (2020). The effects of historical housing policies on resident exposure to intra-urban heat: A study of 108 US urban areas. *Climate, 8*(1), 12. https://doi.org/10.3390/cli8010012
[^3]: Silliman, M. (2017). VATT Working Papers 91. VATT Institute for Economic Research. Summary: https://vatt.fi/en/-/students-in-helsinki-benefit-from-positive-discrimination-funding, paper: https://ideas.repec.org/p/fer/wpaper/91.html
[^4]: Hynynen, K. (2020). _Raportti Tampereen kaupunkiseudun asuinalueiden eriytymiskehityksestä ja toimenpidesuositukset eriytymiskehityksen hillintään ja ennaltaehkäisyyn [Report of segregation of residential areas in the Tampere City Region and action proposals for the mitigation and prevention of segregation]_. Tampere City Region.
