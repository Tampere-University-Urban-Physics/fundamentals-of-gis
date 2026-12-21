### Fundamentals of Geographic Information Systems (GIS)

# Exercise 1: Crash Course

![Example map: public transit boardings per km² in the small areas of Helsinki](../Assets/1_CrashCourse_Exercise/1_Exercise_cover.png)

Based on work by Elias Willberg & Claudia Bergroth

Made by Tuomas Väisänen, Sakari Sarjakoski, Rami Ratvio, Sara Todorovic, Paula Riipi, Tatu Leppämäki, Emil Ehnström, Sanna Kujala & Markus Jylhä for USP-303 at the Helsinki University. 

*Modified by Rowan van der Kaaden*

## Introduction to QGIS

### The contents of this exercise in a nutshell:

**The aim of this exercise is to** get familiar with the QGIS software. The first exercises will introduce the QGIS graphical user interface (GUI) and its basic tools and features to create a foundation for the later exercises. After some basic introduction, you will create a **choropleth map** with the aim of showing the number of transit boardings in areas across Helsinki. A choropleth map is a type of map that uses colours to summarise the statistics within different spatial units. We recommend the excellent [Colorbrewer tool](https://colorbrewer2.org/) to help you choose palettes which match your data and the information you want to communicate.

**By the end of this exercise, you will:**

-   **Be familiar with QGIS’s user interface and basic functions**
-   **Have an idea of what kind of data types GIS can process**
-   **Be able to explore, calculate and select data in an attribute table**
-   **Be able to combine two layers with a spatial join**
-   **Be able to make a choropleth map and export it from a print layout**

> [!NOTE]
> If you have not yet downloaded QGIS, do so now from this link: <https://www.qgis.org/download/>


## The basics of QGIS

### Getting started with QGIS

**Launch QGIS** and the QGIS graphical user interface (GUI) opens (Figure 1).

![QGIS layout](../Assets/1_CrashCourse_Exercise/QGIS_layout.png)
 1. Toolbars
 2. Layers list / Browser panel
 3. Map canvas
 4. Processing toolbox panel (You might need to activate this)
 5. Locator bar
 6. Status bar

Start by setting the **default language** in QGIS to English (if it isn’t already) by navigating to the language settings: *Settings* \> *Options* \> *General* \> *User Interface Translation*. Tick the “*Override system locale*” box and choose English from the dropdown menu and close the window by pressing OK. For the change to take effect, restart the application.

The state of a working session in QGIS is called a **project**. Similarly, to a e.g., a workspace in ArcGIS, a project is considered the ensemble of layers, projections, table relations and other properties, such as symbols and styles, of a specific session. 

> [!IMPORTANT]
> Project files do **not** contain the geospatial data, they merely contain information on where the program will find it. If you move the data or change its name, you have to tell QGIS where to find it again. Therefore, it is a good idea to have a folder for this course, and save the geospatial data you will use in subfolders for each exercise. 

![Meme about saving your QGIS project](../Assets/1_CrashCourse_Exercise/QGIS_save_meme.jpg)

*Here are a few basic functions that are worth knowing before starting to play around with data and layers:*

![Save icon](../Assets/QGIS_docs/mActionFileSave.png) **Saving in QGIS**: You can save your project by clicking either the *save* ![](../Assets/QGIS_docs/mActionFileSave.png) or the *save as* icon. You can also use the keyboard shortcut *Ctrl + S* (or *Command + S*) or go to *Project* \> *Save*. The file format of a project file is \*.qgz. 

> [!WARNING]
> Remember to save your projects often to prevent work from being lost in case of a crash. Layers that you edit or create in QGIS are **not** saved when you save the project file: these need to be saved separately.

> [!TIP]
> Save each project and its accompanying data in their own folder to keep things organized! A common source of error is not extracting a zip folder, or saving in some temporary location.  

![](../Assets/QGIS_docs/mActionFileNew.png) ![](../Assets/QGIS_docs/mActionFileOpen.png) **Creating and opening a project in QGIS:** If you want to start a new project, you can click on the *New* icon ![](../Assets/QGIS_docs/mActionFileNew.png) with a blank page, or alternatively go to *Project* \> *New* or use the keyboard shortcut *Ctrl + N* (or Command + N). To open an already existing project, click on the folder-like *Open* icon ![](../Assets/QGIS_docs/mActionFileOpen.png) to pick up where you left off.

**Changing the coordinate system of a project in QGIS:** You can see the current coordinate system of the project in the status bar in the lower right corner. ![](../Assets/1_CrashCourse_Exercise/QGIS_project_CRS.PNG) You can change the coordinate system by clicking on it and selecting a new coordinate system from the list in the project properties window that pops open. You can access the same window also by going to *Project* \> *Properties* \> *CRS*. A new project takes the coordinate system of the first layer you add to it. The data used in this course will mostly be in EPSG:3067 (ETRS-TM35FIN), which is the standard for nationwide data in Finland. 

> [!NOTE]
> QGIS supports ‘**on the fly**’ (**OTF**) coordinate system transformation for both vector and raster layers. This means that the program will automatically draw the layers to match the coordinate system defined for the project, if a transformation formula is available. Theory 2 talks more about projections and coordinate systems.

### 1.1 Toolbars

![QGIS toolbars](../Assets/1_CrashCourse_Exercise/QGIS_toolbars.png)

Here is a brief introduction to the **basic toolbars** in QGIS. The toolbars can be toggled in *View* \> *Toolbars* by ticking the boxes. 

> [!TIP]
> If you can’t find a toolbar mentioned below, the toolbar might not be toggled on!

The **Map Navigation toolbar** lets you zoom and pan the map view.

![Map navigation toolbar](../Assets/1_CrashCourse_Exercise/QGIS_map_navigation_toolbar.PNG)

The **Attributes toolbar** includes some of the most common tools that enable for example **selecting** and **deselecting** features, **measuring lines** and getting access to the **attribute table** and **field calculator**.

![Attributes toolbar](../Assets/1_CrashCourse_Exercise/QGIS_attributes_toolbar.PNG)

 ![](../Assets/1_CrashCourse_Exercise/QGIS_data_source_manager.png) **Adding data in QGIS:** The **Data Source Manager** offers a handy way to add a vector or raster layer. There are also special buttons for different kinds of database layers and interface services. The figure below offers a closer look at the Data Source Manager. Similar functionality can be found in *Layer* \> *Add Layer*.

![Data Source Manager](../Assets/QGIS_docs/datasource_manager.png)

*Image: [QGIS Documentation](https://docs.qgis.org), CC BY-SA 3.0*

If you want to create new empty layers, go to *Layer* \> *Create Layer*. You would use this, for example, if you're creating your own data. 

### 1.2 Panels

**Panels** offer a single major function. Similarly, to toolbars, they can be toggled from *View* \> *Panels*.

The ***Browser panel*** is a tool for browsing, searching, inspecting, copying and loading QGIS resources. Using the Browser panel you can locate, inspect and add data. 

![Browser panel](../Assets/1_CrashCourse_Exercise/QGIS_browser_panel.png)

The ***Layers panel*** lists all the layers in the project and helps you manage their visibility and shape the map. You can access the layer options by right clicking them, and toggle their visibility with the check box in the Layers panel. 

![Layers panel](../Assets/1_CrashCourse_Exercise/QGIS_layer_panel.png)

The ***Processing Toolbox*** shows the list of all available **algorithms** grouped in different blocks. This is where you will find most of the tools we will be using on this course. You can add the *Processing Toolbox* to your view by going to *View* > *Panels* > *Processing Toolbox*.

> [!TIP]
> If you ever want to do something and you're wondering if it is available in QGIS, the Processing Toolbox search bar is a good place to start!

![Processing Toolbox](../Assets/QGIS_docs/toolbox.png)

*Image: [QGIS Documentation](https://docs.qgis.org), CC BY-SA 3.0*

### 1.3 Plugins

Only a fraction of all the possible tools and functions are visible in the default view of QGIS as a lot of functionality is done via **plugins**. You can manage plugins in the QGIS plugin manager: select *Plugins* \> *Manage and Install Plugins*. Here you can see what plugins are already installed and install new or update/uninstall current plugins. In some rare cases, you may not be able to find a tool for an exercise because it was not included in your installation. Plugins is a good place to look for it.

![Plugins](../Assets/QGIS_docs/plugins_all.png)

*Image: [QGIS Documentation](https://docs.qgis.org), CC BY-SA 3.0*

Let’s download a very handy plugin called **QuickMapServices**, which gives access to a wide selection of background maps.

1.  Select *Plugins* \> *Manage and Install Plugins*
2.  Select *All* on the left menu and type “QuickMapServices” in the search bar
3.  Select the QuickMapServices plugin and *Install Plugin*
4.  You can find the newly installed plugin in the main QGIS window under *Web* \> *QuickMapServices*

> [!NOTE]
> Hungry for more? Further reading on plugins in the QGIS manual: <https://docs.qgis.org/latest/en/docs/user_manual/plugins/index.html>



## 2 Warm-up exercise

### 2.1 Add and explore data

In this warm-up exercise you will look at public transit boardings in Helsinki and create a choropleth map of the number of boardings per km² per area.

1. **Download the data.** Download `1_Exercise_data.zip` from the [Github repository](https://github.com/Tampere-University-Urban-Physics/fundamentals-of-gis/tree/master/Data), save it in a folder for this exercise, and **extract** it. 

2. **Add the data.** Open the Data Source Manager (see 1.1), select *Vector*, press the “…” button next to *Vector Dataset(s)*, and select these files from the extracted folder (Ctrl + click to select several):
	- `Helsinki_small_areas.shp`
	- `Helsinki_Municipality.shp`
	- `HSL_Helsinki_stops.shp`
	- `Waterbodies.shp`

	Press *Open* and then *Add*.

> [!NOTE]
> **Why are there several files with the same name?** These layers are stored as **shapefiles**, a common vector format that is really a set of files sharing one name. You only add the `.shp` file in QGIS, but the others must stay next to it in the same folder:
> - `.shp`: the geometry (the shapes themselves)
> - `.shx`: an index that links the shapes to their attributes
> - `.dbf`: the attribute table
> - `.prj`: the coordinate reference system
> - `.qpj` / `.cpg`: extra CRS and character encoding information (optional)
>
> If you copy or move a shapefile, always move **all** of its files together.

The data comes from the Paituli and Helsinki Region Infoshare services, and is produced by the National Land Survey of Finland, Helsinki Regional Transport (HSL) and the City of Helsinki. 

The layers now appear on the map canvas. Check the project’s coordinate system in the status bar: it is taken from the first layer you added. This data uses both EPSG:3067 (ETRS-TM35FIN) and EPSG:3879 (ETRS-GK25FIN), both common Finnish coordinate systems, and QGIS reprojects the layers on the fly so that they line up.

Take some time to pan and zoom around the map. If a layer “gets lost”, right-click it in the Layers panel and select *Zoom to Layer(s)* ![](../Assets/QGIS_docs/mActionZoomToLayer.png). Also try these two tools:

- ![](../Assets/QGIS_docs/mActionIdentify.png) **Identify Features** shows the attributes of the feature you click on. Use the drop-down menu to choose which layer(s) to identify.
- ![](../Assets/QGIS_docs/mActionMeasure.png) **Measure** measures distances, areas and angles on the map. The measurement unit can be changed in the tool options.

3. **Order the layers.** Managing the **layers** is key in GIS. Right now, the added layers are arbitrarily symbolized and ordered. 
	- **Change the order of the layers** by dragging them in the Layers panel. What do you think could be a good order? For example, from top to bottom: HSL_Helsinki_stops, Waterbodies, Helsinki_small_areas and Helsinki_Municipality.
 	- **Change the visibility of the layers** with the tick boxes next to the layer names, or by adjusting their **opacity** in the *Layer Properties* window (right-click the layer > *Properties*).
 
![The Layers panel](../Assets/1_CrashCourse_Exercise/QGIS_layers.png)

The *Layer Properties* window has tabs on the left side for the different properties of a layer. This is where you change the **style** (*Symbology*), add **labels**, check the layer’s **coordinate system and source** (*Information* and *Source*), and manage **joins** and **metadata**.

![The Layer Properties window with the Symbology tab open](../Assets/QGIS_docs/layer_properties_style.png)

*Image: [QGIS Documentation](https://docs.qgis.org), CC BY-SA 3.0*

4. **Style the layers.** Open the *Symbology* tab in the *Layer Properties* window. The window looks slightly different for raster and vector layers, and for points, lines and polygons. Compare, for example, the HSL_Helsinki_stops (points) and Waterbodies (polygons) layers.
	- Open the *Symbology* tab of the Waterbodies layer
	- Click *Simple fill* to see all the styling options
	- Press the *Fill color* button and change the colour of the layer to blue
	- If you want a transparent fill, change the *Opacity*
	- Press *Apply* and *OK*

![Symbology settings for a polygon layer](../Assets/1_CrashCourse_Exercise/QGIS_symbology1.png)

 5. **Style a layer by its attributes.** You can also **visualize a layer based on the values in its attribute table**, by choosing *Categorized* or *Graduated* instead of *Single Symbol* in the drop-down menu at the top.	
	
	- Open the *Symbology* tab of HSL_Helsinki_stops
	- Choose *Graduated* and choose "Boardings" as the *Value*
	- Click *Classify*
	- Set the *Mode* to *Natural Breaks (Jenks)* and press *Classify* again to update the classes
	- Select a fitting *Color ramp*
	- Press *Apply* and *OK*

![Graduated symbology settings](../Assets/1_CrashCourse_Exercise/QGIS_symbology2.png)

**Now, using the previous steps as your support, change the styles of all the layers in the project.** Keep in mind what was discussed in the theory: could a colourblind person read this map?

6. **Explore the attribute table.** Now we move the focus from visualization to the **actual data**. Right-click Helsinki_small_areas and select *Open Attribute Table*. Take a moment to examine the table, what can you see?
	- The attribute table is similar to a spreadsheet: data in a table on which you can perform calculations. The main difference is that in GIS **each row corresponds to a spatial feature**. 
	- The table lists the small areas of Helsinki with their codes and creation dates, but little else.

> [!WARNING]
> **Do the names show strange characters** (for example `TÃ¶Ã¶lÃ¶` instead of `Töölö`)? The data was saved with a different character encoding than QGIS expects. Fix it by right-clicking the layer > *Properties* > *Source*, and setting *Data source encoding* to **ISO-8859-1**. Press *OK* and reopen the attribute table. Do this for both Helsinki_small_areas and HSL_Helsinki_stops.
>
> ![The Source tab with the Data source encoding setting](../Assets/QGIS_docs/vector_source_menu.png)
>
> *Image: [QGIS Documentation](https://docs.qgis.org), CC BY-SA 3.0*
 
 7. **Calculate the area of each small area in km².** We will add a new field to the attribute table with an **expression** in the *Field Calculator*.
	- In the attribute table of Helsinki_small_areas, toggle *Editing mode* ![](../Assets/QGIS_docs/mActionToggleEditing.png) and click the *Field Calculator* button ![](../Assets/QGIS_docs/mActionCalculateField.png)
	- Set an informative *Output field name*, for example `Area_km2`
	- Set the *Output field type* to *Decimal number (real)*, and *Output field length* to 10 and *Precision* to 2 (try other options and see how the preview changes)
	- Write the expression `$area / 1000000` in the *Expression* box. `$area` gives the area of each feature in square meters, so dividing it by 1 000 000 gives square kilometers.
	- Click *OK*
	- Click *Save Edits* ![](../Assets/QGIS_docs/mActionSaveEdits.png) and toggle *Editing mode* ![](../Assets/QGIS_docs/mActionToggleEditing.png) off

> [!TIP]
> The list in the middle of the Field Calculator holds all the functions and fields you can use, for example `$area` under *Geometry*. Double-clicking an item adds it to the expression, but you can just as well **type the expression yourself**. Using the list is not required: it is mainly useful to discover what is available and to read the help text on the right.

> [!IMPORTANT]
> **Always save your edits and turn off editing mode.** Until you click *Save Edits*, the changes only exist in QGIS’s memory and are not written to the data file. If QGIS crashes or you close the project without saving, your new field is gone. Leaving editing mode on also makes it easy to change the data by accident.

![Field Calculator with the area expression](../Assets/1_CrashCourse_Exercise/1_CrashCourse_exercise_expression.png)

 8. **Explore and select data.** Click a column header in the attribute table to sort by it. Which small area is the smallest? And the largest? Clicking the row number of a feature, for example Viikki, **selects** it and highlights it on the map.

> [!TIP]
> Use *Zoom Map to Selected Rows* ![](../Assets/QGIS_docs/mActionZoomToSelected.png) in the attribute table toolbar (or *View* > *Zoom to Selection* in the main window) to zoom the map to the features you have selected. This is a quick way to find a feature on the map.

You can also **select features with an expression**. Open *Select Features Using an Expression* in the attribute table toolbar.

![Select by expression button](../Assets/1_CrashCourse_Exercise/QGIS_select_by_expression1.png)

- Open the *Fields and Values* group, which shows all the fields of the layer
- Double-click the area field you made (`Area_km2`) and type `< 5` after it
- Click *Select Features*: all the areas under 5 km² are now **highlighted on the map and in the attribute table**
- Other example expressions:
 		- `"Area_km2" = 5` selects the areas of exactly 5 km²
   		- `"Area_km2" > 2 AND "Area_km2" < 5` selects the areas between 2 and 5 km²
- Close the window and click *Deselect All* ![](../Assets/QGIS_docs/mActionDeselectAll.png)

![The Select by Expression window](../Assets/1_CrashCourse_Exercise/QGIS_select_by_expression.png)

9. **Count the boardings per area with a spatial join.** Open the attribute table of HSL_Helsinki_stops. The "Boardings" field is the average number of boardings per day at each stop. We want to know **which areas have the most boardings**. We have the stop locations and the outlines of the areas, so we can combine the two with a **spatial join**: for each area we sum the boardings of all the stops inside it.
	
	- Open the *Processing Toolbox* (*Processing* > *Toolbox*) if it is not open yet
	- Search for “Join attributes by location” and select the one that has **(Summary)** after it
		- Read the description on the right: what do you think it does? 
		- The tool can look slightly different depending on your QGIS version

![Join attributes by location (summary) in the Processing Toolbox](../Assets/1_CrashCourse_Exercise/QGIS_join_attributes_by_location.png)

- Set the following parameters:
	- *Join to features in*: Helsinki_small_areas
	- *Where the features*: **contain** (What do you think the other options mean?)
	- *By comparing to*: HSL_Helsinki_stops
	- *Fields to summarise*: Boardings
	- *Summaries to calculate*: *sum*
	- *Discard records which could not be joined*: ticked
- Click *Run*

![The parameters of Join attributes by location (summary)](../Assets/1_CrashCourse_Exercise/QGIS_join_attributes_by_location1.png)

- A new layer called *Joined layer* appears in the Layers panel. Its attribute table is like that of Helsinki_small_areas, but with a new field, "Boardings_sum": the total daily boardings of all the stops within that area.

> [!CAUTION]
> *Joined layer* is a **temporary layer**, shown with the icon below. Temporary layers are lost when you close QGIS, and should not be used for further processing. Right-click the layer and select *Make Permanent*, and save it with a sensible name (for example `Helsinki_small_areas_HSL`) in your exercise folder. Double-check the location, as QGIS sometimes suggests another folder!
>
> ![Temporary layer icon](../Assets/5_Exercise/5_Exercise_icons_diagram.drawio.png)

 10. **Calculate the boardings per km².** Use the *Field Calculator* on the joined layer to divide the number of boardings by the area:
	- Toggle *Editing mode* and open the *Field Calculator*
	- *Output field name*: an informative name, for example `PassArea`
	- *Output field type*: *Decimal number (real)*, *length* 10 and *precision* 2
	- *Expression*: `"Boardings_sum" / "Area_km2"` (adjust if your fields are named differently)
	- Click *OK*, then *Save Edits* and toggle *Editing mode* off

![The attribute table with the new field](../Assets/1_CrashCourse_Exercise/QGIS_attribute_table.png)

11. **Make the choropleth.** Open the *Symbology* tab of the joined layer, select **Graduated**, **select the PassArea field as the Value and press Classify**. Try out different classification *Modes*. How do they differ, and which do you think works best here? Choose one and pick a colour ramp (you can check [ColorBrewer](https://colorbrewer2.org/) for ideas). You can edit the class bounds and legend labels by double-clicking them. Which areas have the most boardings per km², and which the fewest? Why do you think that is?

12. **Add labels.** To make the map easier to interpret, we will **label** the areas.
	- Right-click the joined layer and go to *Properties* > *Labels*
	- Select *Single Labels* from the drop-down menu
	- As the *Value*, choose the field that contains the area names (`name_fi`)
	- Change the label placement and appearance if you like, for example add a halo under *Buffer*

---

### 2.2 Creating a map output in QGIS
The last phase of this practical is creating a map output: a choropleth map of the small areas, symbolised according to the number of boardings per km². 

> [!TIP]
> Think about which layers are needed to communicate the result, and which you no longer need. A good map only contains the information required. Hide unnecessary layers by unticking them in the Layers panel.

![Example of a map in the print layout](../Assets/1_CrashCourse_Exercise/1_CrashCouse_exercise_layout.png)

1. In QGIS, the map layout is made in a separate window called a **Print Layout**. While the main window is for geospatial analysis, you can see the layout window as a graphical editor. Press the *New Print Layout* button ![](../Assets/QGIS_docs/mActionNewLayout.png) or go to *Project* > *New Print Layout*, give the layout a name, and an empty page appears.

2. **Add the map.** Press *Add Map* ![](../Assets/QGIS_docs/mActionAddMap.png) in the toolbar on the left and drag a rectangle on the page. You should now see the same view as in the main window.
	- **Page orientation and size**: right-click an empty part of the page and choose *Page Properties*. In the *Item Properties* panel on the right you can set the *Size* (for example A4) and *Orientation* (*Portrait* or *Landscape*).

![Page properties](../Assets/QGIS_docs/page_properties.png)

- **Moving around**: 
	- *Move Item* ![](../Assets/1_CrashCourse_Exercise/QGIS_move_item.png) (shortcut **V**) moves the map frame itself on the page
	- *Move Item Content* ![](../Assets/1_CrashCourse_Exercise/QGIS_move_item_content.png) (shortcut **C**) moves the map inside the frame
- **Scale**: select the map, and in *Item Properties* > *Main Properties* type a value in *Scale* (for example `90000` for 1:90 000). A round number for the scale makes your scale bar easier to read. You can also scroll the mouse wheel while *Move Item Content* is active to zoom the map inside the frame.

![The map item properties with the Scale setting](../Assets/QGIS_docs/map_mainproperties.png)

*Images: [QGIS Documentation](https://docs.qgis.org), CC BY-SA 3.0*

> [!NOTE]
> If you are not satisfied with your layers, you can always go back to the main window and adjust them while the layout is open. Press *Refresh* ![](../Assets/QGIS_docs/mActionRefresh.png) in the layout to see the changes.

3. **Add map elements.** Which elements a map needs depends on its purpose and audience. A map that the reader uses to measure distances or to find their way needs a **scale bar** and a **north arrow**; for a thematic map like this one, where north is up and the area is familiar, they may not be essential. In this exercise, add at least a **legend** and a **title**, plus your **name** (as required for submissions), and decide for yourself whether a scale bar, north arrow and data sources make your map clearer. You can find all of these under *Add Item* or in the toolbar on the left.
		
	- ![](../Assets/QGIS_docs/mActionLabel.png) **Label**: for the title, your name or the data sources. Change the text, font and colour in *Item Properties*.
	- ![](../Assets/QGIS_docs/mActionScaleBar.png) **Scale bar**: click where you want to add it. Change its units, segments and style in *Item Properties*.
	- ![](../Assets/QGIS_docs/mActionAddLegend.png) **Legend**: the default legend lists every layer, so you usually need to edit it in *Item Properties* (see the tip below).
 	- ![](../Assets/QGIS_docs/north_arrow.png) **North arrow**: click *Add North Arrow* and click on the layout. Pick another arrow style under *SVG Images* in *Item Properties*.

> [!TIP]
> **Cleaning up the legend:** select the legend and, in *Item Properties* > *Legend Items*, switch the drop-down from *Automatic* to *Manual* (in older QGIS versions: untick *Auto update*). Now you can remove items with the ➖ button, and rename items by double-clicking them, for example to give the layer an informative title instead of a file name. Ticking *Only show items inside linked maps* hides layers that are not visible in the map.
>
> ![Legend Items settings](../Assets/QGIS_docs/legend_items.png)
>
> *Image: [QGIS Documentation](https://docs.qgis.org), CC BY-SA 3.0*

4. **Export the map.** Once you are satisfied with your map, **save the project** and go to *Layout* > *Export as Image* to **save your layout as an image file**. You can set the export resolution in the *Layout* tab of the panel on the right (default 300 dpi: a higher value gives a sharper image and a larger file). **Save your map in your course folder and submit it on Moodle.**

> [!IMPORTANT]
> **Always export your map instead of taking a screenshot.** An export has a fixed and higher resolution, includes exactly the page you designed, and keeps text and lines sharp when zoomed in or printed. A screenshot depends on your screen size and zoom level, is often blurry, and can cut off or include parts of the QGIS window.

> [!NOTE]
> Hungry for more? Further reading on print layouts in the QGIS manual: <https://docs.qgis.org/latest/en/docs/user_manual/print_layout/index.html>

---

## 3 Check your work before submitting

Go through this list before you submit. If you can tick every box, your submission is complete.

**Data and analysis**
- [ ] The names in the attribute tables show `ä`, `ö` and `å` correctly
- [ ] Helsinki_small_areas has an `Area_km2` field, and its values are realistic (most small areas are a few km², none are millions)
- [ ] Your joined layer is saved as a permanent file in your exercise folder (no temporary layer icon in the Layers panel)
- [ ] The joined layer has a field with the total boardings per area and a field with the boardings per km²
- [ ] The central areas (for example Kamppi and Kluuvi) have among the highest boardings per km²

**Map**
- [ ] The map shows boardings **per km²**, not the total number of boardings
- [ ] The colours go from light to dark (or follow another logical order), and the classes can be told apart, also by someone who is colourblind
- [ ] The map has a title and a legend, and the legend has readable labels instead of file names like "Joined layer"
- [ ] Only layers that help to tell the story are visible
- [ ] Your name is on the map
- [ ] The map was exported with *Export as Image* (not a screenshot) and is sharp when you zoom in

## 4 Reflection

Answer the following questions in your reflection. Short answers in your own words are enough: we are interested in what you understood, not in perfect wording.

1. **Project and data:** What is the difference between a QGIS project file (`.qgz`) and the data files you added to it? What would happen if you moved the data folder after saving the project?
2. **Data types:** The layers in this exercise contain points, polygons and (in the background) lines. Give an example of each type from the exercise, and one real-world feature that you would rather store as a raster. Why?
3. **Shapefiles:** Why does one layer consist of several files, and what does the `.dbf` file contain?
4. **Attribute table:** How is an attribute table different from a regular spreadsheet? Describe in your own words what the expression `$area / 1000000` did.
5. **Spatial join:** Explain the spatial join you did in step 9 as if to a classmate who missed the exercise: which two layers did you combine, what was the spatial relationship, and what was the result?
6. **Normalisation:** Why did we map boardings **per km²** instead of the total boardings per area? What could go wrong if you mapped the totals instead?
7. **Map design:** Which classification mode and colours did you choose, and why? Which map elements did you add or leave out, and why?
8. **Interpretation:** Which areas have the most boardings per km², and what do you think explains this?
9. **Troubleshooting:** What was the most difficult or confusing step in this exercise, and how did you solve it?

# Congratulations! You are now done with the first part of this course. How are you liking (Q)GIS so far?
