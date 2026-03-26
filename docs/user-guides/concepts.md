# Core Concepts

`ies-env-building` extends the main `ies-common` ontology with concepts specific to human-made structures placed on earth.  The initial use case was Energy Performance Certificates (EPC) for private dwellings. This has been extended to cover commercial EPCs and ongoing development will extend the ontology for additional use cases, e.g. Emergency Planning.  Importantly every concept (class or property) is grounded in a higher-level `ies-common` class or property.  This ensures interoperability at the higher levels across *all* domain ontologies.

Where it makes sense, some of the sample data can be directly expressed in `ies-common` classes or properties.  It is therefore essential to have a good working knowledge of `ies-common` itself, before continuing here.  See [Introduction to IES](https://github.com/IES-Org/ont-ies/blob/main/docs/user-guides/introduction.md).

---

## Table of Contents

- [4D in a nutshell](#4d-in-a-nutshell)
- [Location](#location)
- [Representation and Identity](#representation-and-identity)
- [Geo Representation](#geo-representation)
  - [Illustration 1](#illustration-1)
- [Extending `ies:Location`](#extending-ieslocation)
- [Sites](#sites)
  - [Illustration 2](#illustration-2)
- [Space](#space)
  - [Illustration 2a](#illustration-2a)
- [ArtificialFeatures](#artificialfeatures)
- [Buildings](#buildings)
  - [Illustration 3](#illustration-3)
- [Building 2 Dimensional Representations](#building-2-dimensional-representations)
  - [Illustration 4](#illustration-4)
- [Building Units](#building-units)
  - [Illustration 6](#illustration-6)
- [Envelopes](#envelopes)
  - [Walling](#walling)
    - [Illustration 7](#illustration-7)
- [Structure](#structure)

---

## 4D in a nutshell

IES is a four dimensional (4D) extensional ontology; meaning that the primary identity of a thing is its extent in spacetime; if two named things occupy the same physical space at the same time, then they are the same thing. See [Introduction to IES - pg 18](https://github.com/IES-Org/ont-ies/blob/main/docs/user-guides/introduction.md#space--time).  Detailed examples of 4D modelling can be found in the Introduction document above.

In `ies-env-building` we follow IES patterns.  This means that most things we come across will be an element that exists in space and time, or a classification of an element.

## Location

Most of the things of concern in this extension are based on Location; which IES defines as "An Entity that is a geographic place which specifies a point or an area on the Earth's surface or elsewhere.".  Consider the turtle snippet below:

```turtle
@prefix ies: <http://informationexchangestandard.org/ont/ies/common/> .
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

`ies-common` additionally provides for different representations, that is representations of things in the real world, for example, an identifier used for a Person.

Significant, for our purposes, are those representations that are used as identifiers "a representation that is used to refer to something (its name) that is unique in some context".  Obvious identifiers in `ies-common` that we care about are those that are geo identities (A unique Identifier attributed to the respective Location) like postal code, ordnance survey grid reference, and address.

## Geo Representation

While we can never know, with infinite precision and accuracy, the real-world position of a Thing in spacetime, it is convenient and useful to have approximations in geospatial terms using some Coordinate Reference System (CRS). To do this, from v4.4 onwards, `ies-common` has been adapted to be fully compatible with [geoSparql](https://www.ogc.org/standards/geosparql/).  This adaptation facilitates interoperability with geographic information systems (GIS).  The three most common geo representations are:

- GeoJSON (a JSON-based format for encoding a variety of geographic data structures)
- GML (Geography Markup Language, an XML grammar for expressing geographical features)
- ISO19125-WKT (Well-Known Text, a text markup language for representing vector geometry objects).

WKT can be particularly effective as many GIS extensions of modern databases and RDF triple stores have built-in processing for WKT. This support is grounded in the OGC Simple Features standard, which defines a common geometry model along with standardised text and binary encodings (WKT and WKB). Just as importantly, it specifies a set of spatial predicates—such as ST_Intersects, ST_Within, ST_Contains, and ST_Touches—for evaluating topological relationships, and spatial functions—such as ST_Buffer, ST_Union, ST_Distance, and ST_Centroid—for geometric computation and analysis. Because most spatially-enabled data stores implement this standard, WKT can be imported and then used directly in queries that combine storage, retrieval, and advanced spatial reasoning.

There are also GeoSPARQL-enabled RDF triple stores (e.g., GraphDB, Stardog, Apache Jena) that can evaluate spatial predicates like geof:sfWithin, geof:sfIntersects, and geof:distance on WKT literals, making spatial reasoning possible in semantic queries.

Readers should review the [relevant sections of IES documentation](https://github.com/IES-Org/ont-ies/blob/main/docs/user-guides/introduction.md#representation) for the details.  Here we illustrate using WKT strings in our setting.

### Illustration 1

Buckingham Palace in London is within the postal code SW1A 1AA, this postal code can be represented by the WKT string "POLYGON((-0.14585516953221855 51.50239802582426,-0.13993285202733574 51.502130884799094,-0.140125971076408 51.50036771475792,-0.1426579763864666 51.49957960911972,-0.14585516953221855 51.50239802582426))". [^2]

[^2]: This shape is an approximation of the postal code as the precise coordinates are proprietary to the UK Post Office
    
We show this in rdf turtle below:

```
{% include-markdown "../examples/illustration1.ttl" %}
```

[Link](../examples/illustration1.ttl)

You can see the boundary of the postal code (and other features) in the diagram of illustration 2 below.

Notice how we include in the WKT string the reference to the appropriate coordinate reference system that is to be used to interpret the coordinates that follow.

## Extending `ies:Location`

In `ies-env-building` we extend the concept of location in a few specific ways.  These are introduced in the diagram below:

![artificial features basic](../diagrams/rendered/artificial_feature_basic.png)

We add a few classes to `ies-common`.  First, we add `ies:ArtificialFeature` as a complement to `ies:GeographicFeature`, the distinction being that `ies:GeographicFeature` consists of naturally occurring features, while `ies:ArtificialFeature` consists of human-made features. We define it as: "An `ies:Location` that is human-made and is substantially at rest with respect to some frame of reference, usually the earth."  To this we add `ies:Site` and `ies:Space` as sibling classes.

## Sites

We introduce `ies:Site` as "An `ies:Location`that is the total extent of a defined property, parcel, or facility".

### Illustration 2

In illustration 2 below we show an approximate Buckingham Palace Site [^3] which as you can see from the diagram does not include the whole of the location that is identified by the postal code SW1 1AA; this precludes asserting that the location identified by the postal code SW1 1AA is `ies:isPartOf` the location of the Buckingham Palace Site.

[^3]: We are assuming the site consists of the gardens, the palace complex, and the Royal Mews.
    
![Buckingham Palace Site](../diagrams/rendered/buckingham_site.png)

<!-- assets/buckingham_site.png) -->

```
{% include-markdown "../examples/illustration2.ttl" %}
```

[Link](../examples/illustration2.ttl)

## Space

An `ies:Space` is defined as "An `ies:Location` that is a region of space-time providing functions within, or associated with, a `Building` or `Site`.  In illustration 2a we highlight how we would assert that the Buckingham Palace Garden is part of the Buckingham Palace Site.

### Illustration 2a

```
{% include-markdown "../examples/illustration2a.ttl" %}
```

[Link](../examples/illustration2a.ttl)

## ArtificialFeatures

![The real world is messy](../diagrams/rendered/real-world.jpeg)

The real-world is messy and doesn't always fit into neat boxes.  In `ies-env-building` we provide classes and properties that when mixed and matched appropriately will provide sufficient semantic flexibility to meet most needs.

`ies:ArtificialFeature` introduced earlier is the main class for expressing these ideas.  Here we mainly concern ourselves with buildings, building units, and the envelopes that enclose them.  This basic arrangement is shown in the diagram below.

![Building Basic](../diagrams/rendered/building_basic.png)

There are many other sub classes of `ies:ArtificialFeature` that are not shown here and discussed in later sections.

## Buildings

We define a `building:Building` as "An `ies:ArtificialFeature` that is a permanent or semi-permanent construction with walls and a roof, intended for human occupation, use, or shelter".

### Illustration 3

We extend Illustration 2 with the palace as follows:

```
{% include-markdown "../examples/illustration3.ttl" %}
```

[Link](../examples/illustration3.ttl)

Notice that we have to place it in both locations as we did not explicitly identify the overlap between the two locations; we would use `ies:Crossing` for that.

## Building 2 Dimensional Representations

The footprint a building 'casts' is very important, as it is a frequently used representation of a building in 2D mapping applications. This footprint represents the shape you would see if you looked straight down from above. It includes the boundaries of walls, columns, and other structural elements that meet the ground. In architectural and geographical terms, this 2D footprint is used to measure how much land the structure covers, helping in site planning, mapping, and understanding spatial relationships between built and open areas.

From our perspective, the footprint is a temporal aspect (states); a building can have alterations and additions that can change the shape on the ground. Say a building has an annex added to it. There are two states: before the annex is added, and afterwards.  Each instance (of the state) has its own "footprint".

### Illustration 4

The figure below shows the footprint of the palace in purple as at the time of writing.

![Palace Footprint](../diagrams/rendered/palace-footprint.png)

This is shown in turtle below:

```
{% include-markdown "../examples/illustration4.ttl" %}
```

[Link](../examples/illustration4.ttl)

Notice that were this data in a rdf triple-store with a `geosparql` engine, we could deduce that the footprint shape is within both the postal code SW1 1AA and Buckingham Palace Site.

## Building Units

Many buildings are sub-divided into smaller units.  In residential, each unit typically houses a single household, in commercial each unit typically houses a single company.  The term we use in `ies-env-building` for this is `building:BuildingUnit`: "An `ies:ArtificialFeature` that is a discrete, functionally independent subdivision of a `building:Building` capable of separate occupation or use".

The simplest way to understand this is that it is the unit that is rented or sold in real estate transactions.  This gives us a mechanism to split and recombine different units typical of the flexibility required for the changing needs within a single structure.  For example, a large house that is converted into four residential units and then subsequently two of them are recombined. [^5]

[^5]: When these units recombine they become new units and are state changes for the building.
    
### Illustration 6

![37 Dury Road, Barnet](../diagrams/rendered/Rays%20place%20composite.png)

In illustration 6, we pivot away from the Royal residence to a more likely scenario that we might want to record.  In the images above you see the facade of a structure located at 37 Dury Rd, Barnet EN5 5PU.  In 2008, it was operating as a Residential Care Home.  In 2020 it was under construction for a conversion programme.  By 2024 the structure consisted of four residential apartments.

```turtle
{% include-markdown "../examples/illustration6.ttl" %}
```

[Link](../examples/illustration6.ttl)

![Illustration 6](../diagrams/rendered/illustration6_diagram.png)

Notice the use of `ies:successorTo` to give the order of the states of the building from Care Home to Residential Units.

In this illustration we do not work with classes like "care home" or "residential dwelling".  These details are provided later in the section on classification.  This means that in the example above, the triples

```
@prefix building: <http://informationexchangestandard.org/ont/ies/env/building/> .
@prefix ex: <http://example.com/> .

ex:DuryCareHome a building:Building .
ex:DuryResidential a building:Building .
```

would be replaced with the appropriate classifications.

## Envelopes

The envelope of a building or building unit refers to the collection of physical elements that separate its interior from the external environment. It typically includes walls, roofs, floors, windows, doors, and other enclosing components that together regulate heat flow, air movement, moisture transfer, and acoustic performance. As a core concept in energy assessment and building physics, the envelope defines the thermal and environmental boundaries within which comfort and efficiency are managed.  The envelope is always in reference to either the building or the building unit.  Consider our earlier example.

```
{% include-markdown "../examples/illustration6a.ttl" %}
```

[Link](../examples/illustration6a.ttl)

The envelope of The ground floor flat is different from the envelope of the whole building.  This is shown in illustration 6a below:

![Illustration 6a](../diagrams/rendered/illustration6a_diagram.png)

In `ies-env-building` we define `building:Envelope` as "An `ies:ArtificialFeature` that is the physical boundary separating the internal Spaces of a Building or BuildingUnit from the external environment or from adjacent spaces. An Envelope is composed of various built elements including Walling, Roofing, Flooring, Flooring-CeilingWork, Glazing, and DoorWork[^6], which are related to the Envelope using `ies:isPartOf`".

[^6]: We prefer the terms walling, roofing, etc to wall, roof, etc because these classes represent envelope components in aggregate, where the number and arrangement of individual walls, roofs, or floors is unknown. This allows us to describe properties at this aggregate level (e.g., "the walling has cavity insulation") rather than for specific walls.
    
We focus on `building:Walling` below, but the same approach applies directly to the other classes that are components of a `building:Envelope`

### Walling

The image below shows the google street view from the front of two sample buildings.

![Front of 53 Woodbine and Napoleon's Landing](../diagrams/rendered/DefiningAWall.png)

In the upper image we see the front of an apartment building.  It could be argued from the image that the front of the building consists of a number of walls as there are clear concrete separators between each storey.  In this sort of construction, the skeleton is cast for the whole building and then the walls are built between them. [^8] It is more difficult to argue that there is a separate wall in front of each flat/apartment on each storey.

[^8]: Of course we may not care about that based on the level of detail we are trying to convey.  We are not trying to recreate the engineering artifacts, we merely need as much precision as necessary for our specific use case.
    
In the case of the lower panel, the wall between units 51 and 53 also have some nuance.

#### Illustration 7

In illustration 7, we focus on the case where we have parts of one wall that are shared between building units.

```turtle
{% include-markdown "../examples/illustration7.ttl" %}
```

[Link](../examples/illustration7.ttl)

![Illustration 7](../diagrams/rendered/illustration7_diagram.png)

Notice that the shared wall is part of each unit's envelope and the larger wall which is in turn part of the terrace.

`ies:isPartOf` is transitive; which means that the shared wall is ultimately part of the overall terrace as well.  We can control the level of granularity by leveraging transitivity.

## Structure

We define `ies:Structure` as "An `ies:Entity` that maintains coherent form and exhibits structural integrity".  There are a number of situations where even an `ies:GeographicFeature` will also be an `ies:Structure`, for example a hillside that we rely on to provide protection from weather conditions.  In particular, various `ies:StructureStates` need the same or similar risk classifications as `ies:ArtificialFeature`s.

The diagram below shows the basic layout of `ies:Structure`.

![Structure](../diagrams/rendered/structure_basic.png)

In the next section we will elaborate on the many ways in which we can classify the classes we have discussed so far further enriching our ability to document buildings.
