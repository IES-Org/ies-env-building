# OS NGD Phase 1A – Scope and Usage Guide

This section provides a **statement of scope** and **practical guidance** on how Phase 1A should be used against real-world data. 

---

## Table of Contents
- [1. What Phase 1A Covers](#1-what-phase-1a-covers)
- [2. What Phase 1A Is For](#2-what-phase-1a-is-for)
- [3. How to Use Phase 1A with Real-World Data](#3-how-to-use-phase-1a-with-real-world-data)
- [4. Typical Usage Pattern](#4-typical-usage-pattern)
- [5. Worked Examples (Informative)](#5-worked-examples-informative)
  - [Bridge – single physical structure](#bridge--single-physical-structure)
  - [Hotel – building with deferred meaning](#hotel--building-with-deferred-meaning)
  - [Country park – site without buildings](#country-park--site-without-buildings)
  - [Electrical substation – facility distinct from buildings](#electrical-substation--facility-distinct-from-buildings)
---

## 1. What Phase 1A Covers

Phase 1A covers the **baseline physical features** required to represent the built environment in a consistent and interoperable way.

Specifically, it supports the representation of:

- **Buildings** – discrete physical structures
- **Building units** – addressable or subdivided parts of buildings
- **Sites** – bounded areas of land associated with activities or assets
- **Facilities** – functionally defined physical assets that may occupy one or more buildings, or none

Phase 1A is intentionally limited to **what exists physically**. It does not cover:

- Ownership or tenure
- Legal, administrative, or planning status
- Operational use, service provision, or organisational responsibility

## 2. What Phase 1A Is For

Phase 1A provides a **stable structural layer** that other datasets and domains can safely attach to.

It is designed to:

- Normalise heterogeneous OS NGD feature data
- Provide a common reference model for buildings, sites, and facilities
- Support joining with non-geospatial datasets (e.g. housing, energy, health, infrastructure)
- Act as the foundation for later phases that introduce additional classifications

## 3. How to Use Phase 1A with Real-World Data

When mapping real-world data:

1. **Identify the physical thing** being described
   - Is it a building, a part of a building, a site, or a facility?

2. **Create a single primary entity** for that thing
   - Do not encode use, purpose, or status at this stage

3. **Attach identifiers and geometry** from OS NGD or other authoritative sources

4. **Relate entities explicitly**
   - Buildings to sites
   - Units to buildings
   - Facilities to buildings or sites

5. **Defer all functional, legal, or social meaning**
   - Add these later using states, roles, assessments, or domain extensions



## 4. Typical Usage Pattern

In practice, Phase 1A data is used as:

- The **anchor layer** for address-based datasets
- The **spatial reference** for household, service, or asset modelling
- The **common join point** between otherwise incompatible datasets

Downstream systems should assume:

- Phase 1A entities are stable
- Semantics such as "hospital", "school", or "residential" are added elsewhere
- Absence of a relationship does not imply absence in the real world

## 5. Worked Examples (Informative)

The following embedded examples illustrate how Phase 1A is applied to typical OS NGD features when working with real-world data. These examples are **informative**, not exhaustive.

### Bridge – single physical structure

```
{% include-markdown "../examples/ex-osngd-bridge.ttl" %}
```

[Link](../examples/ex-osngd-bridge.ttl)

### Hotel – building with deferred meaning

```
{% include-markdown "../examples/ex-osngd-hotel.ttl" %}
```

[Link](../examples/ex-osngd-hotel.ttl)

### Country park – site without buildings

```
{% include-markdown "../examples/ex-osngd-country-park.ttl" %}
```

[Link](../examples/ex-osngd-country-park.ttl)

### Electrical substation – facility distinct from buildings

```
{% include-markdown "../examples/ex-osngd-substation.ttl" %}
```

[Link](../examples/ex-osngd-substation.ttl)
