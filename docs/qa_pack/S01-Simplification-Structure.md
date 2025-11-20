# Simplification proposals around `building:Structure`

In qa_pack/01-Identifier, we set out a rational the design of `building:Structure`, `building:Space`, and `building:StructureUnit`.  This is recapped below:

## Recap

IES 4.3 has `ies:RealEstate` which is both an `ies:Location` and `ies:Asset`.  The as-is extract for this is shown in the figure below:

![Real Estate As-Is](../../assets/images/generated/png/RealEstateAsIs.png)

We identified two issues with this.  Not all buildings meet the requirement to be both permanently located and available for sale as suggested by the definition of `ies:RealEstate` *"A Location (and an Asset) that has been defined or constructed for the purpose of ownership"*.  Also, some of our sample data clearly related to parts of a building (like a flat or maisonette within a larger building).

Our solution to this is to recommend a new `rdfs:subClassOf ies:Entity`, `building:Structure`.  `building:Structure` is defined more generally as *"An `ies:Entity` that is human-made, has a defined shape and stability and is meant to protect a region of space from atmospheric agents; a structure can exist in different states over time.  The `building:Space` that is enclosed by a structure is often divided into smaller ``building:Space``s by various arrangement of ``building:BuiltElement``s."*.  This more general entity allows us to accommodate many different configurations and purposes, including mobile homes, sites offices etc.

As the requirements shifted and evolved,various inconsistencies of definition and use emerged.  We highlight these before recommending a solution.

## Observations

### `building:BuiltEntity`

```turtle
building:BuiltEntity a rdfs:Class ;
    rdfs:label "Built Entity" ;
    rdfs:comment "An `ies:Entity` that is primarily intended to be incorporated into a `building:Structure`, but may have all or part of its existence separate from any `building:Structure`.  A BuiltEntity can exist in various states over time." ;
    skos:example "Floor", "Wall", "Roof", "Gate" ;
    rdfs:seeAlso <https://search.bsdd.buildingsmart.org/uri/buildingsmart/ifc/4.3/class/IfcBuiltElement> ;
    rdfs:subClassOf building:BuiltEntityState,
        ies:Entity .
```

**Current Definition:** "An Entity that is primarily intended to be incorporated into a Structure, but may have all or part of its existence separate from any Structure."

**Problem:** Logical inconsistency - "primarily intended" vs. "may exist entirely separately"

**Recommendation:** We suggest changing the definition to "An Entity, made from typical building material, that is part of a structure, or has a separate existence.  For example, walls, gates, doors, etc".

### `building:Structure`

```turtle
building:Structure a rdfs:Class ;
    rdfs:label "Structure"@en-gb ;
    ies:powertype building:ClassOfStructure ;
    rdfs:comment "An `ies:Entity` that is human-made, has a defined shape and stability and is meant to protect a region of space from atmospheric agents; a structure can exist in different states over time.  The `building:Space` that is enclosed by a structure is often divided into smaller `building:Space`s by various arrangement of `building:BuiltElements`." ;
    rdfs:subClassOf building:StructureState,
        ies:Entity .
```

**Problem:** "Protect from atmospheric agents" is too restrictive:

- Excludes: Bridges, pergolas, monuments, towers, masts

- Self-contradicts: Ontology includes building:Bridge (and other similar classes) as subclass of Structure

**Discussion:** 

Ordnance Survey National Geographic Data (a major source of UK data) distinguishes between "structures" and "buildings", explicitly making them mutually exclusive: "Structure – A man-made construction that is not a building, such as a bridge, tower, dam, or monument."; and "Building – A construction that is roofed and usually enclosed, intended for human occupation, shelter, or use."

Our usage of `building:Structure` and its subClass `building:Building` has become interwoven causing confusion.

**Recommendation:** We propose to clean this up as follows:

ies:Entity
    ├── BuiltFeature                # (Old building:Structure) Mappable, fixed, man-made features
        ├── Building
        ├── Structure               # Explicitly excludes building as in OS NGD 
        └── TemporaryInstallation
            ├── Container Office
            ├── Tent
            └── Park Home
    └── BuiltEntity                 # As currently envisaged - open question about subCLassOf ies:ReplaceablePart Sub-feature parts (not normally mapped)
        ├── Wall
        ├── Roof
        ├── Door
        └── Window
