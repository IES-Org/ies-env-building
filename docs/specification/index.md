# IES Building Specification

This section contains the complete specification of the Information Exchange Standard (IES) Building ontology, including all class and property definitions, diagrams, and explanatory material.

---

## Table of contents

- [Background](#background)
- [Source Ontologies](#source-ontologies)
- [Available Formats](#available-formats)
  - [ies-env-building](#ies-env-building)
- [Related Documentation](#related-documentation)

---

## Background

The ontology caters for:

- Base classes to define Artificial Features, Sites, Structures, Buildings, Building Units, Envelopes, Parts of Building Units
- Classes and relationship to record data about the energy performance of building units as envisaged by UK EPC SAP processes.  These have been refined with consideration of the ECO4 and Trustmark processes
- Classes and relationships to describe the households that own or reside in the buildings and building units
- Classifications of Artificial Features according to OS National Geographic Data Code Sets.

## Source Ontologies

All original ontologies are found in {RepoRoot}/specification/ontology. All documentation is derived from this source of truth.

The ontology consists of 2 files:

[ies-env-building](ies-env-building-alpha.ttl): The main domain ontology

[ies-env-building-classification](ies-env-building-classification-alpha.ttl): A classification layer that follows the `ies:powertype` pattern.  It can be though of as "built-in" classifications.  This file can be modified or replaced in settings that require different classification schemes.

## Available Formats

### ies-env-building

- [turtle](./ies-env-building-alpha.ttl)
- [json-ld](./ies-env-building.json-ld)
- [n3](./ies-env-building.n3)
- [nt](./ies-env-building.nt)
- [xml](./ies-env-building.xml)

## Related Documentation

- [Core Concepts](../user-guides/concepts.md)
- [User Guides](../user-guides/index.md) - Balance of the user oriented content

---

*© Crown Copyright 2020-2026*
