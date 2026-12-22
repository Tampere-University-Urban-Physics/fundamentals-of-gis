### Fundamentals of Geographic Information Systems (GIS)

# Exercise 3: Socio-spatial differentiation & social segregation

By Tuomas Väisänen, Sara Todorovic, Tatu Leppämäki & Markus Jylhä for USP-303 at the Helsinki University. 

*Updated by Rowan van der Kaaden*

> [!NOTE]
> **Use of AI:** This material was revised with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, add images, and draft the self-check and quiz questions. The course teacher reviewed and edited all changes and is responsible for the content.

## Overview & purpose
The theme for this exercise is socio-spatial differentiation & social segregation, for which we will be looking at the population of the Helsinki metropolitan area. One of the key components of the city is, as Shakespeare so eloquently put it in Coriolanus, “What is the city, but the people?”.

You will be using Statistics Finland’s Grid Database 2016, which describes the social structure of the population in 250 x 250 m grid cells. Our task is to study socio-spatial differentiation and **pinpoint the grid cells with a low level of education and a low income level**.

To do this, the data needs some clean-up, some fields need to be calculated, and the lowest quartiles for income and education have to be found. You will learn to use **conditional statements** in expressions. The results are once again visualized on maps.

## Objectives

By the end of this exercise, you will be able to:

- **Map the socio-economic structure** of the Helsinki metropolitan area and pinpoint the areas with the lowest level of education and income
- **Explain why grid data looks like a raster but is stored as vector data**, and what that means for how you process it
- **Clean up data** with missing values, and explain why this is needed
- **Calculate proportions** and **classify data into quantiles**
- **Use conditional statements** (`CASE WHEN … THEN … END`) to reclassify field values

## Data used

- Statistics Finland’s Grid Database 2016 (`Helsinki_MetReg_YKR_Grid_2016_crs3067.shp`)
	- Covers the Helsinki metropolitan area (Helsinki, Espoo, Vantaa and Kauniainen) in 250 x 250 m grid cells, in ETRS89 / TM35FIN(E,N) (EPSG:3067).
	- See: https://stat.fi/en/services/statistical-data-services/geographic-data/grid-database
	- The field names are in Finnish, but the data folder includes PDF files with the field names, explanations and longer descriptions in English, Finnish and Swedish (`rttk2016_tluettelo_en.pdf` lists all fields, `rttk2016_kuvaus_en.pdf` describes the data).
	- © Statistics Finland, Grid Database 2016, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

> [!NOTE]
> **Raster or vector?** The grid looks like a raster: a regular pattern of equally sized squares, like pixels in an image. But it is stored as a **vector** layer: every cell is a separate square **polygon** with its own row in the attribute table, holding more than 100 fields. A raster has one value per cell in each band and no attribute table. So even though it looks like a raster, you process this data with vector tools: selections, the field calculator and graduated symbology (see *Raster or vector?* in [Theory 3](3_Theory.md#raster-or-vector)).

## Completion

Complete the exercise and submit at least the following:

1. Maps of the outcome of the exercise

	- Use what you learned in Exercises 1 and 2 to decide yourself which map elements your maps need

2. The Exercise 3 quiz on Moodle (see [section 3](#3-quiz))

Before you submit, check your maps with [section 2](#2-check-your-map-before-submitting).

## 1 Exercise phases

### 1.1 Getting familiar with the data

1. **Download the data.** Download `3_Exercise_data.zip` from the [Github repository](https://github.com/Tampere-University-Urban-Physics/fundamentals-of-gis/tree/master/Data), save it in a folder for this exercise, and extract the contents from the zip. Add `Helsinki_MetReg_YKR_Grid_2016_crs3067.shp` to a new QGIS project.

2. **Decipher the fields.** Open the attribute table ![](../Assets/QGIS_docs/mActionOpenTable.png) and use the PDF files to find out what the fields mean. The fields are grouped in themes, recognizable by their prefix (for example `he_` for inhabitants, `ko_` for education, `hr_` for income). The first field of each theme holds the total for that theme in the grid cell. In this exercise we use:

| Theme | Field | Meaning |
|--|--|--|
| Education (`ko_`) | `ko_perus` | Inhabitants with no qualification after basic-level studies |
| | `ko_ika18y` | Total: inhabitants aged 18 or over |
| Income (`hr_`) | `hr_pi_tul` | Inhabitants belonging to the lowest income category |
| | `hr_tuy` | Total: inhabitants aged 18 or over |

> [!NOTE]
> `ko_ika18y` and `hr_tuy` contain the same values. For clarity, use the total with the same prefix as the field you compare it to.

3. **Add a background map.** A background map helps the reader to recognise the area. Add your grid layer **first**, so that the project uses its CRS (EPSG:3067); the background map is then reprojected to fit automatically. You have several options:

	- **OpenStreetMap**: in the Browser panel, double-click *OpenStreetMap* under *XYZ Tiles*.
	- **Other XYZ tiles**, like the *Google Satellite* imagery from Exercise 2: right-click *XYZ Tiles* > *New Connection*, give it a name and paste the URL of the tile service. For example, a light grey map that works well under colourful data: `https://basemaps.cartocdn.com/light_all/{z}/{x}/{y}.png` (CARTO Positron, © OpenStreetMap contributors © CARTO).
	- **QuickMapServices (QMS)**, the plugin you installed in Exercise 1, has many more background maps. Open the *Search QMS* panel with its icon (it opens below your toolbox), search for a map and press *Add*.

![The Search QMS button](../Assets/3_Exercise/3_Exercise_QMS_1.png)

![The Search QMS panel with some background maps](../Assets/3_Exercise/3_Exercise_QMS_2.png)

> [!NOTE]
> Background maps are online services: they can be slow, limited to certain scales, or disappear. Some services in QMS no longer work. If a map stays empty, try another one. Remember to credit the background map on your final map.

> [!TIP]
> Which background map suits a map of education and income levels? A busy satellite image competes with your data, while a light grey map lets it stand out.

---

### 1.2 Cleaning up the data

1. **Find the problem.** As you browsed the attribute table, you might have noticed that **some fields have the value `-1`**. This does not mean that −1 people live in the cell: `-1` is a placeholder for "no data". When fewer than 10 adults live in a grid cell, Statistics Finland hides the values, because with so few people it would be easy to find out the education or income of individual people (data privacy protection). In our fields, the cells with 1 to 9 adults have `-1` in `ko_perus` and `hr_pi_tul`.

2. **Why clean up?** QGIS does not know that `-1` means "no data": it treats it as a number. If we leave these cells in, `-1` ends up in our calculations: `-1 / 5 * 100` gives a proportion of −20 %, which is impossible. These false values also shift the class boundaries we calculate in section 1.4, so **every** cell could end up in the wrong class. There is a second problem: cells where nobody aged 18 or over lives have `0` in `ko_ika18y`, and **dividing by zero** is not possible. So for each analysis, we only want the cells that have a real value (`0` or more) **and** at least one adult living there. See *Data preparation* in [Theory 3](3_Theory.md#data-preparation) for more background.

3. **Select the valid cells for education.** We do two separate analyses, one for education and one for income, and each one only needs its own two fields. So we clean up the data separately for each analysis. Use *Select by Expression* ![](../Assets/QGIS_docs/mIconExpressionSelect.png) on the grid layer (see Exercise 1, step 2.1 if you don't remember how). For education, the expression is:

	```
	"ko_ika18y" > 0 AND "ko_perus" >= 0
	```

4. **Extract the selection into a new layer.** Right-click the grid layer > *Export* > *Save Selected Features As…* and save the selected cells as a new shapefile with an informative name (for example `grid_education.shp`) in your exercise folder. This way the original data stays untouched, and the new layer only contains cells with valid education data.

5. **Do the same for income.** Write the expression for the income fields (`hr_tuy` and `hr_pi_tul`) yourself, and extract the selected cells into a second new layer, for example `grid_income.shp`.

> [!TIP]
> If an expression confuses you, read it aloud: “Select the features where `ko_ika18y` is greater than 0 AND `ko_perus` is greater than or equal to 0.”

6. **Optional: keep the "no data" cells.** The cells you did **not** select are the ones without data. Do you want to show them in your final map? *Invert Feature Selection* ![](../Assets/QGIS_docs/mActionInvertSelection.png) selects them, and you can save them as a separate layer (right-click > *Export* > *Save Selected Features As…*).

---

### 1.3 Calculating the proportions

A count like "40 people without further education" means little on its own: 40 out of 50 adults is a lot, 40 out of 2000 is not. So we calculate **proportions**: the percentage of adults in each grid cell with only basic-level education or with a low income.

1. **Calculate the education proportion.** In your education layer, open the *Field Calculator* ![](../Assets/QGIS_docs/mActionCalculateField.png) and create a new field:

	- *Output field name*: for example `educa_perc` (a shapefile allows only 10 characters and no spaces in field names)
	- *Output field type*: *Decimal number (real)*, with a *Precision* of at least 2
	- *Expression*: the number we study divided by the total of its theme, times 100 to get a percentage:

	```
	("ko_perus" / "ko_ika18y") * 100
	```

2. **Calculate the income proportion yourself** in your income layer (use the fields `hr_pi_tul` and `hr_tuy`), for example as `inc_perc`.

3. **Check the result.** Open the attribute tables and sort your new fields by clicking their headers. All values should be percentages between `0` and `100`. No value should be negative or empty.

---

### 1.4 Quantiles and reclassification

Our proportion fields are useful, but we want to know which cells are **among the lowest-educated and lowest-income in the region**. For that, we divide the cells into **quantiles**: classes that each contain the same number of cells. With four classes, the quantiles are called **quartiles**: each holds a quarter of the cells. See *Data classification* in [Theory 3](3_Theory.md#data-classification) for what quantiles are and how they compare to other classification methods.

1. **Find the class boundaries for education.** Open the education layer's *Properties* > *Symbology*, choose **Graduated**, and select your education proportion field as the *Value*. Set the *Mode* to **Equal Count (Quantile)**, set the number of *Classes* to `4` and press *Classify*. Write down the class boundaries: you will need them in the next step. For the education proportion they look something like this:

![The four quartile classes of the education proportion](../Assets/3_Exercise/3_Exercise_data_classification_edu.png)

2. **Find the class boundaries for income.** Do the same for the income proportion in your income layer and write down its boundaries too.

> [!TIP]
> You could also find these boundaries with a statistics application (Excel, LibreOffice Calc, SPSS…), but the *Graduated* symbology is the quickest way within QGIS.

3. **Decide on the class numbers.** We now store the quartiles as numbers in new fields, so that we can select and combine them. Use the same logic for every reclassification: **class 1** is the quartile with the **lowest** proportion, **class 4** the quartile with the **highest** proportion. For education, class 4 holds the cells with the highest share of inhabitants with only basic-level education.

4. **Reclassify the education proportion.** Open the *Field Calculator* of the education layer again and create a new field, for example `edu_quan`, of type *Whole number (integer)*. Use a **conditional statement** with your class boundaries. It checks each `WHEN` from top to bottom and gives the cell the value after `THEN` for the first condition that is true:

![The reclassification of the education proportion in the Field Calculator](../Assets/3_Exercise/3_Exercise_reclassification.png)

> [!NOTE]
> - Use a **dot** as the decimal separator (`13.64`), not a comma.
> - Read the expression aloud if you don't understand it: “When `educa_perc` is smaller than 13.64, then 1; when it is 13.64 or more and smaller than 20, then 2…”

5. **Reclassify the income proportion** in the same way, in the income layer, into a new field, for example `inc_quan`, with your income class boundaries.

6. **Check the result.** Sort the new fields in the attribute table. They should only contain the values `1`, `2`, `3` and `4`, and each class should hold roughly the same number of cells.

---

### 1.5 Finding the low-education & low-income areas

Each cell now has a class from 1 to 4 for education and for income, but in two different layers. Which cells belong to the highest quartile for the share of people with only basic-level education **and** for the share of people with a low income? To answer that, you first need both classes in one layer.

1. **Join the income classes to the education layer.** A **join** combines the attributes of two layers, using a field that both have in common. Both layers come from the same grid, so every cell has the same `id_nro` in both. Open the education layer's *Properties* > *Joins*, press ➕, and set:

	- *Join layer*: your income layer
	- *Join field* and *Target field*: `id_nro`
	- *Joined fields*: tick it and choose only your income class field (for example `inc_quan`)

	Open the attribute table of the education layer: the income classes are now next to the education classes. In this data, the cells without data are the same for both themes, so both layers contain the same cells and every cell should get an income class. With other data, cells that are missing from the join layer would get an empty (`NULL`) value.

<!-- TODO (Rowan): screenshot of the Add Vector Join dialog with grid_income as join layer, id_nro as join and target field, and only inc_quan ticked. Save as Assets/3_Exercise/QGIS_vector_join.png and add: ![Joining the income classes to the education layer](../Assets/3_Exercise/QGIS_vector_join.png) -->

2. **Select the cells** that are in class 4 for both themes with *Select by Expression*. You have written expressions like this in section 1.2: this time, write it yourself. Then save the selection as a new layer with an informative name in your exercise folder.

3. **Explore the result.** Where are these cells? Are they spread out or clustered in certain neighbourhoods? Compare them with the education and income quartiles on their own. Make notes: you need them in the quiz.

---

### 1.6 Map outputs

1. **Make your maps.** Think about which maps describe this analysis best, and what you want to communicate with them. You could for example make:

	- two maps with graduated symbology showing the quartiles, one for income and one for education
	- a map highlighting the grid cells that are in class 4 for both income and education, to show where social segregation may be an issue

2. **Decide how to show missing data.** Should your maps show the cells without data (the `-1` cells you left out)? Would they be valuable for the reader? Is the map accurate without them? How would you visualize them?

3. **Choose the map elements yourself.** In Exercises 1 and 2 you learned which elements a map can have and why. This time, decide for yourself which elements each map needs, based on what it shows and who will read it. For example: does a reader of these maps need to measure distances or find their way? Which sources do you need to credit?

> [!TIP]
> When you make several maps in one project, the map in each layout normally shows whatever is visible in the main window. To keep a layout showing the right layers, select the map in the layout and tick **Lock layers** in *Item Properties* once its layers are set.

4. **Reuse your layout.** Your maps share the same page size, title position, legend style and so on, so you don't need to start each layout from scratch:

	- **Duplicate a layout** within the same project: in the layout window, choose *Layout* > *Duplicate Layout…* and give the copy a new name. Then change only what is different, such as the layers, title and legend.
	- **Save a layout as a template** that you can reuse in other projects and exercises: choose *Layout* > *Save as Template…* and save the `.qpt` file in your course folder. To use it, open *Project* > *Layout Manager*, choose *Specific* under *New from Template*, select your `.qpt` file and press *Create…*.

<!-- TODO (Rowan): screenshot of the Layout Manager with "New from Template" > "Specific" and a .qpt file selected. Save as Assets/3_Exercise/QGIS_layout_manager_template.png and add: ![Creating a new layout from a template in the Layout Manager](../Assets/3_Exercise/QGIS_layout_manager_template.png) -->

> [!TIP]
> A template saves the layout itself (page, items, styles), not your layers. Make a template of the map layouts that you like: you can use it as a starting point for the maps in the next exercises.

---

### Optional: Refining the analysis 

The analysis above is quite coarse: education and income alone don't tell the whole story. You can refine it with these fields:

| Theme | Field | Meaning |
|--|--|--|
| Household life (`te_`) | `te_vuok_as` | Households living in rental dwellings |
| | `te_taly` | Total: households |
| Main type of activity (`pt_`) | `pt_tyott` | Unemployed |
| | `pt_tyovy` | Total: labour force |

1. **Start again from the original grid data**, not from the layers you made above. This way you work with an untampered dataset, and you don't lose the work you did for education and income if something goes wrong.

> [!NOTE]
> The totals for education and income are the inhabitants aged 18 or over (why do you think that is?), but the totals for these themes are different: the number of households and the labour force. Check how `-1` is used in these fields before you clean them up.

2. **Extract the valid cells for each theme into new layers, calculate the proportions and reclassify them into quartiles**, like you did above.

3. **Join the new classes to your earlier layer** with the shared `id_nro` field, like you did in section 1.5. You only need to join the reclassified fields for rental dwellings and unemployment.

4. **Make a map of the results.** How do the refined results differ from the coarser ones? Are they enough to delineate segregated areas? Would you need additional data, and what data?

---

## 2 Check your map before submitting

Look at each exported map as if you were seeing it for the first time.

- [ ] Can a reader tell what each map shows and where it is, without reading this exercise?
- [ ] Do the classes and colours match the story you want to tell, and is it clear how cells without data are shown?
- [ ] Did you choose the map elements on purpose, and is nothing missing or unnecessary?
- [ ] Is all text readable, and is your name on the map?

## 3 Quiz

After submitting your maps, complete the **Exercise 3 quiz on Moodle**. It has multiple choice and open questions about [Theory 3](3_Theory.md) and about this exercise: grid data, cleaning up data, proportions, quantiles, conditional statements, joining layers, your results and the choices you made for your maps. Keep your QGIS project and your notes from section 1.5 at hand.

# Well done! You have mapped where social disadvantage concentrates in the Helsinki metropolitan area. What else would you want to know before calling an area segregated?
