---
title: IES Building Specification
description: Detailed specification of the Information Exchange Standard Building Domain Ontology
---

*Version: 1.0.0*  
*Last Updated: 2026-02-09*  
*© Crown Copyright 2020-2026*

# IES Building Specification

This section contains the complete specification of the Information Exchange Standard (IES) Building ontology, including all class and property definitions, diagrams, and explanatory material.

## Background

The ontology caters for:

- Base classes to define Artificial Features, Sites, Structures, Buildings, Building Units, Envelopes, Parts of Building Units
- Classes and relationship to record data about the energy performance of building units as envisaged by UK EPC SAP processes.  These have been refined with consideration of the ECO4 and Trustmark processes
- Classes and relationships to describe the households that own or reside in the buildings and building units
- Classifications of Artificial Features according to OS National Geographic Data Code Sets.

## Source Ontologies

All original ontologies are found in {RepoRoot}/specification/ontology. All documentation is derived from this source of truth.

The ontology consists of 3 files:

[ies-extension](ies-extension-alpha.ttl): Some extension to ies classes and properties that are seen as spanning multiple domains and are likely to be proposed for future versions of ies.

[ies-building](ies-building-alpha.ttl): The main domain ontology

[ies-building-classification](ies-building-classification-alpha.ttl): A classification layer that follows the `ies:powertype` pattern.  It can be though of as "built-in" classifications.  This file can be modified or replaced in settings that require different classification schemes.

---

## Available Formats

### ies-extension

- [turtle](./ies-extension-alpha.ttl)
- [json-ld](./ies-extension.json-ld)
- [n3](./ies-extension.n3)
- [nt](./ies-extension.nt)
- [xml](./ies-extension.xml)

### ies-building

- [turtle](./ies-building-alpha.ttl)
- [json-ld](./ies-building.json-ld)
- [n3](./ies-building.n3)
- [nt](./ies-building.nt)
- [xml](./ies-building.xml)

### ies-building-extension

- [turtle](./ies-building-classification-alpha.ttl)
- [json-ld](./ies-building-classification.json-ld)
- [n3](./ies-building-classification.n3)
- [nt](./ies-building-classification.nt)
- [xml](./ies-building-classification.xml)

## Related Documentation

- [Core Concepts](../user-guides/concepts.md)
- [User Guides](../user-guides/index.md) - Balance of the user oriented content

---

*© Crown Copyright 2020-2026*