# IES Building Ontology Examples

This section provides practical examples demonstrating how to utilise the IES Building Ontology for various applications in building management, energy analysis, and smart building systems.

## Table of Contents

- [IES Building Ontology Examples](#ies-env-building-ontology-examples)
  - [Location identified by UK Postal Code with Geosparql geometry](#location-identified-by-uk-postal-code-with-geosparql-geometry)
  - [Site with geometry](#site-with-geometry)
  - [Space as part of a Site](#space-as-part-of-a-site)
  - [A Building as part of the Site and Postal Code](#a-building-as-part-of-the-site-and-postal-code)
  - [A Building&#39;s 2d representation (footprint)](#a-buildings-2d-representation-footprint)
  - [An enclosed space that is part of a building](#an-enclosed-space-that-is-part-of-a-building)
  - [A building changing to have four residential apartments](#a-building-changing-to-have-four-residential-apartments)
  - [The envelope of a building and the envelope of an apartment](#the-envelope-of-a-building-and-the-envelope-of-an-apartment)
  - [Shared walling between two building units](#shared-walling-between-two-building-units)
  - [Access to a structure](#access-to-a-structure)
  - [Adding a new storey to a building](#adding-a-new-storey-to-a-building)
  - [Size and type of roofing material](#size-and-type-of-roofing-material)
  - [A gas boiler at a maisonette](#a-gas-boiler-at-a-maisonette)
  - [Measuring carbon emissions](#measuring-carbon-emissions)
  - [Replacing a boiler](#replacing-a-boiler)
  - [A pitched roof with 200mm loft insulation](#a-pitched-roof-with-200mm-loft-insulation)
  - [A domestic UK Energy Performance Certificate of Class C with an 73 Environmental Impact](#a-domestic-uk-energy-performance-certificate-of-class-c-with-an-73-environmental-impact)
- [OS National Geographic Database (OS NGD) Integration Examples](#os-national-geographic-database-os-ngd-integration-examples)
  - [Phase 1A: Structure and Building Patterns](#phase-1a-structure-and-building-patterns)
    - [Site Classification Examples](#site-classification-examples)
      - [Hotel Site (Old Park Hotel)](#hotel-site-old-park-hotel)
      - [Public Park (Puckpool Park)](#public-park-puckpool-park)
      - [Country Park (Fort Victoria Country Park)](#country-park-fort-victoria-country-park)
      - [Industrial Park (Langbridge Business Centre)](#industrial-park-langbridge-business-centre)
      - [Fire Station (Freshwater Fire Station)](#fire-station-freshwater-fire-station)
      - [Electricity Substation (Shanklin Minor Substation)](#electricity-substation-shanklin-minor-substation)
      - [Solar Power Facility (Newtown Solar Farm)](#solar-power-facility-newtown-solar-farm)
      - [Wastewater Treatment Works (Sandown)](#wastewater-treatment-works-sandown)
    - [Physical Structure Examples](#physical-structure-examples)
      - [Transmission Pylon (Wootton)](#transmission-pylon-wootton)
      - [Bridge (Newtown Bridge)](#bridge-newtown-bridge)
      - [Pier (Ryde Pier)](#pier-ryde-pier)

## Location identified by UK Postal Code with Geosparql geometry

```
{% include-markdown "../examples/illustration1.ttl" %}
```

[Link](../examples/illustration1.ttl)

## Site with geometry

```
{% include-markdown "../examples/illustration2.ttl" %}
```

[Link](../examples/illustration2.ttl)

## Space as part of a Site

```
{% include-markdown "../examples/illustration2a.ttl" %}
```

[Link](../examples/illustration2a.ttl)

## A Building as part of the Site and Postal Code

```
{% include-markdown "../examples/illustration3.ttl" %}
```

[Link](../examples/illustration3.ttl)

## A Building's 2d representation (footprint)

```
{% include-markdown "../examples/illustration4.ttl" %}
```

[Link](../examples/illustration4.ttl)

## An enclosed space that is part of a building

```
{% include-markdown "../examples/illustration5.ttl" %}
```

[Link](../examples/illustration5.ttl)

## A building changing to have four residential apartments

```
{% include-markdown "../examples/illustration6.ttl" %}
```

[Link](../examples/illustration6.ttl)

## The envelope of a building and the envelope of an apartment

```
{% include-markdown "../examples/illustration6a.ttl" %}
```

[Link](../examples/illustration6a.ttl)

## Shared walling between two building units

```
{% include-markdown "../examples/illustration7.ttl" %}
```

[Link](../examples/illustration7.ttl)

## Access to a structure

```
{% include-markdown "../examples/illustration8.ttl" %}
```

[Link](../examples/illustration8.ttl)

## Adding a new storey to a building

```
{% include-markdown "../examples/illustration9.ttl" %}
```

[Link](../examples/illustration9.ttl)

## Size and type of roofing material

```
{% include-markdown "../examples/illustration10.ttl" %}
```

[Link](../examples/illustration10.ttl)

## A gas boiler at a maisonette

```
{% include-markdown "../examples/illustration11.ttl" %}
```

[Link](../examples/illustration11.ttl)

## Measuring carbon emissions

```
{% include-markdown "../examples/illustration12.ttl" %}
```

[Link](../examples/illustration12.ttl)

## Replacing a boiler

```
{% include-markdown "../examples/illustration13.ttl" %}
```

[Link](../examples/illustration13.ttl)

## A pitched roof with 200mm loft insulation

```
{% include-markdown "../examples/illustration14.ttl" %}
```

[Link](../examples/illustration14.ttl)

## A domestic UK Energy Performance Certificate of Class C with an 73 Environmental Impact

```
{% include-markdown "../examples/illustration15.ttl" %}
```

[Link](../examples/illustration15.ttl)

---

# OS National Geographic Database (OS NGD) Integration Examples

The following examples demonstrate the IES Building ontology patterns for integrating Ordnance Survey National Geographic Database (OS NGD) Feature Collections. These examples use real data from the VISTA system (Isle of Wight) with actual GeoSPARQL geometries.

## Phase 1A: Structure and Building Patterns

Phase 1A covers the OS NGD Building, Site, and Structure Feature Collections, demonstrating two primary patterns:

1. **Site with Orthogonal Classification**: Features typed as `ies:Site` with classification instances indicating their function (e.g., `blg-class:Hotel`)
2. **Physical Structure as Primary Type**: Features typed directly as physical structure classes (e.g., `building:Pylon`, `building:Bridge`) which are subclasses of `ies:ArtificialFeature`

### Site Classification Examples

These examples demonstrate the pattern where a feature is typed as `ies:Site` and classified using `blg-class:*` classification instances. This separates WHAT something physically IS (a Site) from HOW it is USED or CLASSIFIED.

#### Hotel Site (Old Park Hotel)

```
{% include-markdown "../examples/ex-osngd-hotel.ttl" %}
```

[Link](../examples/ex-osngd-hotel.ttl)

#### Public Park (Puckpool Park)

```
{% include-markdown "../examples/ex-osngd-public-park.ttl" %}
```

[Link](../examples/ex-osngd-public-park.ttl)

#### Country Park (Fort Victoria Country Park)

```
{% include-markdown "../examples/ex-osngd-country-park.ttl" %}
```

[Link](../examples/ex-osngd-country-park.ttl)

#### Industrial Park (Langbridge Business Centre)

```
{% include-markdown "../examples/ex-osngd-industrial-park.ttl" %}
```

[Link](../examples/ex-osngd-industrial-park.ttl)

#### Fire Station (Freshwater Fire Station)

```
{% include-markdown "../examples/ex-osngd-fire-station.ttl" %}
```

[Link](../examples/ex-osngd-fire-station.ttl)

#### Electricity Substation (Shanklin Minor Substation)

```
{% include-markdown "../examples/ex-osngd-substation.ttl" %}
```

[Link](../examples/ex-osngd-substation.ttl)

#### Solar Power Facility (Newtown Solar Farm)

```
{% include-markdown "../examples/ex-osngd-solar-power.ttl" %}
```

[Link](../examples/ex-osngd-solar-power.ttl)

#### Wastewater Treatment Works (Sandown)

```
{% include-markdown "../examples/ex-osngd-wastewater.ttl" %}
```

[Link](../examples/ex-osngd-wastewater.ttl)

### Physical Structure Examples

These examples demonstrate the pattern where a feature is typed directly as a physical structure class (subclass of `ies:ArtificialFeature`). This is used when the primary identity of the feature is its physical form rather than its site function.

#### Transmission Pylon (Wootton)

```
{% include-markdown "../examples/ex-osngd-pylon.ttl" %}
```

[Link](../examples/ex-osngd-pylon.ttl)

#### Bridge (Newtown Bridge)

```
{% include-markdown "../examples/ex-osngd-bridge.ttl" %}
```

[Link](../examples/ex-osngd-bridge.ttl)

#### Pier (Ryde Pier)

```
{% include-markdown "../examples/ex-osngd-pier.ttl" %}
```

[Link](../examples/ex-osngd-pier.ttl)


---

*© Crown Copyright 2020-2026*