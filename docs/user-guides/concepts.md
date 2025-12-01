# Core Concepts

`ies-building` extends the main `ies-common` ontology with concepts specific to human-made structures placed on earth.  The initial use case was Energy Performance Certificates (EPC) for private dwellings. This has been extended to cover commercial EPCs and ongoing development will extend the ontology for additional use cases, e.g. Emergency Planning.  Importantly every concept (class or property) is grounded in a higher-level `ies-common` class or property.  This ensures interoperability at the higher levels across *all* domain ontologies.

Where it makes sense, some of the sample data can be directly expressed in `ies-common` classes or properties.  It is therefore essential to have a good working knowledge of `ies-common` itself, before continuing here.  See [Introduction to IES](https://github.com/IES-Org/ont-ies/blob/main/v4.3/Supporting-Documents/20201214-Introduction%20to%20IES%20OFFICIAL.pdf).

## 4D in a nutshell

IES is a four dimensional (4D) extensional ontology; meaning that the primary identity of a thing is its extent in spacetime; if two named things occupy the same physical space at the same time, then they are the same thing. (Introduction to IES - pg 18).  Detailed examples of 4D modelling can be found in the Introduction document above.

In `ies-building` we follow IES patterns.  This means that most thing we come across will be an element that exists in space and time, or a classification of an element. 

## Location

Most of the things of concern in this extension are based on Location; which IES defines as "An Entity that is a geographic place which specifies a point or an area on the Earth's surface or elsewhere.".  Consider the turtle snippet below:

```turtle
@prefix ies: <http://ies.data.gov.uk/ontology/ies4#> .
@prefix ex: <http://example.com/> .

ex:MyCar a ies:Vehicle .

ex:London a ies:Location .

ex:MyCarInLondon a ies:State ;
    ies:isStateOf ex:MyCar ;
    ies:inLocation ex:London .
```

Here we are asserting that `ex:London` is an `ies:Location` and that there is an `ies:State` of `ex:MyCar` when it is `ies:inLocation ex:London`.[^1]

[^1]: As an `rdfs:subPropertyOf ies:isPartOf`, we are in fact asserting for the duration of that State, we can consider `ex:MyVehicle ies:isPartOf ex:London`.

The IES recommended pattern is to consistently refer to the location and then recognising individuals (entities) at that location.

## Representation and Identity

`ies-common` additionally provides for different representations, that is "representations of things in the real world, for example, an identifier used for a Person".  

Significant, for our purposes, are those representations that are used as identifiers "a representation that is used to refer to something (its name) that is unique in some context".  Obvious identifiers in `ies-common` that we care about are those that are geo identities (A unique Identifier attributed to the respective Location) like postal code, ordnance survey grid reference, and address. 

## Geo Representation

While we can never know, with infinite precision and accuracy, the real-world position of a Thing in spacetime, it is convenient and useful to have approximations in geospatial terms using some Coordinate Reference System (CRS). To do this, from v4.4 onwards, `ies-common` has been adapted to be fully compatible with [geoSparql](https://www.ogc.org/standards/geosparql/).  This adaptation facilitates interoperability with geographic information systems (GIS).  The three most common geo representations are GeoJSON (a JSON-based format for encoding a variety of geographic data structures), GML (Geography Markup Language, an XML grammar for expressing geographical features), and ISO19125-WKT (Well-Known Text, a text markup language for representing vector geometry objects).

We recommend WKT as many GIS extensions of modern data bases and rdf triple stores have built in processing for WKT. This support is grounded in the OGC Simple Features standard, which defines a common geometry model along with standardised text and binary encodings (WKT and WKB). Just as importantly, it specifies a set of spatial predicates—such as ST_Intersects, ST_Within, ST_Contains, and ST_Touches—for evaluating topological relationships, and spatial functions—such as ST_Buffer, ST_Union, ST_Distance, and ST_Centroid—for geometric computation and analysis. Because most spatially-enabled data stores implement this standard, WKT can be imported and then used directly in queries that combine storage, retrieval, and advanced spatial reasoning.

There are also GeoSPARQL-enabled RDF triple stores (e.g., GraphDB, Stardog, Apache Jena) that can evaluate spatial predicates like geof:sfWithin, geof:sfIntersects, and geof:distance on WKT literals, making spatial reasoning possible in semantic queries.

Readers should review the relevant sections of IES V4.4 documentation for the details.  Here we illustrate using WKT strings in our setting.

### Illustration 1

Buckingham Palace in London is within the postal code SW1A 1AA, this postal code can be represented by the WKT string "POLYGON((-0.14585516953221855 51.50239802582426,-0.13993285202733574 51.502130884799094,-0.140125971076408 51.50036771475792,-0.1426579763864666 51.49957960911972,-0.14585516953221855 51.50239802582426))". [^2]

[^2]: This shape is an approximation of the postal code as the precise coordinates are proprietary to the UK Post Office 

We show this in rdf turtle below:

```
{% include-markdown "../examples/illustration1.ttl" %}
```

You can see the boundary of the postal code (and other features) in the diagram of illustration 2 below.

Notice how we include in the WKT string the reference to the appropriate coordinate reference system that is to be used to interpret the coordinates that follow.

## Extending `ies:Location`

In `ies-building` we extend the concept of location in a few specific ways.  These are introduced in the diagram below:

![artificial features basic](assets/artificial_feature_basic.png)

We add a few classes using the `ies-ext` namespace as we expect these to be suggested for inclusion into `ies-common`.  First, we add `ies-ext:ArtificialFeature` as a complement to `ies:GeographicFeature`, the distinction being that `ies:GeographicFeature` consists of naturally occurring features, while `ies-ext:ArtificialFeature` consists of human-made features. We define it as: "An `ies:Location` that is human-made and is substantially at rest with respect to some frame of reference, usually the earth."  To this we add `ies-ext:Site` and `ies-ext:Space` as sibling classes.

## Sites

We introduce `ies-ext:Site` as "An `ies:Location`that is the total extent of a defined property, parcel, or facility".

### Illustration 2

In illustration 2 below we show an approximate Buckingham Palace Site [^3] which as you can see from the diagram does not include the whole of the location that is identified by the postal code SW1 1AA; this precludes asserting that the location identified by the postal code SW1 1AA is `ies:isPartOf` the location of the Buckingham Palace Site.

[^3]:We are assuming the site consists of the gardens, the palace complex, and the Royal Mews.

![Buckingham Palace Site](assets/buckingham_site.png)

```
{% include-markdown "../examples/illustration2.ttl" %}
```

## Space

An `ies-ext:Space` is defined as "An `ies:Location` that is region of space-time providing functions within, or associated with, a `Building` or `Site`.  In illustration 2a we highlight how we would assert that the Buckingham Palace Garden is part of the Buckingham Palace Site.

### Illustration 2a

```
{% include-markdown "../examples/illustration2a.ttl" %}
```

## ArtificialFeatures

![The real world is messy](assets/real-world.jpeg)

The real-world is messy and doesn't always fit into neat boxes.  In `ies-building` we provide classes and properties that when mixed and matched appropriately will provide sufficient semantic flexibility to meet most needs.

`ies-ext:ArtificialFeature` introduced earlier is the main class for expressing these ideas.  Here we mainly concern ourselves with buildings, building units, and the envelopes that enclose them.  This basic arrangement is shown in the diagram below.

![Building Basic](assets/building_basic.png)

There are many other sub classes of `ies-ext:ArtificialFeature` that are not show here and discussed in later sections.

## Buildings

We define an `building:Building` as "An `ies:ArtificialFeature` that is a permanent or semi-permanent constructed structure with walls and a roof, intended for human occupation, use, or shelter".

### Illustration 3

We extend Illustration 2 with the palace as follows:

```
{% include-markdown "../examples/illustration3.ttl" %}
```

Notice that we have to place it in both locations[^3a] as we did not explicitly identify the overlap between the two locations.

[^3a]: While `ies` has a specialised property `ies:inLocation`, we recommend using the more general super property `ies:isPartOf`.

## Building Footprints

The footprint the a building 'casts' is very important. A building has a footprint in two-dimensional space because its base occupies a defined area on the ground. This footprint represents the horizontal projection of the building’s outline — essentially the shape you would see if you looked straight down from above. It includes the boundaries of walls, columns, and other structural elements that meet the ground. In architectural and geographical terms, this 2D footprint is used to measure how much land the structure covers, helping in site planning, mapping, and understanding spatial relationships between built and open areas.

From our perspective, the footprint is a temporal aspect (state); a building can have alterations and additions that can change the shape on the ground. Say a building has an annex added to it. There are two states: before the annex is added, and afterwards.  Each instance (of the state) has its own "footprint".

### Illustration 4

The figure below shows the footprint of the palace in purple as at the time of writing.

![Palace Footprint](assets/palace-footprint.png)

This is shown in turtle below:

```
{% include-markdown "../examples/illustration4.ttl" %}
```

Notice that were this data in a rdf triple-store with a `geosparql` engine, we could deduce that the footprint shape is within both the postal code SW1 1AA and Buckingham Palace Site.  

## Architectural Space

The definition of `ies-ext:Space` was introduced earlier and illustrated through the example of Buckingham Palace Gardens.  In architecture, construction, and decorating, a space is a defined volume enclosed or framed by physical boundaries such as walls, floors, ceilings, and openings, shaped through form, function, light, and material to influence how people experience and interact within it.  IFC (International Foundation Classes) defines space as "A space represents an area or volume bounded actually or theoretically. Spaces are areas or volumes that provide for certain functions within a building."

We simply use `ies-ext:Space` for this.

### Illustration 5

In illustration 5 we represent the King's Gallery which is part of the palace.

```
{% include-markdown "../examples/illustration5.ttl" %}
```

## Building Units

Many buildings are sub-divided into smaller units.  In residential, each unit typically houses a single household, in commercial each unit typically houses a single company.  The term we use in `ies-building` for this is `building:BuildingUnit`: "An `ies:ArtificialFeature` that is a discrete, functionally independent subdivision of a `building:Building` capable of separate occupation or use".

The simplest way to understand this is that it is the unit that is rented or sold in real estate transactions.  This gives us a mechanism to split and recombine different units typical of the flexibility required for the changing needs within a single structure.  For example, a large house that is converted into four residential units and then subsequently two of them are recombined. [^5]

[^5]: When these units recombine they become new units and are state changes for the building.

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
