# OS NGD Mapping Patterns

This guide documents the patterns established in Phase 1A for mapping Ordnance Survey National Geographic Database (OS NGD) features to the IES Building ontology.

---

## Table of Contents

- [Overview](#overview)
- [Site and Facility: When to Use Each](#site-and-facility-when-to-use-each)
  - [Relationship](#relationship)
  - [Key Distinctions](#key-distinctions)
  - [Inheritance Path](#inheritance-path)
  - [When to Use Site vs Facility](#when-to-use-site-vs-facility)
  - [Pattern for OS NGD Mapping](#pattern-for-os-ngd-mapping)
  - [SPARQL Query Implications](#sparql-query-implications)
- [Core Pattern: ClassOfElement + Powertype](#core-pattern-classofelement--powertype)
  - [Pattern Structure](#pattern-structure)
  - [Example: Site Classification](#example-site-classification)
  - [Dual-Typing Pattern](#dual-typing-pattern)
- [Mapping OS NGD to IES](#mapping-os-ngd-to-ies)
  - [Site Mappings](#site-mappings)
  - [Structure Mappings](#structure-mappings)
  - [Building Mappings](#building-mappings)
- [Instance Data Pattern](#instance-data-pattern)
- [Address Linkage via UPRN](#address-linkage-via-uprn)
- [Primary Type + Orthogonal Classification](#primary-type--orthogonal-classification)
- [Geometry Representation](#geometry-representation)
- [Related Documentation](#related-documentation)

---

## Overview

Phase 1A addresses three OS NGD Feature Collections:

| OS NGD Collection   | IES Mapping Target                               | Pattern Focus                              |
| ------------------- | ------------------------------------------------ | ------------------------------------------ |
| **Building**  | `building:Building`, `building:BuildingUnit` | Classification by use, state, connectivity |
| **Site**      | `ies:Site`                                     | Classification by function                 |
| **Structure** | `ies:ArtificialFeature`                        | Primary types + orthogonal classifications |

## Site and Facility: When to Use Each

IES provides two related concepts for modelling defined land areas: `ies:Site` (from IES Extension) and `ies:Facility` (from IES Common). Understanding when to use each is essential for correct OS NGD mapping.

### Relationship

`ies:Facility` is formally defined as a subclass of `ies:Site`:

```turtle
ies:Facility rdfs:subClassOf ies:Site .
```

This means every Facility IS a Site, but not every Site is a Facility.

### Key Distinctions

| Concept                | Emphasises                   | Carries Asset Semantics       | Man-made Required |
| ---------------------- | ---------------------------- | ----------------------------- | ----------------- |
| **ies:Site**     | Spatial extent/land boundary | No (pure Location)            | No                |
| **ies:Facility** | Operational function         | Yes (via RealEstate → Asset) | Yes               |

### Inheritance Path

```
ies:Location
├── ies:Site                     ← Spatial extent of a defined area
│   └── ies:Facility                 ← Man-made operational location
│       └── ies:IncarcerationFacility, etc.
└── ies:RealEstate                   ← Defined/constructed for ownership
    └── ies:Facility                 ← Also a subclass of RealEstate
```

Because `ies:Facility` inherits from both `ies:Site` and `ies:RealEstate`, Facilities carry **Asset semantics** (can be owned, transferred, valued) that pure Sites do not.

### When to Use Site vs Facility

| Real-world thing        | Recommended class         | Rationale                                     |
| ----------------------- | ------------------------- | --------------------------------------------- |
| Hospital campus         | `ies:Facility`          | Man-made, operational, ownable                |
| School grounds          | `ies:Facility`          | Man-made, operational, ownable                |
| Industrial estate       | `ies:Facility`          | Man-made, operational, ownable                |
| Wind farm               | `ies:Facility`          | Man-made, operational, ownable                |
| Beach                   | `ies:Site` + classifier | Natural feature, not man-made                 |
| Conservation area       | `ies:Site` + classifier | Designated boundary, may include natural land |
| Woodland                | `ies:Site` + classifier | Natural feature                               |
| Undeveloped land parcel | `ies:Site`              | No operational function                       |

### Pattern for OS NGD Mapping

For OS NGD Sites, we use `ies:Site` with orthogonal `ClassOfSiteByFunction` classifiers. This approach:

1. **Avoids premature Asset semantics** — Not all OS NGD Sites are ownable assets
2. **Supports natural features** — Beaches, woodlands, and conservation areas are Sites but not Facilities
3. **Enables consistent classification** — All Sites can be queried together regardless of whether they're also Facilities

If your use case requires Asset semantics (e.g., property ownership, valuation), consider:

- Using `ies:Facility` (or a subclass like `ies:IncarcerationFacility`) directly for man-made operational locations
- Or creating a dual-typed instance: `a blg-class:Hospital, ies:Facility` — where `blg-class:Hospital rdfs:subClassOf ies:Site` provides the classification, and `ies:Facility` provides Asset semantics

### SPARQL Query Implications

Because `ies:Facility rdfs:subClassOf ies:Site`, a query for all Sites will include Facilities:

```sparql
# Finds Sites AND Facilities (via inference)
SELECT ?site WHERE {
  ?site a/rdfs:subClassOf* ies:Site .
}

# Finds only Facilities
SELECT ?facility WHERE {
  ?facility a/rdfs:subClassOf* ies:Facility .
}
```

## Core Pattern: ClassOfElement + Powertype

The IES uses a consistent pattern for multi-faceted classification. Rather than creating deep subclass hierarchies, we use **dimension classes** (via `ies:powertype`) that allow instances to be classified along multiple independent axes.

### Pattern Structure

```
                          ┌─────────────────────────┐
                          │    ies:ClassOfElement   │ (abstract meta-class)
                          └───────────┬─────────────┘
                                      │ rdfs:subClassOf
                                      │ (via intermediate classes)
                                      ▼
┌─────────────────┐    ies:powertype  ┌─────────────────────────┐
│   ies:Site      │ ───────────────►  │ ies:ClassOfSiteBy       │
│   (the class)   │                   │       Function          │
└─────────────────┘                   └───────────┬─────────────┘
                                                  │ rdf:type
                                                  ▼
                                      ┌─────────────────────────┐
                                      │  blg-class:Hospital     │
                                      │  (a classification)     │
                                      └─────────────────────────┘
```

### Example: Site Classification

```turtle
# Schema level (in ies-extension.ttl)
ies:ClassOfSiteByFunction a rdfs:Class ;
    rdfs:subClassOf ies:ClassOfSite ;
    rdfs:label "Class Of Site By Function"@en-gb .

ies:Site ies:powertype ies:ClassOfSiteByFunction .

# Classification level (in ies-env-building-classification.ttl)
blg-class:Hospital a rdfs:Class, ies:ClassOfSiteByFunction ;
    rdfs:label "Hospital"@en-gb ;
    rdfs:comment "A `ies:Site` that contains healthcare facilities..."@en-gb ;
    rdfs:subClassOf ies:Site .
```

### Dual-Typing Pattern

Classification instances have **two types**:

1. `rdfs:Class` — making them usable as types for instance data
2. The dimension class (e.g., `ies:ClassOfSiteByFunction`) — categorising what kind of classification this is

This enables queries like "find all function-based site classifications" while also allowing instances to be typed as `a blg-class:Hospital`.

## Mapping OS NGD to IES

### Site Mappings

OS NGD Site features map to `ies:Site` with appropriate `ClassOfSiteByFunction` classifications:

| OS NGD Description            | IES Classification                        | Notes                   |
| ----------------------------- | ----------------------------------------- | ----------------------- |
| Hospital                      | `blg-class:Hospital`                    | Healthcare facilities   |
| Animal Treatment Site         | `blg-class:AnimalTreatmentSite`         | Veterinary care         |
| Children's Nursery            | `blg-class:ChildrensNursery`            | Early years education   |
| Electricity Sub Station       | `blg-class:ElectricitySubStation`       | Power distribution      |
| Electricity Distribution Site | `blg-class:ElectricityDistributionSite` | Low voltage substations |
| Solar Power Facility          | `blg-class:SolarPowerFacility`          | Photovoltaic generation |
| Telephone Exchange            | `blg-class:TelephoneExchange`           | Telecoms switching      |
| Waste Water Treatment Works   | `blg-class:WasteWaterTreatmentWorks`    | Sewage treatment        |
| Fire Station                  | `blg-class:FireStation`                 | Emergency services      |
| Public Car Park               | `blg-class:PublicCarPark`               | Vehicle parking         |
| Filling Station               | `blg-class:FillingStation`              | Fuel dispensing         |

### Structure Mappings

OS NGD Structure features map to either:

- **Primary types** in `ies-env-building.ttl` (e.g., `building:Bridge`, `building:Pylon`) — for fundamental physical structure types that describe **what something IS**
- **Orthogonal classifications** in `ies-env-building-classification.ttl` (e.g., `blg-class:DerelictStructure`) — for categorisations by **use** or **state** that can be applied to any structure

| OS NGD Description             | IES Type                                 | Location          | Collection                  |
| ------------------------------ | ---------------------------------------- | ----------------- | --------------------------- |
| Electricity Pylon              | `building:Pylon`                       | ies-env-building.ttl  | str-fts-structure-3         |
| Electricity Support Pole(s)    | `building:ElectricitySupportPole`      | ies-env-building.ttl  | str-fts-structurepoint-1    |
| Electricity Transmission Lines | `building:ElectricityTransmissionLine` | ies-env-building.ttl  | str-fts-structureline-1     |
| Bridge                         | `building:Bridge`                      | ies-env-building.ttl  | str-fts-compoundstructure-2 |
| Leisure Pier                   | `ies:Pier`                             | ies-extension.ttl | str-fts-compoundstructure-2 |

**Note on Geometry Collections**: OS NGD provides the same conceptual type (e.g., a pylon) across different geometry collections (structure-3 for polygons, structurepoint-1 for points). These map to the **same** IES class — the geometry is recorded separately via `ies:hasGeometry`.

### Building Mappings

OS NGD Building features use existing `building:Building` classifications. See [classifications.md](classifications.md) for the full Building classification hierarchy.

## Instance Data Pattern

When creating instance data from OS NGD, follow this pattern:

```turtle
@prefix data: <http://example.org/data/> .
@prefix blg-class: <http://informationexchangestandard.org/ont/ies/env/building-classification/> .
@prefix ies: <http://informationexchangestandard.org/ont/ies/extension/> .
@prefix ies: <http://informationexchangestandard.org/ont/ies/common/> .
@prefix building: <http://informationexchangestandard.org/ont/ies/env/building/> .

# Site instance from OS NGD
# Note: Only type as the specific class, not also the parent class
data:site-abc123 a blg-class:Hospital ;
    rdfs:label "Royal Devon and Exeter Hospital"@en-gb ;
    ies:isIdentifiedBy data:site-abc123-osid .

data:site-abc123-osid a building:OSID ;
    ies:representationValue "abc123"^^xsd:string .
```

**Key points:**

- Type instances with the **specific classification only** (e.g., `blg-class:Hospital`), not also the parent class (`ies:Site`). The latter is implied through inheritance.
- Use `building:OSID` for OS NGD identifiers (a subclass of `ies:GeoIdentity`).

## Address Linkage via UPRN

OS NGD uses UPRN (Unique Property Reference Number) as the primary address linkage mechanism. Rather than duplicating full address details, VISTA retrieves address information via UPRN lookup from the OS NGD Address theme.

```turtle
data:building-xyz789 a building:Building ;
    ies:isIdentifiedBy data:building-xyz789-uprn .

data:building-xyz789-uprn a building:UPRN ;
    ies:representationValue "10012345678"^^xsd:string .
```

**Note**: Use `building:UPRN` (an indirect sub-class of `ies:Identifier` via `ies:GeoIdentity`) rather than generic `ies:Identifier`.

## Primary Type + Orthogonal Classification

Structure instances typically have:

1. A **primary type** (what it physically IS) — e.g., `building:Pylon`
2. One or more **orthogonal classifications** (how it's used or what state it's in) — e.g., `blg-class:CompletedStructure`

```turtle
# A pylon that is in active use
data:structure-def456 a building:Pylon,               # Primary type: what it IS
                        blg-class:CompletedStructure ; # Orthogonal: physical state
    rdfs:label "Pylon at Grid Ref SX123456"@en-gb .

# A derelict pylon no longer in use
data:old-pylon a building:Pylon,                      # Primary type: what it IS
                 blg-class:DerelictStructure ;         # Orthogonal: physical state
    rdfs:label "Disused Pylon - former rail line"@en-gb .
```

This pattern allows the same orthogonal classifications (e.g., `CompletedStructure`, `DerelictStructure`) to be applied consistently across different physical structure types.

## Geometry Representation

OS NGD provides features in different geometry collections (point, line, polygon). These are **different geometric representations** of the same conceptual entity, not different types. Record geometry using `ies:hasGeometry`:

```turtle
data:pylon-001 a building:Pylon ;
    rdfs:label "Pylon 001"@en-gb ;
    ies:hasGeometry data:pylon-001-geom .

data:pylon-001-geom a geo:Geometry ;
    geo:asWKT "POINT(-3.4856 50.7089)"^^geo:wktLiteral .
```

A pylon from `str-fts-structurepoint-1` (point geometry) and a pylon from `str-fts-structure-3` (polygon geometry) would both be typed as `building:Pylon`, with different geometry attached.

## Related Documentation

- [Classifications Reference](classifications.md) — Full list of available classifications
- [Phase 1A Classifications](os-ngd-phase1a-classifications.md) — Site and Structure types/classifications added in Phase 1A
- [Concepts Guide](concepts.md) — Core IES Building concepts
- [Examples](../examples/) — Worked examples in Turtle format
