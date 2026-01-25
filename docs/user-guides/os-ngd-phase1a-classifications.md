# Phase 1A Classifications

This document describes the Site classifications and Physical Structure Types added in Phase 1A to support OS NGD compatibility for VISTA.

## Naming Conventions

The following conventions apply to Phase 1A classifications:

1. **Use OS NGD terms** where possible (e.g., `Hospital` not `HospitalSite`)
2. **Drop the 'Site' suffix** unless needed to avoid name clashes or where it adds clarity
3. Where the IES name differs from OS NGD, add `skos:altLabel` with the source term
4. Use British English throughout

## Site Classifications

Site classifications extend `ies-ext:Site` via the `ies-ext:ClassOfSiteByFunction` dimension.

### Healthcare Sites

| IES Classification | OS NGD Description | Collection | Notes |
|--------------------|-------------------|------------|-------|
| `blg-class:Hospital` | Hospital | lus-fts-site-2 | Healthcare facilities |
| `blg-class:AnimalTreatmentSite` | Animal Treatment Site | lus-fts-site-2 | Veterinary care |
| `blg-class:NursingHome` | — | — | Residential care (no direct OS NGD mapping) |

**Rationale for `AnimalTreatmentSite`**: The OS NGD term "Animal Treatment Site" is more general than "Veterinary Hospital" and may include facilities that are not hospitals (e.g., animal shelters with treatment facilities). Using the OS NGD term preserves this generality.

### Education Sites

| IES Classification | OS NGD Description | Collection | Notes |
|--------------------|-------------------|------------|-------|
| `blg-class:ChildrensNursery` | Children's Nursery | lus-fts-site-2 | Early years education |
| `blg-class:PrimarySchool` | (Education-related) | lus-fts-site-2 | Primary education |
| `blg-class:SecondarySchool` | (Education-related) | lus-fts-site-2 | Secondary education |
| `blg-class:FurtherEducationCollege` | (Education-related) | lus-fts-site-2 | Post-16 education |
| `blg-class:TertiaryCollege` | (Education-related) | lus-fts-site-2 | Higher education |

**Rationale**: OS NGD does not provide fine-grained education site classifications. The IES education site hierarchy is derived from VISTA requirements and the UK education system structure. `ChildrensNursery` uses the OS NGD term; `skos:altLabel "Pre-School Site"` provides the alternative common name.

### Utility Infrastructure Sites

| IES Classification | OS NGD Description | Collection | Notes |
|--------------------|-------------------|------------|-------|
| `blg-class:ElectricitySubStation` | Electricity Sub Station | lus-fts-site-2 | Power transformation |
| `blg-class:ElectricityDistributionSite` | Electricity Distribution Site | lus-fts-site-2 | Lower voltage distribution |
| `blg-class:TelephoneExchange` | Telephone Exchange | lus-fts-site-2 | Telecoms switching |
| `blg-class:TelecommunicationsFacility` | — | — | General telecoms infrastructure |
| `blg-class:WaterDistribution` | — | — | Water supply infrastructure |
| `blg-class:WaterTreatment` | — | — | Water treatment |
| `blg-class:WasteWaterTreatmentWorks` | Waste Water Treatment Works | lus-fts-site-2 | Sewage treatment |
| `blg-class:WasteDisposal` | — | — | Waste management |

### Energy Generation Sites

| IES Classification | OS NGD Description | Collection | Notes |
|--------------------|-------------------|------------|-------|
| `blg-class:SolarPowerFacility` | Solar Power Facility | lus-fts-site-2 | PV generation |

**Rationale for `SolarPowerFacility`**: Uses the OS NGD term directly. The suffix 'Facility' is retained as it appears in the source data and distinguishes from solar installations on buildings.

### Emergency Services Sites

| IES Classification | OS NGD Description | Collection | Notes |
|--------------------|-------------------|------------|-------|
| `blg-class:FireStation` | Fire Station | lus-fts-site-2 | Fire and rescue |
| `blg-class:LifeboatStation` | — | — | Maritime rescue |

### Community and Leisure Sites

| IES Classification | OS NGD Description | Collection | Notes |
|--------------------|-------------------|------------|-------|
| `blg-class:CommunityCentre` | — | — | Community facilities |
| `blg-class:SportsGround` | — | — | Outdoor sports |
| `blg-class:Stadium` | — | — | Large sports venues |
| `blg-class:Crematorium` | — | — | Cremation facilities |
| `blg-class:Hotel` | — | — | Commercial accommodation |

### Transport Sites

| IES Classification | OS NGD Description | Collection | Notes |
|--------------------|-------------------|------------|-------|
| `blg-class:RailwayStation` | — | — | Rail passenger facilities |
| `blg-class:BusStation` | — | — | Bus services |
| `blg-class:PublicCarPark` | Public Car Park | lus-fts-site-2 | Vehicle parking |
| `blg-class:FillingStation` | Filling Station | lus-fts-site-2 | Fuel dispensing |
| `blg-class:VehicleChargingSite` | (Vehicle Charging Site) | lus-fts-site-2 | EV charging |

**Rationale for separate `FillingStation` and `VehicleChargingSite`**: These are distinct facility types in OS NGD and serve different purposes (liquid fuel vs electric charging). They were previously combined but are now separated for accuracy.

## Physical Structure Types

Physical structure types describe **what something IS** (primary classification) rather than **how it is USED** (orthogonal classification). They are defined in `ies-building.ttl` as direct subclasses of `ies-ext:ArtificialFeature`, following the same pattern as existing types like `building:Bridge`, `building:Tower`, and `building:Gate`.

### Pattern

Each physical structure type follows this pattern:

```turtle
building:Pylon a rdfs:Class ;
    rdfs:label "Pylon"@en-gb ;
    rdfs:comment "An `ies-ext:ArtificialFeature` that is..."@en-gb ;
    ies:powertype building:ClassOfPylon ;
    rdfs:subClassOf ies-ext:ArtificialFeature .

building:ClassOfPylon a rdfs:Class ;
    rdfs:label "Class Of Pylon"@en-gb ;
    rdfs:comment "The powertype of `building:Pylon`."@en-gb ;
    rdfs:subClassOf ies-ext:ClassOfArtificialFeature .
```

### Pre-existing Structure Types (in ies-building.ttl / ies-extension.ttl)

| IES Class | OS NGD Description | Collection | Location |
|-----------|-------------------|------------|----------|
| `building:Bridge` | Bridge | str-fts-compoundstructure-2 | ies-building.ttl |
| `ies-ext:Pier` | Leisure Pier | str-fts-compoundstructure-2 | ies-extension.ttl |

### Phase 1A Physical Structure Types (in ies-building.ttl)

These types were added in Phase 1A to support VISTA's OS NGD integration requirements.

#### Utility Infrastructure

| IES Class | OS NGD Description | Collection | Notes |
|-----------|-------------------|------------|-------|
| `building:Pylon` | Electricity Pylon | str-fts-structure-3 | Tall lattice towers for high-voltage transmission |
| `building:ElectricitySupportPole` | Electricity Support Pole(s) | str-fts-structurepoint-1 | Distribution poles (lower voltage than pylons) |
| `building:ElectricityTransmissionLine` | Electricity Transmission Lines | str-fts-structureline-1 | High voltage conductors and supporting infrastructure |
| `building:MinorSubstation` | — | — | Small substations for local power distribution |

**Rationale for separate `Pylon` and `ElectricitySupportPole`**: OS NGD distinguishes between pylons (tall lattice structures for high-voltage transmission) and support poles (wooden or metal poles for lower-voltage distribution). These are physically different structures serving different network levels.

#### Storage Structures

| IES Class | OS NGD Description | Collection | Notes |
|-----------|-------------------|------------|-------|
| `building:RoofedStorageTank` | Roofed Storage Tank | str-fts-structure-3 | Tanks with roof or cover for storing liquids/materials |

#### Transport Infrastructure

| IES Class | OS NGD Description | Collection | Notes |
|-----------|-------------------|------------|-------|
| `building:Underpass` | Underpass | str-fts-compoundstructure-2 | Passages underneath roads, railways, or other obstacles |

### Why These Are Not "Classifications"

These six types were initially added as orthogonal classifications (in `ies-building-classification.ttl`) but were corrected to be primary types because:

1. **They describe what something physically IS**, not how it is used or what state it is in
2. **They follow the same pattern as existing types** like `building:Bridge`, `building:Tower`, `building:Gate`
3. **They have their own powertype classes**, enabling further subclassification if needed
4. **The orthogonal classification pattern is reserved for** use-based classifications (e.g., `ResidentialStructure`, `EducationStructure`) and state-based classifications (e.g., `CompletedStructure`, `DerelictStructure`)

### Instance Pattern

When instantiating these types, use the primary type plus any relevant orthogonal classifications:

```turtle
# A specific electricity pylon
ex:NationalGridPylon123 a building:Pylon,                                     # Primary type: WHAT it is
                          blg-class:CompletedStructure,                       # Orthogonal: physical state
                          blg-class:UtilitiesAndEnvironmentalProtectionStructure . # Orthogonal: use classification
```

Compare with existing correct patterns:

```turtle
# A specific building (from documentation)
ex:Fairwinds a building:Building,                    # Primary type: WHAT it is
               blg-class:BuildingComplete,           # Orthogonal: completion status
               blg-class:ResidentialStructure,       # Orthogonal: use classification
               blg-class:StandaloneBuilding .        # Orthogonal: connectivity
```

## Orthogonal Structure Classifications

Orthogonal classifications describe **how a structure is USED** or **what STATE it is in**. They are defined in `ies-building-classification.ttl` using the `building:ClassOfStructureByUse` and `building:ClassOfStructureByPhysicalState` dimensions.

These classifications can be applied to **any** structure type as additional typing:

### By Use

| IES Classification | Description |
|--------------------|-------------|
| `blg-class:ResidentialStructure` | Structures used for residential purposes |
| `blg-class:EducationStructure` | Structures used for educational purposes |
| `blg-class:UtilitiesAndEnvironmentalProtectionStructure` | Structures used for utilities or environmental protection |
| ... | (see ies-building-classification.ttl for full list) |

### By Physical State

| IES Classification | Description |
|--------------------|-------------|
| `blg-class:CompletedStructure` | Construction is complete |
| `blg-class:StructureUnderConstruction` | Currently under construction |
| `blg-class:DerelictStructure` | In a derelict or severely neglected condition |

## OS NGD Feature Collection Mapping

The following table summarises how OS NGD collections map to IES concepts:

| OS NGD Collection | IES Concept | Pattern |
|-------------------|-------------|---------|
| `lus-fts-site-2` | `ies-ext:Site` | Classification by function |
| `bld-fts-building-4` | `building:Building` | Existing Building classifications |
| `str-fts-structure-3` | `ies-ext:ArtificialFeature` / `ies-ext:Structure` | Polygon geometry structures |
| `str-fts-structurepoint-1` | `ies-ext:ArtificialFeature` / `ies-ext:Structure` | Point geometry structures |
| `str-fts-structureline-1` | `ies-ext:ArtificialFeature` / `ies-ext:Structure` | Line geometry structures |
| `str-fts-compoundstructure-2` | `ies-ext:ArtificialFeature` / `ies-ext:Structure` | Compound structures |

**Note on geometry collections**: The same conceptual type (e.g., `building:Pylon`) can appear in different geometry collections. The geometry is a representation of the structure, not a different type. Use `ies:hasGeometry` to attach geometry regardless of source collection.

## Classification vs Type Hierarchy Summary

```
ies-ext:ArtificialFeature (in ies-extension.ttl)
    └── building:Bridge         (primary type - what it IS)
    └── building:Tower          (primary type - what it IS)
    └── building:Gate           (primary type - what it IS)
    └── building:Pylon          (primary type - what it IS) ← Phase 1A
    └── building:ElectricitySupportPole    ← Phase 1A
    └── building:ElectricityTransmissionLine    ← Phase 1A
    └── building:MinorSubstation    ← Phase 1A
    └── building:RoofedStorageTank    ← Phase 1A
    └── building:Underpass    ← Phase 1A
    └── ...

ies-ext:Structure (in ies-extension.ttl)
    └── blg-class:ResidentialStructure     (orthogonal - how it's USED)
    └── blg-class:EducationStructure       (orthogonal - how it's USED)
    └── blg-class:CompletedStructure       (orthogonal - what STATE it's in)
    └── ...
```

## VISTA Integration

These classifications and types support VISTA's categorisation scheme:

| VISTA Primary Category | Related Types and Classifications |
|----------------------|----------------------------------|
| Essential Services | Hospital, TelephoneExchange, SolarPowerFacility |
| Transport and Infrastructure | ElectricitySubStation, Pylon, ElectricitySupportPole, ElectricityTransmissionLine, PublicCarPark |
| Wastewater Management | WasteWaterTreatmentWorks |
| Public Safety and Shelter | ChildrensNursery, PrimarySchool, SecondarySchool, FireStation |
