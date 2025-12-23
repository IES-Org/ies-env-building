# building:Envelope

**Label(s):** Envelope

**Comment(s):**
- An `ies-ext:ArtificialFeature` that is the physical boundary separating the internal Spaces of a Building or BuildingUnit from the external environment or from adjacent spaces. An Envelope is composed of various built elements including Walling, Roofing, Flooring, Flooring-CeilingWork, Glazing, and DoorWork, which are related to the Envelope using `ies:isPartOf`. An Envelope defines the thermal, acoustic, and weather boundary of the enclosed space. Every Building has an Envelope; every BuildingUnit within a Building also has its own Envelope. These Envelopes may intersect (represented using ies:Crossing), particularly where BuildingUnits share party walls or where exterior walls of a BuildingUnit are also part of the Building's Envelope

## ies:powertype

- building:ClassOfEnvelope

## rdf:type

- rdfs:Class

## rdfs:subClassOf

- ies-ext:ArtificialFeature

![Generated Diagram](cbd_diagrams/building_Envelope_cbd.png)

[Return to Index](INDEX.md)