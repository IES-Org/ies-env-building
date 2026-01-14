# building:OSID

**Label(s):** OSID

**Comment(s):**
- An `ies:GeoIdentity` that is the persistent unique identifier assigned by Ordnance Survey UK to a real-world geographic feature within its authoritative datasets, such as the OS MasterMap Topography Layer. An OSID enables the consistent referencing of a feature over time, even if its geometry or attributes change. It is assigned when the feature is first captured in the dataset and remains in place until the feature is removed.

## rdf:type

- rdfs:Class

## rdfs:subClassOf

- ies:GeoIdentity

## skos:note

- "OSIDs are used internally within Ordnance Survey products and APIs to ensure consistency across dataset updates. 
    While some OSIDs appear in open datasets (such as certain linked data resources), many originate from licensed datasets like OS MasterMap and are not directly searchable in public web maps."@en-gb

## skos:seeAlso

- ns5:mastermap-topography

![Generated Diagram](cbd_diagrams/building_OSID_cbd.png)

[Return to Index](INDEX.md)