# Core Concepts

`ies-building` extends the main `ies-common` ontology with concepts specific to human-made structures placed on earth.  The initial use case was Energy Performance Certificates (EPC) for private dwellings. This has been extended to cover commercial EPCs and ongoing development will extend the ontology for additional use cases, e.g. Emergency Planning.  Importantly every concept (class or property) is grounded in a higher-level `ies-common` class or property.  This ensures interoperability at the higher levels across *all* domain ontologies.

Where it makes sense, some of the sample data can be directly expressed in `ies-common` classes or properties.  It is therefore essential to have a good working knowledge of `ies-common` itself, before continuing here.  See [Introduction to IES](https://github.com/IES-Org/ont-ies/blob/main/v4.3/Supporting-Documents/20201214-Introduction%20to%20IES%20OFFICIAL.pdf).

## 4D in a nutshell

IES is a four dimensional (4D) extensional ontology; meaning that the primary identity of a thing is its extent in spacetime; if two named things occupy the same physical space at the same time, then they are the same thing. (Introduction to IES - pg 18).  Detailed examples of 4D modelling can be found in the Introduction document above.

In `ies-building` we follow IES patterns.  This means that most thing we come across will be an element that exists in space and time, or a classification of an element. Entities are the tangible things that you can count - fireplaces, doors, windows.  Stuff are the things that you can't count, only measure **some** of them - coal, concrete, gold.

Both entities and stuff exist in spacetime; the difference is how we draw their boundaries.
An entity has a defined functional or designed boundary (you can point to that door), while stuff can be subdivided endlessly and remains the same kind of thing throughout (any bit of concrete is still concrete).

Typically, IFC and other CAD/BIM systems, and Ordnance Survey NGD tend to prioritise entities — the countable elements over stuff-like considerations.

## Location

While everything in the IES necessarily has a 4D extent in spacetime, it is sometimes convenient to instantiate particular places and to say Things are in those places. To do this, `ies-common` defines a location as "An Entity that is a geographic place which specifies a point or an area on the Earth's surface or elsewhere." It goes on to set up a number of sub-classes to accommodate certain additional concepts: for example, "map grid area: A Location whose area is specified by a grid on a map", and "point on earth surface: A Location that is a point on the surface of the WGS84 [^1] spheroid".

[^1]: WGS84 (World Geodetic System 1984) is the global reference coordinate system used for GPS and mapping, defining Earth’s shape, orientation, and a standard latitude-longitude-altitude framework.

To place an `ies:Element` in a particular `ies:Location` we can use the specialisation of `ies:isPartOf`, `ies:inLocation`.  For example:

```turtle
@prefix ies: <http://informationexchangestandard.org/ont/ies#> .
@prefix ex: <http://example.com/> .

ex:MyCar a ies:Vehicle .

ex:London a ies:Location .

ex:MyCarInLondon a ies:State ;
    ies:isStateOf ex:MyCar ;
    ies:inLocation ex:London .
```

The IES recommended pattern is to consistently refer to the location and then recognising individuals (entities) at that location.

## Representation and Identity

`ies-common` additionally provides for different representations, that is "representations of things in the real world, for example, an identifier used for a Person".  

Significant, for our purposes, are those representations that are used as identifiers "a representation that is used to refer to something (its name) that is unique in some context".  Obvious identifiers in `ies-common` that we care about are those that are geo identities (A unique Identifier attributed to the respective Location) like postal code, ordnance survey grid reference, and address. 

These geo identities are often used loosely, "The postal code of my house is SW1A 1AA".  That is a shorthand for "my house is a building in the location identified by the postal code SW1A 1AA".  

## Geo Representation

While we can never know, with infinite precision and accuracy, the real-world position of a Thing in spacetime, it is convenient and useful to have approximations in geospatial terms using some Coordinate Reference System (CRS). To do this, `ies-common` sets out a special category of representation for locations: geo representation.  These provide interoperability with geographic information systems (GIS).  The three most common are GeoJSON (a JSON-based format for encoding a variety of geographic data structures), GML (Geography Markup Language, an XML grammar for expressing geographical features), and ISO19125-WKT (Well-Known Text, a text markup language for representing vector geometry objects).

We recommend WKT as many GIS extensions of modern data bases and rdf triple stores have built in processing for WKT. This support is grounded in the OGC Simple Features standard, which defines a common geometry model along with standardised text and binary encodings (WKT and WKB). Just as importantly, it specifies a set of spatial predicates—such as ST_Intersects, ST_Within, ST_Contains, and ST_Touches—for evaluating topological relationships, and spatial functions—such as ST_Buffer, ST_Union, ST_Distance, and ST_Centroid—for geometric computation and analysis. Because most spatially-enabled data stores implement this standard, WKT can be imported and then used directly in queries that combine storage, retrieval, and advanced spatial reasoning.

There are also GeoSPARQL-enabled RDF triple stores (e.g., GraphDB, Stardog, Apache Jena) that can evaluate spatial predicates like geof:sfWithin, geof:sfIntersects, and geof:distance on WKT literals, making spatial reasoning possible in semantic queries.

## Coordinate Reference Systems

There is a need to be able to state where something is at some point in time.  In the building data, this is usually with reference to some coordinate reference system, which we introduce here as "A defined coordinate system with an associated reference frame for interpreting coordinates".  Notable examples, are latitude and longitude *together with its reference system*; the ordnance survey grid of eastings and northings; or more mundanely, the single glazed window is the one that is two metres from the top and 4 meters from the left of that wall.  

`ies-common` uses 19125-WKT which defines a standard syntax for representing geometric objects such as points, lines, and polygons. In this form, the coordinate reference system (CRS) is not embedded in the WKT string itself; instead, it must be associated separately.  We use `building:hasCoordinateReference` for this purpose.

### Illustration 1

Buckingham Palace in London is within the postal code SW1A 1AA, this postal code can be represented by the WKT string "POLYGON((-0.14585516953221855 51.50239802582426,-0.13993285202733574 51.502130884799094,-0.140125971076408 51.50036771475792,-0.1426579763864666 51.49957960911972,-0.14585516953221855 51.50239802582426))". [^2]

[^2]: This shape is an approximation of the postal code as the precise coordinates are proprietary to the UK Post Office 

We show this in rdf turtle below:

```
{% include-markdown "../examples/illustration1.ttl" %}
```

You can see the boundary of the postal code (and other features) in the diagram below.

Notice how we use `building:epsg_4326`. EPSG is the European Petroleum Survey Group registry that assigns unique numeric identifiers to coordinate reference systems (CRSs), datums, projections, etc. In this case 4326 refers to WGS-84 which is the system describing latitude and longitude.

In `ies-building` we extend the concept of location in a few specific ways.

## Sites

We introduce `building:Site` as "a location that serves as the physical context for one or more buildings, structures, or related infrastructure.".  This is necessary in order to accommodate areas that contain multiple structures of interest.  

Being a subclass of `ies:Location` we can replace the more general `ies:Location` with `building:Site`. 

### Illustration 2

In illustration 2 below we have an assumed Buckingham Palace Site [^3] which as you can see from the diagram does not include the whole of the location that is identified by the postal code SW1 1AA; this precludes asserting that the location identified by the postal code SW1 1AA is `ies:isPartOf` the location of the Buckingham Palace Site.

[^3]:We are assuming the site consists of the gardens, the palace complex, and the Royal Mews.

![Buckingham Palace Site](assets/buckingham_site.png)

```
{% include-markdown "../examples/illustration2.ttl" %}
```

## Structures

![The real world is messy](assets/real-world.jpeg)

The real-world is messy and doesn't always fit into neat boxes.  In `ies-building` we provide classes and properties that when mixed and matched appropriately will provide sufficient semantic flexibility to meet most needs.

After we have a site, which is an `ies:Location`, we need to recognise structures at that site.  We define a structure as "An `ies:Entity` that is human-made, has a defined shape and stability and is meant to protect a region of space from atmospheric agents; a structure can exist in different states over time."

`ies-common` is a 4D ontology meaning that when we consider an individual we have to think about the various states that are part of it as well.  What can we say about the spatial nature of the structure?  We recommend that structures that are built in place and somewhat permanent (like a large building)[^4] be established as a structure in its location, while those are more temporally oriented (like a site office or mobile home) have the location established as a structure state.

[^4]:There are fringe cases of entire buildings being uprooted and placed as is in a new location.  One of the most famous is the original London Bridge, which was moved in 1968 to Lake Havasu City, Arizona, USA, where it was reconstructed and still stands today. It is a point of philosophical debate about whether that is the same bridge or a new bridge with the same name.  There are other examples of buildings being moved as a single building to a new location.  Pragmatism suggests we should ignore these marginal cases. 

### Illustration 3

We extend Illustration 2 with the Palace as follows:

```
{% include-markdown "../examples/illustration3.ttl" %}
```

Notice that we have to place it in both locations as we did not highlight the overlap between the two locations.

Let's now suppose, that they are a bit short of space at the palace and need a temporary park home to house some visitors.  Illustration 4 show how this would be expressed.

```
{% include-markdown "../examples/illustration4.ttl" %}
```

## Structure Footprints

The footprint the a structure 'casts' is very important. A structure, such as a building, has a footprint in two-dimensional space because its base occupies a defined area on the ground. This footprint represents the horizontal projection of the building’s outline — essentially the shape you would see if you looked straight down from above. It includes the boundaries of walls, columns, and other structural elements that meet the ground. In architectural and geographical terms, this 2D footprint is used to measure how much land the structure covers, helping in site planning, mapping, and understanding spatial relationships between built and open areas.

From our perspective, the footprint is a temporal aspect (state); a building can have alterations and additions that can change the shape on the ground. Say a building has an annex added to it. There are two states: before the annex is added, and afterwards.  Each instance (of the state) has its own "footprint".

### Illustration 5

The figure below shows the footprint of the palace in purple as at the time of writing.

![Palace Footprint](assets/palace-footprint.png)

This is shown in turtle below:

```
{% include-markdown "../examples/illustration5.ttl" %}
```

Notice that were this data in a rdf triple-store with a `geosparql` engine, we could deduce that the footprint shape is within both the postal code SW1 1AA and Buckingham Palace Site.  This is a shortcut as we should have defined the location.  We recommend in the case of structures we use this shortcut of saying "the structure is currently (ie has a state) represented by the footprint"; rather than the more wordy "the structure has a current state that is in a location represented by the footprint coordinates".  

## Space

In architecture, construction, and decorating, a space is a defined volume enclosed or framed by physical boundaries such as walls, floors, ceilings, and openings, shaped through form, function, light, and material to influence how people experience and interact within it.  In `ies-building` we use this definition "An `ies:Entity` that is a defined volume enclosed or framed by physical or theoretical boundaries; shaped through form, function, light, and material to influence how people experience and interact within it." [^4a]

[^4a]: Ifc defines space as "A space represents an area or volume bounded actually or theoretically. Spaces are areas or volumes that provide for certain functions within a building."

This gives us a construct with which to create logical units that are part of a structure and divide it up in some ways.

## Structure Units

Many buildings (structures) are sub-divided into smaller units.  In residential each unit typically houses a single household, in commercial each unit typically houses a single company.  The term we use in `ies-building` for this is structure unit: "the composite whole of one or more spaces".  A unit typically may have shared or auxiliary spaces that support the primary function of the unit.

The simplest way to understand this is that it is the unit that is rented or sold in real estate transactions.  This gives us a mechanism to split and recombine different units typical of the flexibility required for the changing needs within a single structure.  For example, a large house that is converted into four residential units and then subsequently two of them are recombined. [^5]

[^5]: When these units recombine they become new units and are state changes for the structure.

### Illustration 6

![37 Dury Road, Barnet](assets/Rays%20place%20composite.png)

In illustration 6, we pivot away from the Royal residence to a more likely scenario that we might want to record.  In the images above you see the facade of a structure located at 37 Dury Rd, Barnet EN5 5PU.  This property likely dates back to the late 19th century as a villa.  Sometime before 2008, it was converted into Residential Care Home.  In 2017 the Care Home went into administration.  The structure was then converted into a number of residential apartments.

```turtle
{% include-markdown "../examples/illustration6.ttl" %}
```

We are asserting, inter alia, that: Stage 1 is a state of the structure that had the structure unit, the Villa, as (the only) part of it, and the villa was used as a residential dwelling; Stage 2 is a state of the structure where the villa was used used for medical or health care; finally, Stage 3 is a state of the structure where it had four flats as part of it.  Of course the flats could subsequently be converted into another use, for example a doctors rooms. [^6] [^6a]

[^6]: We took a shortcut here by not calling out the separate states each flat as `building:ResidentialDwelling`.  The focus of this illustration is not detailed modelled of usage, rather we are illustrating the utility of differentiating between the structure and the structure unit.

[^6a]: While we use some classifications in this illustration, a detailed discussion of them are in a later section.

## Parts of Structure Units

Earlier we saw that structure units were made of spaces that are bounded volumes.  The boundaries of spaces are walls, floors, roofs, windows, etc.  We call these parts of structure units, built entities.

### Built Entities

Built entities are defined as something primarily intended to be incorporated into a structure, but may have all or part of its existence separate from any structure, like a garden wall.  The full list of sub classes of built entity are set out in the Appendix. [^7]

[^7]: The list is based on the analysis of the Ordnance Survey Geographic Data Buildings data product.

In this guide we illustrate the core concepts with built walls, and access points. All the other classes and examples are held over to later chapters.

#### Walls and Sections of a Wall

The image below shows the google street view from the front of two sample buildings.

![Front of 53 Woodbine and Napoleon's Landing](assets/DefiningAWall.png)

In the upper image we see the front of an apartment building.  It could be argued from the image that the front of the building consists of a number of walls as there are clear concrete separators between each storey.  In this sort of construction, the skeleton is cast for the whole building and then the walls are built between them. [^8] It is more difficult to argue that there is a separate wall in front of each flat/apartment on each storey.  We would rather create sections of the wall that are the boundaries of each flat.

[^8]: Of course we may not care about that based on the level of detail we are trying to convey.  We are not trying to recreate the engineering artifacts, we merely need as much precision as necessary for our specific use case.  

In the case of the lower panel, the wall between units 51 and 53 also have some nuance.  Is it one wall with each unit sharing a section of it, or do we regard them as separate walls?  Ultimately, is a question of modelling at an appropriate level of grain.

#### Illustration 7

In illustration 7, we focus on the case where we have one wall shared between structure units.

```turtle
{% include-markdown "../examples/illustration7.ttl" %}
```

### Access Points

We now illustrate how to record the various points of access into a site, structure, or structure unit.  In the image below we see a station parking lot, with two access points: a ramp and a set of stairs.

![Access to a Station](assets/station-access.png)

#### Illustration 8

```turtle
{% include-markdown "../examples/illustration8.ttl" %}
```

Notice how we record the access points as part of the current state of the station, as access points can change over time.

In the balance of the guide we will delve into more details into the extent and usage of the building extension.
