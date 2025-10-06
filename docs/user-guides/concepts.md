# Core Concepts

`ies-building` extends the main `ies` ontology with concepts specific to human-made structures placed on earth.  It also pays specific attention to the energy performance of those structures.  Importantly every concept (class or property) is grounded in a higher-level `ies` class or property.  This ensures interoperability at the higher levels across *all* domain ontologies.

Where it makes sense, some of the sample data can be directly expressed in `ies` classes or properties.  It is therefore essential to have a good working knowledge of `ies` itself, before continuing here.

## 4D in a nutshell

`ies` is a four dimensional (4D) ontology; meaning that the primary identity of an object is via its position in space and time.  The idea is that two individuals (entities) occupying the same physical space at the same time have to be the same individual.  

## Location

`ies` defines a location as "An Entity that is a geographic place which specifies a point or an area on the Earth's surface or elsewhere." It goes on to set up a number of sub-classes to accommodate certain additional concepts: for example, "map grid area: A Location whose area is specified by a grid on a map", and "point on earth surface: A Location that is a point on the surface of the WGS84 [^1] spheroid".

[^1]: WGS84 (World Geodetic System 1984) is the global reference coordinate system used for GPS and mapping, defining Earth’s shape, orientation, and a standard latitude-longitude-altitude framework.

## Representation and Identity

`ies` additionally provides for different representations, that is "representations of things in the real world, for example, an identifier used for a Person".  

Significant, for our purposes, are those representations that are used as identifiers "a representation that is used to refer to something (its name) that is unique in some context".  Obvious identifiers in `ies` that we care about are those that are geo identities (A unique Identifier attributed to the respective Location) like postal code, ordnance survey grid reference, and address. 

These geo identities are often used loosely, "The postal code of my house is SW1A 1AA".  That is a shorthand for "my house is the building in the location identified by the postal code SW1A 1AA".  We recommend consistently referring to the location and then recognizing individuals (entities) at that location.

## Geo Representation

Further, `ies` sets out a special category of representation for locations: geo representation.  These provide interoperability with geographic information systems (GIS).  The three most common are GeoJSON (a JSON-based format for encoding a variety of geographic data structures), GML (Geography Markup Language, an XML grammar for expressing geographical features), and ISO19125-WKT (Well-Known Text, a text markup language for representing vector geometry objects).

We recommend WKT as many GIS extensions of modern data bases and rdf triple stores have built in processing for WKT. This support is grounded in the OGC Simple Features standard, which defines a common geometry model along with standardized text and binary encodings (WKT and WKB). Just as importantly, it specifies a set of spatial predicates—such as ST_Intersects, ST_Within, ST_Contains, and ST_Touches—for evaluating topological relationships, and spatial functions—such as ST_Buffer, ST_Union, ST_Distance, and ST_Centroid—for geometric computation and analysis. Because most spatially-enabled data stores implement this standard, WKT can be imported and then used directly in queries that combine storage, retrieval, and advanced spatial reasoning.

There are also GeoSPARQL-enabled RDF triple stores (e.g., GraphDB, Stardog, Apache Jena) that can evaluate spatial predicates like geof:sfWithin, geof:sfIntersects, and geof:distance on WKT literals, making spatial reasoning possible in semantic queries.

## Coordinate Reference Systems

There is a need to be able to state precisely where something is at some point in time.  In the building data, this is usually with reference to some coordinate reference system, which we introduce here as "A defined coordinate system with an associated reference frame for interpreting coordinates".  Notable examples, are latitude and longitude *together with its reference system*; the ordnance survey grid of eastings and northings; or more mundanely, the single glazed window is the one that is two metres from the top and 4 meters from the left of that wall.  

`ies` uses 19125-WKT which defines a standard syntax for representing geometric objects such as points, lines, and polygons. In this form, the coordinate reference system (CRS) is not embedded in the WKT string itself; instead, it must be associated separately.  We use the `building:hasCoordinateReference` for this purpose.

### Illustration 1

Buckingham Palace in London is within the postal code SW1A 1AA, this postal code can be represented by the WKT string "POLYGON((-0.14585516953221855 51.50239802582426,-0.13993285202733574 51.502130884799094,-0.140125971076408 51.50036771475792,-0.1426579763864666 51.49957960911972,-0.14585516953221855 51.50239802582426))". [^2]

[^2]: This shape is an approximation of the postal code as the precise coordinates are proprietary to the UK Post Office 

We show this in rdf turtle below:

```
{% include-markdown "../examples/illustration1.ttl" %}
```

Notice how we use `building:epsg_4326`. EPSG is the European Petroleum Survey Group registry that assigns unique numeric identifiers to coordinate reference systems (CRSs), datums, projections, etc. In this case 4326 refers to WGS-84 which is the system describing latitude and longitude.

In `ies-building` we extend the concept of location in a few specific ways.

## Sites

We introduce `building:Site` as "a location that is the total extent of a defined property, parcel (of land), or facility".  This is necessary in order to accommodate areas that contain multiple structures of interest.  

Being a subclass of `ies:Location` we can replace the less expressive `ies:Location` with `building:Site`. 

### Illustration 2

In illustration 2 below we have an assumed Buckingham Palace Site [^3] which as you can see from the diagram does not include the whole of the location that is identified by the postal code SW1 1AA; this precludes asserting that the location identified by the postal code SW1 1AA is `ies:isPartOf` the location of the Buckingham Palace Site.

[^3]:We are assuming the site consists of the gardens, the palace complex, and the Royal Mews.

![Buckingham Palace Site](assets/buckingham_site.png)

```
{% include-markdown "../examples/illustration2.ttl" %}
```

## Structures

![The real world is messy](assets/real-world.jpeg)

The real-world is messy and doesn't always fit into neat boxes.  In `ies-building` we have attempted to provide features that when mixed and matched appropriately will provide sufficient semantic flexibility to meet most needs.

After we have a site, which is an `ies:Location`, we need to recognize structures at that site.  We define a structure as "An `ies:Entity` that is human-made, has a defined shape and stability and is meant to protect a region of space from atmospheric agents; a structure can exist in different states over time."

`ies` is a 4D ontology meaning that when we consider an individual we have to think about the various states that are part of it as well.  What can we say about the spatial nature of the structure?  We recommend that structures that are built in place and somewhat permanent (like a large building)[^4] be established as a structure in its location, while those are more temporally oriented (like a site office or mobile home) have the location established as a structure state.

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

From our perspective, the footprint is a temporal aspect (state); a building can have alterations and additions that can change the shape on the ground.  

### Illustration 5

The figure below shows the footprint of the palace in purple as at the time of writing.

![Palace Footprint](assets/palace-footprint.png)

This is shown in turtle below:

```
{% include-markdown "../examples/illustration5.ttl" %}
```

Notice that were this data in a rdf triple-store with a `geosparql` engine, we could deduce that the footprint shape is within both the postal code SW1 1AA and Buckingham Palace Site.  This is a shortcut as we should have defined the location.  We recommend in the case of structures we use this shortcut of saying "the structure is currently (ie has a state) represented by the footprint"; rather than the more wordy "the structure has a current state that is in a location represented by the footprint coordinates".  

## Structure Units

## Measuring Energy Performance

## Parts of Structure Units