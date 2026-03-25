# IES Building User Guides

This section provides user guides for implementing and utilising the IES Building Ontology in various applications related to building management, energy analysis, and smart building systems.

---

## Table of Contents

- [Table of Contents](#table-of-contents)
- [Overview](#overview)
- [Getting started](#getting-started)
- [RDF Serializations](#rdf-serializations)
  - [When You Don’t Serialize to RDF](#when-you-dont-serialize-to-rdf)

---

## Overview

`ies-env-building` is a domain ontology within the Information Exchange Standard, `ies`, suite of ontologies.  The Information Exchange Standard (IES) is a UK Government initiative to support consistent, open, and interoperable data exchange. It provides a shared semantic foundation that enables public sector organisations to collaborate and integrate systems more effectively.

The standard is designed to be modular and extensible, with support for evolving domain-specific extensions led by diverse teams across government.

## Getting started

By using `ies-env-building`, public sector teams can describe buildings and related assets in a way that is unambiguous, machine-readable, and aligned with other IES domains. This common semantic foundation helps reduce duplication, improves integration, and ensures that information about the built environment can be exchanged and reused reliably across departments and projects.

To begin using the `ies-env-building` ontology:

**1.	Obtain the ontology files**

* Download the latest release in [Turtle](./specification/ies-env-building.ttl), [RDF/XML](./specification/ies-env-building.xml), or [JSON-LD](./specification/ies-env-building.json-ld) format.

**2.	Explore the core concepts**

* Review the [Concept Map](./user-guides/concepts.md) for a high-level overview.
* Use the Glossary for plain-language definitions of classes and properties.

**3.	Try sample data**

* See [Data Examples](./examples/) to understand how to represent a building, an address, or occupancy information using the ontology.

**4.	Run example queries**

* Use the [SPARQL queries](./competencies/) to test retrieval of building data (e.g. “all schools in a given local authority”).

**5.	Integrate with your systems**

* Align your datasets to the ontology terms.
* Validate exchanged data against the ontology using SHACL or your preferred tooling.

By following these steps, you can start modelling building-related information in a way that is consistent with the wider IES suite, ensuring interoperability with other domains such as people, organisations, and assets.

## RDF Serializations

The `ies-env-building` ontology is available in several RDF serialization formats, which can be found [here](./specification/index.md):

* Turtle (.ttl): human-readable, compact, and easy for development or inspection.
* RDF/XML (.rdf): more verbose, but widely supported by legacy tools.
* JSON-LD (.jsonld): integrates easily with web APIs and JSON-based data pipelines.

These formats all carry the same underlying model — only the syntax differs. Choose the format that best fits your tools and workflows. For example, use Turtle for editing, JSON-LD for exchanging data over APIs, or RDF/XML for compatibility with older software.

### When You Don’t Serialize to RDF

Not every system needs to handle RDF directly. If your applications don’t consume RDF serializations, you can still use the ontology effectively:

* As a controlled vocabulary: Apply the ontology’s class and property names (URIs) directly in your data models, spreadsheets, or databases to ensure consistent terminology.
* For mappings: Align your existing schema (e.g., relational tables, JSON APIs) to ontology terms, even if you continue storing data in non-RDF formats.
* For validation: Use SHACL or other constraint languages against transformed extracts of your data, without storing the full dataset in RDF.
* As documentation: Treat the ontology as the “semantic contract” between systems. Even if data is exchanged in CSV, XML, or JSON, grounding it in ontology terms ensures interoperability.

---

*© Crown Copyright 2020-2026*