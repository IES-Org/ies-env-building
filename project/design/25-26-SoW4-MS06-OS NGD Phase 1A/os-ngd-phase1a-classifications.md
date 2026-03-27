# Phase 1A Primary Types

This document describes the Site and Facility types added in Phase 1A to support OS NGD compatibility for VISTA. These are now modelled as **primary types** (subclasses of `ies:ArtificialFeature` or `ies:GeographicFeature`) rather than orthogonal classifications.

---

## Table of Contents
- [Naming Conventions](#naming-conventions)
- [Design Decision: Primary Types vs Classifications](#design-decision-primary-types-vs-classifications)
- [Site and Facility Types](#site-and-facility-types)
    - [Healthcare](#healthcare)
    - [Education](#education)
    - [Utility Infrastructure](#utility-infrastructure)
    - [Energy Generation](#energy-generation)
    - [Emergency Services](#emergency-services)
    - [Community and Leisure](#community-and-leisure)
    - [Transport](#transport)
    - [Agriculture](#agriculture)
    - [Commercial/Industrial](#commercialindustrial)
    - [Maritime](#maritime)
- [Natural Features](#natural-features)
- [Physical Structure Types](#physical-structure-types)
    - [Pattern](#pattern)
    - [Pre-existing Structure Types (in ies-env-building.ttl / ies-extension.ttl)](#pre-existing-structure-types-in-ies-env-buildingttl--ies-extensionttl)
    - [Phase 1A Physical Structure Types (in ies-env-building.ttl)](#phase-1a-physical-structure-types-in-ies-env-buildingttl)
        - [Utility Infrastructure](#utility-infrastructure)
        - [Storage Structures](#storage-structures)
        - [Transport Infrastructure](#transport-infrastructure)
- [Instance Pattern](#instance-pattern)
- [Orthogonal Structure Classifications](#orthogonal-structure-classifications)
    - [By Use](#by-use)
    - [By Physical State](#by-physical-state)
- [OS NGD Feature Collection Mapping](#os-ngd-feature-collection-mapping)
- [Type Hierarchy Summary](#type-hierarchy-summary)
- [VISTA Integration](#vista-integration)

---
## Naming Conventions

The following conventions apply to Phase 1A types:

1. **Use OS NGD terms** where possible (e.g., `Hospital` not `HospitalSite`)
2. **Drop the 'Site' suffix** unless needed to avoid name clashes or where it adds clarity
3. Where the IES name differs from OS NGD, add `skos:altLabel` with the source term
4. Use British English throughout

## Design Decision: Primary Types vs Classifications

In earlier versions, site and facility types were modelled as orthogonal classifications using `blg-class:` namespace instances. Following review (Issue #13), these have been **migrated to primary types** in the `building:` namespace for the following reasons:

1. **They describe what something physically IS**, not how it is used or what state it is in
2. **They follow the same pattern as existing types** like `building:Bridge`, `building:Tower`, `building:Gate`
3. **Orthogonal classifications are reserved for** use-based classifications (e.g., `ResidentialStructure`, `EducationStructure`) and state-based classifications (e.g., `CompletedStructure`, `DerelictStructure`)

## Site and Facility Types

All site and facility types are now defined in `ies-env-building.ttl` as direct subclasses of `ies:ArtificialFeature`.

### Healthcare

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:Hospital` | Hospital | lus-fts-site-2 | Healthcare facilities |
| `building:AnimalTreatmentSite` | Animal Treatment Site | lus-fts-site-2 | Veterinary care |
| `building:NursingHome` | — | — | Residential care (no direct OS NGD mapping) |

**Rationale for `AnimalTreatmentSite`**: The OS NGD term "Animal Treatment Site" is more general than "Veterinary Hospital" and may include facilities that are not hospitals (e.g., animal shelters with treatment facilities). Using the OS NGD term preserves this generality.

### Education

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:ChildrensNursery` | Children's Nursery | lus-fts-site-2 | Early years education |
| `building:PrimarySchool` | (Education-related) | lus-fts-site-2 | Primary education |
| `building:SecondarySchool` | (Education-related) | lus-fts-site-2 | Secondary education |
| `building:FurtherEducationCollege` | (Education-related) | lus-fts-site-2 | Post-16 education |
| `building:TertiaryCollege` | (Education-related) | lus-fts-site-2 | Higher education |

**Rationale**: OS NGD does not provide fine-grained education site classifications. The IES education site hierarchy is derived from VISTA requirements and the UK education system structure. `ChildrensNursery` uses the OS NGD term; `skos:altLabel "Pre-School Site"` provides the alternative common name.

### Utility Infrastructure

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:ElectricitySubStation` | Electricity Sub Station | lus-fts-site-2 | Power transformation |
| `building:ElectricityDistributionSite` | Electricity Distribution Site | lus-fts-site-2 | Lower voltage distribution |
| `building:TelephoneExchange` | Telephone Exchange | lus-fts-site-2 | Telecoms switching |
| `building:TelecommunicationsFacility` | — | — | General telecoms infrastructure |
| `building:WaterDistribution` | — | — | Water supply infrastructure |
| `building:WaterTreatment` | — | — | Water treatment |
| `building:WasteWaterTreatmentWorks` | Waste Water Treatment Works | lus-fts-site-2 | Sewage treatment |
| `building:WasteDisposal` | — | — | Waste management |

**Note**: `building:ElectricityDistributionSite` is a subclass of `building:ElectricitySubStation`, and `building:MinorSubstation` is also a subclass of `building:ElectricitySubStation`, forming a hierarchy of electricity infrastructure.

### Energy Generation

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:SolarPowerFacility` | Solar Power Facility | lus-fts-site-2 | PV generation |
| `building:BiomassPowerFacility` | — | — | Biomass energy generation |
| `building:FossilFuelPowerFacility` | — | — | Fossil fuel energy generation |
| `building:GasDistributionFacility` | — | — | Gas distribution infrastructure |

**Rationale for `SolarPowerFacility`**: Uses the OS NGD term directly. The suffix 'Facility' is retained as it appears in the source data and distinguishes from solar installations on buildings.

### Emergency Services

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:FireStation` | Fire Station | lus-fts-site-2 | Fire and rescue |
| `building:LifeboatStation` | — | — | Maritime rescue |

### Community and Leisure

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:CommunityCentre` | — | — | Community facilities |
| `building:SportsGround` | — | — | Outdoor sports |
| `building:Stadium` | — | — | Large sports venues |
| `building:Crematorium` | — | — | Cremation facilities |
| `building:Hotel` | — | — | Commercial accommodation |
| `building:Mortuary` | — | — | Mortuary facilities |

### Transport

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:RailwayStation` | — | — | Rail passenger facilities |
| `building:BusStation` | — | — | Bus services |
| `building:PublicCarPark` | Public Car Park | lus-fts-site-2 | Vehicle parking |
| `building:FillingStation` | Filling Station | lus-fts-site-2 | Fuel dispensing |
| `building:VehicleChargingSite` | (Vehicle Charging Site) | lus-fts-site-2 | EV charging |

**Rationale for separate `FillingStation` and `VehicleChargingSite`**: These are distinct facility types in OS NGD and serve different purposes (liquid fuel vs electric charging).

### Agriculture

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:Fishery` | — | — | Fish farming facilities |
| `building:Farmyard` | — | — | Agricultural facilities |

### Commercial/Industrial

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:IndustrialPark` | — | — | Industrial and commercial areas |

### Maritime

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:Quay` | — | — | Maritime loading/unloading facilities |

## Natural Features

Natural geographic features are modelled as subclasses of `ies:GeographicFeature` rather than `ies:ArtificialFeature`:

| IES Type | OS NGD Description | Collection | Notes |
|----------|-------------------|------------|-------|
| `building:PublicParkOrGarden` | Public Park Or Garden | lus-fts-site-2 | Public recreational areas |
| `building:CountryPark` | Country Park | lus-fts-site-2 | Large countryside recreational areas |
| `building:NatureReserve` | — | — | Protected natural areas |

## Physical Structure Types

Physical structure types describe **what something physically IS**. They are defined in `ies-env-building.ttl` as direct subclasses of `ies:ArtificialFeature`, following the same pattern as existing types like `building:Bridge`, `building:Tower`, and `building:Gate`.

### Pattern

Each physical structure type follows this pattern:

```turtle
building:Pylon a rdfs:Class ;
    rdfs:label "Pylon"@en-gb ;
    rdfs:comment "An `ies:ArtificialFeature` that is..."@en-gb ;
    rdfs:subClassOf ies:ArtificialFeature .
```

### Pre-existing Structure Types (in ies-env-building.ttl / ies-extension.ttl)

| IES Class | OS NGD Description | Collection | Location |
|-----------|-------------------|------------|----------|
| `building:Bridge` | Bridge | str-fts-compoundstructure-2 | ies-env-building.ttl |
| `ies:Pier` | Leisure Pier | str-fts-compoundstructure-2 | ies-extension.ttl |

### Phase 1A Physical Structure Types (in ies-env-building.ttl)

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

## Instance Pattern

When instantiating these types, use the primary type directly:

```turtle
# A fire station
ex:FreshwaterFireStation a building:FireStation ;
    rdfs:label "Freshwater Fire Station" ;
    rdfs:comment "A fire brigade complex on the Isle of Wight." ;
    geo:hasGeometry ex:FreshwaterFireStation_geom .

# A specific electricity pylon
ex:WoottonPylon a building:Pylon ;
    rdfs:label "Wootton Transmission Pylon" ;
    rdfs:comment "An electricity transmission pylon on the Isle of Wight." ;
    geo:hasGeometry ex:WoottonPylon_geom .
```

Orthogonal classifications can still be applied where relevant:

```turtle
# A building with orthogonal classifications
ex:Fairwinds a building:Building,            # Primary type: WHAT it is
               blg-class:BuildingComplete,   # Orthogonal: completion status
               blg-class:ResidentialStructure,  # Orthogonal: use classification
               blg-class:StandaloneBuilding .   # Orthogonal: connectivity
```

## Orthogonal Structure Classifications

Orthogonal classifications describe **how a structure is USED** or **what STATE it is in**. They remain in `ies-env-building-classification.ttl` using the `building:ClassOfStructureByUse` and `building:ClassOfStructureByPhysicalState` dimensions.

### By Use

| IES Classification | Description |
|--------------------|-------------|
| `blg-class:ResidentialStructure` | Structures used for residential purposes |
| `blg-class:EducationStructure` | Structures used for educational purposes |
| `blg-class:UtilitiesAndEnvironmentalProtectionStructure` | Structures used for utilities or environmental protection |
| ... | (see ies-env-building-classification.ttl for full list) |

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
| `lus-fts-site-2` | `building:*` types | Primary type (subclass of ArtificialFeature or GeographicFeature) |
| `bld-fts-building-4` | `building:Building` | Existing Building classifications |
| `str-fts-structure-3` | `building:*` types | Primary type (subclass of ArtificialFeature) |
| `str-fts-structurepoint-1` | `building:*` types | Primary type (subclass of ArtificialFeature) |
| `str-fts-structureline-1` | `building:*` types | Primary type (subclass of ArtificialFeature) |
| `str-fts-compoundstructure-2` | `building:*` types | Primary type (subclass of ArtificialFeature) |

**Note on geometry collections**: The same conceptual type (e.g., `building:Pylon`) can appear in different geometry collections. The geometry is a representation of the structure, not a different type. Use `geo:hasGeometry` to attach geometry regardless of source collection.

## Type Hierarchy Summary

```
ies:ArtificialFeature (in ies-extension.ttl)
    └── building:Bridge         (primary type - physical structure)
    └── building:Tower          (primary type - physical structure)
    └── building:Gate           (primary type - physical structure)
    └── building:Pylon          (primary type - physical structure)
    └── building:ElectricitySupportPole
    └── building:ElectricityTransmissionLine
    └── building:MinorSubstation
    └── building:RoofedStorageTank
    └── building:Underpass
    └── building:Hospital       (primary type - facility)
    └── building:FireStation    (primary type - facility)
    └── building:SolarPowerFacility
    └── building:ElectricitySubStation
        └── building:ElectricityDistributionSite
    └── ... (other facility types)

ies:GeographicFeature (in ies-common.ttl)
    └── building:PublicParkOrGarden    (primary type - natural feature)
    └── building:CountryPark           (primary type - natural feature)
    └── building:NatureReserve         (primary type - natural feature)

ies:Structure (orthogonal classifications in ies-env-building-classification.ttl)
    └── blg-class:ResidentialStructure     (orthogonal - how it's USED)
    └── blg-class:EducationStructure       (orthogonal - how it's USED)
    └── blg-class:CompletedStructure       (orthogonal - what STATE it's in)
    └── ...
```

## VISTA Integration

These types support VISTA's categorisation scheme:

| VISTA Primary Category | Related Types |
|----------------------|---------------|
| Essential Services | `building:Hospital`, `building:TelephoneExchange`, `building:SolarPowerFacility` |
| Transport and Infrastructure | `building:ElectricitySubStation`, `building:Pylon`, `building:ElectricitySupportPole`, `building:ElectricityTransmissionLine`, `building:PublicCarPark` |
| Wastewater Management | `building:WasteWaterTreatmentWorks` |
| Public Safety and Shelter | `building:ChildrensNursery`, `building:PrimarySchool`, `building:SecondarySchool`, `building:FireStation` |
