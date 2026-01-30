# IES Building Ontology Examples

This section provides practical examples demonstrating how to utilise the IES Building Ontology for various applications in building management, energy analysis, and smart building systems.

## Location identified by UK Postal Code with Geosparql geometry

```
{% include-markdown "../examples/illustration1.ttl" %}
```

## Site with geometry

```
{% include-markdown "../examples/illustration2.ttl" %}
```

## Space as part of a Site

```
{% include-markdown "../examples/illustration2a.ttl" %}
```

## A Building as part of the Site and Postal Code

```
{% include-markdown "../examples/illustration3.ttl" %}
```

## A Building's 2d representation (footprint)

```
{% include-markdown "../examples/illustration4.ttl" %}
```

## An enclosed space that is part of a building

```
{% include-markdown "../examples/illustration5.ttl" %}
```

## A building changing to have four residential apartments

```
{% include-markdown "../examples/illustration6.ttl" %}
```

## The envelope of a building and the envelope of an apartment

```
{% include-markdown "../examples/illustration6a.ttl" %}
```

## Shared walling between two building units

```
{% include-markdown "../examples/illustration7.ttl" %}
```

## Access to a structure

```
{% include-markdown "../examples/illustration8.ttl" %}
```

## Adding a new storey to a building

```
{% include-markdown "../examples/illustration9.ttl" %}
```

## Size and type of roofing material

```
{% include-markdown "../examples/illustration10.ttl" %}
```

## A gas boiler at a maisonette

```
{% include-markdown "../examples/illustration11.ttl" %}
```

## Measuring carbon emissions

```
{% include-markdown "../examples/illustration12.ttl" %}
```

## Replacing a boiler

```
{% include-markdown "../examples/illustration13.ttl" %}
```

## A pitched roof with 200mm loft insulation

```
{% include-markdown "../examples/illustration14.ttl" %}
```

## A domestic UK Energy Performance Certificate of Class C with an 73 Environmental Impact

```
{% include-markdown "../examples/illustration15.ttl" %}
```

---

# OS National Geographic Database (OS NGD) Integration Examples

The following examples demonstrate the IES Building ontology patterns for integrating Ordnance Survey National Geographic Database (OS NGD) Feature Collections. These examples use real data from the VISTA system (Isle of Wight) with actual GeoSPARQL geometries.

## Phase 1A: Structure and Building Patterns

Phase 1A covers the OS NGD Building, Site, and Structure Feature Collections, demonstrating two primary patterns:

1. **Site with Orthogonal Classification**: Features typed as `ies-ext:Site` with classification instances indicating their function (e.g., `blg-class:Hotel`)
2. **Physical Structure as Primary Type**: Features typed directly as physical structure classes (e.g., `building:Pylon`, `building:Bridge`) which are subclasses of `ies-ext:ArtificialFeature`

### Site Classification Examples

These examples demonstrate the pattern where a feature is typed as `ies-ext:Site` and classified using `blg-class:*` classification instances. This separates WHAT something physically IS (a Site) from HOW it is USED or CLASSIFIED.

#### Hotel Site (Old Park Hotel)

```
{% include-markdown "../examples/ex-osngd-hotel.ttl" %}
```

#### Public Park (Puckpool Park)

```
{% include-markdown "../examples/ex-osngd-public-park.ttl" %}
```

#### Country Park (Fort Victoria Country Park)

```
{% include-markdown "../examples/ex-osngd-country-park.ttl" %}
```

#### Industrial Park (Langbridge Business Centre)

```
{% include-markdown "../examples/ex-osngd-industrial-park.ttl" %}
```

#### Fire Station (Freshwater Fire Station)

```
{% include-markdown "../examples/ex-osngd-fire-station.ttl" %}
```

#### Electricity Substation (Shanklin Minor Substation)

```
{% include-markdown "../examples/ex-osngd-substation.ttl" %}
```

#### Solar Power Facility (Newtown Solar Farm)

```
{% include-markdown "../examples/ex-osngd-solar-power.ttl" %}
```

#### Wastewater Treatment Works (Sandown)

```
{% include-markdown "../examples/ex-osngd-wastewater.ttl" %}
```

### Physical Structure Examples

These examples demonstrate the pattern where a feature is typed directly as a physical structure class (subclass of `ies-ext:ArtificialFeature`). This is used when the primary identity of the feature is its physical form rather than its site function.

#### Transmission Pylon (Wootton)

```
{% include-markdown "../examples/ex-osngd-pylon.ttl" %}
```

#### Bridge (Newtown Bridge)

```
{% include-markdown "../examples/ex-osngd-bridge.ttl" %}
```

#### Pier (Ryde Pier)

```
{% include-markdown "../examples/ex-osngd-pier.ttl" %}
```

---

## SPARQL Queries for OS NGD Examples

The following SPARQL queries demonstrate how to query the patterns shown in the Phase 1A examples. These queries can be run against any triple store containing IES Building data.

### Query 01: List All Classified Sites

Finds all Sites that have been given an orthogonal classification.

```sparql
{% include-markdown "../examples/queries/osngd-01-list-all-sites.rq" %}
```

### Query 02: Find Physical Structures by Type

Finds physical infrastructure using the Primary Type pattern.

```sparql
{% include-markdown "../examples/queries/osngd-02-find-physical-structures.rq" %}
```

### Query 03: Find Emergency Services Sites

Finds sites classified as emergency services facilities (Fire Stations, Police Stations, etc.).

```sparql
{% include-markdown "../examples/queries/osngd-03-emergency-services.rq" %}
```

### Query 04: Find Utility Infrastructure

Finds utility infrastructure including both Sites (substations) and Structures (pylons).

```sparql
{% include-markdown "../examples/queries/osngd-04-utility-infrastructure.rq" %}
```

### Query 05: Find Recreation Sites

Finds recreational facilities including public parks and country parks.

```sparql
{% include-markdown "../examples/queries/osngd-05-recreation-sites.rq" %}
```

### Query 06: GeoSPARQL Spatial Queries

Demonstrates GeoSPARQL operations for extracting and analysing geometries.

```sparql
{% include-markdown "../examples/queries/osngd-06-geosparql-spatial.rq" %}
```

### Query 07: Find Commercial and Industrial Sites

Finds commercial and industrial facilities including hotels and industrial parks.

```sparql
{% include-markdown "../examples/queries/osngd-07-commercial-sites.rq" %}
```

### Query 08: Compare Classification Patterns

Demonstrates the distinction between the two classification patterns:
- **Site + Classifier**: Features typed as `ies-ext:Site` with a `blg-class:*` classifier
- **Primary Type**: Features typed directly as physical structure classes

```sparql
{% include-markdown "../examples/queries/osngd-08-pattern-comparison.rq" %}
```
