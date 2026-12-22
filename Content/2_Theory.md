### Fundamentals of Geographic Information Systems (GIS)

# Theory 2: Projections, georeferencing & digitizing

*By Rowan van der Kaaden. Updated by Jonathon Taylor*

> [!NOTE]
> **Use of AI:** This material was revised with the help of generative AI. AI was used to restructure and edit the text, turn tips and notes into highlighted boxes, add images, and create diagrams. The course teacher reviewed and edited all changes and is responsible for the content.

## This theory section in a nutshell

Before you can make a map or run an analysis, you need data that you can trust and that lines up correctly on the Earth. This section covers three topics that all deal with that:

1. **Map projections and coordinate reference systems (CRS):** how locations on a round Earth are described with numbers, and why your layers must agree on this.
2. **Digitizing:** how to make new data yourself when the data you need does not exist or is outdated.
3. **Georeferencing:** how to give a picture or scanned map a location on the Earth, so that you can use it in GIS, for example to digitize from it.

The [summary](#summary-how-it-all-fits-together) at the end shows how these topics connect. In Exercise 2 you will use all of them to update a map of the Nokia Arena area in Tampere. Where GIS data comes from, in which file formats, and how critical you should be about it, is covered in Theory 3.

## 1 Map projections and coordinate reference systems (CRS)

In Exercise 1 you already saw that a QGIS project has a coordinate system, shown in the bottom right corner, and that QGIS can draw layers with different coordinate systems on top of each other. This section explains what is behind that.

### 1.1 The shape of the Earth

The Earth is round. Well, not perfectly round: because of its rotation it is a bit wider at the equator than from pole to pole, so its shape is closer to a slightly flattened sphere, an **ellipsoid**. GIS uses such a mathematical ellipsoid as a simple model of the Earth's shape.

The real Earth is not that smooth. Because mass is not spread evenly inside the Earth, gravity differs from place to place. The **geoid** is the shape that the sea surface would take under the influence of gravity alone (without tides, waves and currents), continued under the continents. It is a lumpy surface that differs up to about 100 m from the ellipsoid, and it is used as the reference for heights ("metres above sea level"). Mountains and valleys are not part of the geoid: they are the terrain on top of it.

### 1.2 Map projections

A **map projection** is used to show (part of) the round Earth on a flat surface, such as a piece of paper or a computer screen. If you have ever wrapped a round present, you know that a round surface does not translate well to a flat sheet. A projection is a mathematical method that turns positions on the ellipsoid into positions on a flat plane. Because the Earth is round, **every projection distorts something**: area, shape, distance or direction. A projection can keep some of these correct, but never all of them at the same time.

The Mercator projection below, for example, keeps shapes and directions correct locally (which made it popular for navigation), but it makes areas far from the equator look much bigger than they are: Greenland looks about as big as Africa, while Africa is in reality about 14 times bigger. Tomas Pueyo shows many more examples in [Maps distort how we see the world](https://unchartedterritories.tomaspueyo.com/p/maps-distort-how-we-see-the-world).

![The Mercator projection](../Assets/QGIS_docs/mercator_projection.png)

*Figure 1. The Mercator projection. Image: QGIS Documentation, © QGIS Project, CC BY-SA 3.0.*

There are many different projections, and which distortions are acceptable depends on the purpose of the map. Projections are often grouped by the shape of the surface that the Earth is projected onto: a **plane** (azimuthal projections), a **cylinder** (cylindrical projections, like Mercator) or a **cone** (conic projections).

![Map projection families: cylindrical, conic and planar (azimuthal)](../Assets/QGIS_docs/projection_families.png)

*Figure 2. The three families of map projections. Image: QGIS Documentation, © QGIS Project, CC BY-SA 3.0.*

### 1.3 Geographic coordinates: latitude and longitude

A **geographic coordinate system** describes a location on the round Earth with two angles, which you probably know as latitude and longitude. Imagine a point in the centre of the Earth. Draw one line from the centre to the equator, and another line from the centre to the location you are interested in:

- The angle between these lines in the north-south direction is the **latitude**. The equator has a latitude of 0°, and the North Pole has a latitude of 90° north.
- The angle in the east-west direction, measured from a reference line that runs from pole to pole, is the **longitude**. This reference line, the **prime meridian** (0°), runs through Greenwich in London.

![Latitude and longitude as angles measured from the centre of the Earth](../Assets/2_Theory/latitude_longitude.png)

*Figure 3. Latitude (φ) and longitude (λ) of a point, measured from the centre of the Earth.*

Both are given in degrees. Sailors used to write them in degrees, minutes and seconds (60 minutes in a degree, 60 seconds in a minute), for example 61°29′53″ N. Nowadays we mostly use **decimal degrees**, for example `61.498` N, `23.761` E for the centre of Tampere.

> [!IMPORTANT]
> Degrees are angles, not distances. One degree of latitude is always about 111 km, but one degree of longitude gets shorter towards the poles: at the equator it is about 111 km, in Tampere (61.5° N) only about 53 km. So a distance or area **in degrees** has no fixed size in metres. You can still measure in metres in a CRS that uses degrees, as long as the tool calculates along the round Earth (see [section 1.5](#15-why-crs-matters-1-combining-data)).

### 1.4 Coordinate reference systems (CRS)

A **coordinate reference system (CRS)** defines how the coordinates of your data relate to real places on the Earth. A CRS combines:

- a **datum**: the model of the Earth (the ellipsoid) and how it is fixed to the real Earth, for example WGS84 or ETRS89;
- a **coordinate system**: what the numbers mean, for example degrees of latitude and longitude, or metres east and north;
- for a **projected CRS** only: the **map projection** that turns the round Earth into a flat plane.

So a projection is one part of a projected CRS. Every CRS has a code, such as `EPSG:4326`, which you can search for in QGIS. There are thousands of CRSs: many countries and regions have their own, designed to keep the distortion small in that area.

Two CRSs that you will see a lot in this course are:

- **WGS84** (`EPSG:4326`): a global **geographic** CRS with latitude and longitude in degrees. GPS and many web services use it, so a lot of data is shared in it.
- **ETRS-TM35FIN** (`EPSG:3067`): the **projected** CRS for nationwide data in Finland. It uses the Transverse Mercator projection of UTM zone 35 (central meridian 27° E), stretched to cover the whole of Finland, and gives coordinates in metres: X (easting) runs east-west and Y (northing) south-north. Finnish cities also use the more local ETRS-GK systems, such as ETRS-GK25 (`EPSG:3879`) in the data of Exercise 1.

![UTM zones of the world, with Finland in zones 34 to 36](../Assets/QGIS_docs/utm_zones.png)

*Figure 4. The UTM zones. ETRS-TM35FIN uses zone 35 for all of Finland. Image: QGIS Documentation, © QGIS Project, CC BY-SA 3.0.*

**Why is WGS84 not always the best choice?** WGS84 is fine for storing and sharing data, but less so for making maps or doing analysis, especially far from the equator. When you show it on a flat map, QGIS simply plots longitude as X and latitude as Y (the so-called Plate Carrée projection, below). Because a degree of longitude gets shorter towards the poles, everything at high latitudes is stretched in the east-west direction: in Finland, shapes look about twice as wide as they are. And because its units are degrees, tools that calculate on a flat plane, such as **Buffer**, work in degrees instead of metres. A local projected CRS like ETRS-TM35FIN keeps distortion in Finland very small and works in metres, which is why we use it for most data in this course.

![The world in WGS84, shown with longitude as X and latitude as Y](../Assets/QGIS_docs/plate_carree_projection.png)

*Figure 5. WGS84 coordinates plotted directly as X and Y (Plate Carrée). Note how stretched the areas near the poles are. Image: QGIS Documentation, © QGIS Project, CC BY-SA 3.0.*

### 1.5 Why CRS matters (1): combining data

When we work with data from different sources, it is common that layers are in different CRSs. The same place then has completely different coordinates in each layer. For example, the centre of Tampere is about (`23.76`, `61.50`) in WGS84, but about (`327 000`, `6 822 000`) in ETRS-TM35FIN. These numbers only mean something together with their CRS.

This causes problems when:

- **The CRS of a layer is missing or wrong.** If QGIS thinks the WGS84 coordinates above are metres in ETRS-TM35FIN, it reads them as a point a few dozen metres from the origin of that CRS and draws Tampere near the equator in Central Africa, almost 7 000 km from where it should be. If your data ends up somewhere completely unexpected, a missing or wrong CRS is usually the reason.
- **Layers are combined in an analysis.** QGIS reprojects layers "on the fly" so that they look right on the screen, but many processing tools compare the raw coordinates of the input layers. If the layers are in different CRSs, the result can be empty or wrong without any error message.
- **You measure or analyse something.** QGIS can measure in two ways. The **Measure** tool and the field calculator's `$length` and `$area` calculate along the ellipsoid by default, so they give metres and square metres even for a layer in WGS84. But many processing tools, such as **Buffer**, calculate on a flat plane in the units of the layer's CRS: in WGS84 a buffer distance of `100` means 100 degrees, not 100 metres. In a projected CRS like ETRS-TM35FIN those units are metres, but every projection distorts lengths and areas a little in its own way.

> [!IMPORTANT]
> Always check which CRS your layers and your project use, and **reproject** layers to the same projected CRS in metres, suitable for your area, before you analyse them. Reprojecting uses the known mathematical relationship between two CRSs to recalculate all coordinates into the new CRS. Only **set** (assign) a CRS when it is missing or wrong, because that changes the meaning of the coordinates without moving them.

### 1.6 Why CRS matters (2): measuring long distances

Have you ever flown a long distance, for example from Finland to Asia or North America? You may have wondered why the plane flew so far north. Shouldn't it just fly in a straight line, like the blue line on the map below?

![A straight line between two cities on a flat map](../Assets/2_Theory/planar.png)

*Figure 6. A straight line between two cities on a flat map (blue).*

<!-- TODO (Rowan): add credit for planar.png and geodesic.png if they come from an external source. -->

That straight line is only straight because of the projection of this map. On the round Earth, the shortest route between two points is the **geodesic**: the shortest path between two points along the curved surface of the Earth (on a sphere this is part of a **great circle**, a circle around the Earth whose centre is the centre of the Earth, like the equator). On most flat maps the geodesic looks curved, like the red line. Planes fly this great circle route because it is the shortest.

![The geodesic (great circle) route between the same cities](../Assets/2_Theory/geodesic.png)

*Figure 7. The geodesic or great circle route between the same cities (red).*

So this is where projections and CRSs meet: a projected CRS makes the Earth flat so that we can calculate with simple X and Y coordinates (**planar** calculations), and the projection decides how much the distances on that flat map differ from the real ones. Over a city or a country, a suitable local CRS keeps this error very small. Over long distances, or in a CRS that does not fit the area, planar measurements can be far off, and you should measure along the ellipsoid instead (QGIS calls this **ellipsoidal** measurement).

> [!TIP]
> Hungry for more? Coordinate reference systems are explained in more detail in the [QGIS documentation](https://docs.qgis.org/3.44/en/docs/gentle_gis_introduction/coordinate_reference_systems.html). You can also watch these videos:
> - [CRS in QGIS](https://www.youtube.com/watch?v=EKKXXAahu3w)
> - [Why all world maps are wrong](https://www.youtube.com/watch?v=kIID5FDi2JQ)
> - [How do map projections work?](https://www.youtube.com/watch?v=NAzy4S4EOwc)

## 2 Digitizing

Where does GIS data come from in the first place? Sometimes we collect it in the field ourselves, like surveyors do, or we attach a GPS tracker to a bird to follow its movements. But often the data we need does not exist yet, or it is outdated. For example, we may have a plan for a new development, but only as a drawing, without coordinates. Then we have to make the data ourselves, and that is where digitizing comes in.

**Digitizing** is the process of creating digital vector data (points, lines and polygons) from another source, such as a paper map, an aerial or satellite image or a building plan. In GIS this is usually done on screen: you show the source as a background layer and **trace** the features you need, and then fill in their attributes.

When something is built or demolished, the data we use in GIS needs to be updated: someone has to edit the roads, buildings and other features that changed. For Exercise 2 we use the Nokia Arena development in Tampere. As you can see below, the area changed a lot with this project.

![The Nokia Arena area in 2017 and 2023](../Assets/2_Theory/GIS_theory1_example.png)

*Figure 8. The Nokia Arena area in Tampere in 2017 and 2023. Imagery: Google.*

<!-- TODO (Rowan): confirm the source and credit of GIS_theory1_example.png (it looks like Google Maps imagery). -->

If we look at the dataset we work with, you can see that some demolished buildings are still there and that the new buildings are missing.

![The outdated building data of the Nokia Arena area in QGIS](../Assets/2_Theory/QGIS_theory1_nokia_outdated.png)

*Figure 9. The building data of the Nokia Arena area in QGIS: demolished buildings are still there and new ones are missing.*

To update this data, we remove the old buildings and digitize the new ones by tracing them from a reference picture. In GIS we can edit layers, select and delete features that no longer exist, and add new features (and their attributes).

Which reference should we trace from? We could use satellite imagery of the area, which has already been updated. But imagery is not always up to date, and its resolution and positional accuracy may not be good enough. For the highest accuracy, we would survey the area with high-accuracy equipment. For our purpose we do not need that, so we use the following project plan as a source for digitizing.

![The project plan of the Nokia Arena area](../Assets/2_Theory/GIS_theory1_plan.png)

*Figure 10. Project plan of the Nokia Arena area. Source: City of Tampere (WSP).*

This plan, however, has no location information: it is just a picture saved from a PDF. To line it up with our other data, we first need to **georeference** it.

> [!NOTE]
> A normal picture, such as a `.png` or `.jpg` saved from a PDF, has no location information. GIS does not know where it belongs on the Earth, so it first needs to be georeferenced. Raster formats made for GIS, such as GeoTIFF, store the location and CRS inside the file.

## 3 Georeferencing

**Georeferencing** is the process of giving an image or dataset that has no location information, such as a scanned map, an aerial photo or our project plan, a position on the Earth in a known CRS. After georeferencing, every pixel of the image has map coordinates, so it can be shown on top of other data and used for digitizing or analysis.

> [!NOTE]
> Georeferencing is not the same as **setting** a CRS. Setting a CRS only tells GIS how to read coordinates that the data already has. A picture does not have any coordinates yet: georeferencing calculates them.

Georeferencing works with **ground control points (GCPs)**: points that you can recognise both on the image and on a map that already has coordinates, such as building corners, road intersections or other landmarks. For each control point, you click the location on the image and then the same location on the reference map. The GIS software then calculates a **transformation** that moves, rotates, scales and, depending on the method, stretches or bends the image so that the control points match as well as possible.

![Ground control points link the same features on the image and the reference map](../Assets/2_Theory/georeferencing_control_points.png)

*Figure 11. Ground control points link the same features on the image and on the reference map.*

A few things decide how good the result is:

- **The number and spread of control points.** The simplest common transformations need at least 3 control points, but more points, spread over the whole image (not all in one corner), give a better and more reliable result.
- **How accurately you place them.** Choose sharp, clear features that have not changed between the image and the reference map.
- **The transformation type.** A simple (linear) transformation keeps straight lines straight and suits scanned plans and maps. More flexible transformations can correct warped images but need more points and can distort the image where there are no points.

After the transformation, QGIS shows for each control point how far the transformed point is from where it should be (the **residual**). Large residuals usually mean that a point was placed in the wrong spot.

In our case we can use the buildings that did not change and that are on both the project plan and the building data as control points. Once the plan is georeferenced, we can use it to digitize the new buildings.

## Summary: how it all fits together

These three topics are steps on the way to data that you can use:

- **CRS is important to take into account with all data.** Every dataset only lines up with others and gives correct measurements when its CRS is known and the layers you combine use the same CRS. Choose a CRS that suits your area and purpose, and reproject when needed.
- **Digitizing and georeferencing may be necessary to get the data you need.** When the data you need does not exist or is outdated, you can create it yourself by digitizing. If your source, such as a plan or an old map, has no location information, you first georeference it, which gives it coordinates in a CRS so it lines up with the rest of your data.

In Theory 3 you will learn where to find existing data, in which formats it comes, and how to judge whether you can trust it.

# Time to get your hands dirty! Move on to the [2nd exercise](2_Exercise.md) to apply this new knowledge
