[![IES Logo](docs/assets/images/logos/IES-logo-dark.png)](docs/assets/images/logos/IES-logo-dark.png)

# IES Environment Building

**Repository:** `ies-env-building`

**Description:** `Domain-driven ontology module for buildings and related built-environment concepts within the Information Exchange Standard.`

This repository contains the **IES Environment Building** ontology module.

It is a domain-driven IES repository maintained under the **Environment Domain Working Group**. It contains ontology artefacts, generated specification material, examples, competency queries, user guidance, and supporting documentation for modelling buildings and related built-environment concepts within IES.

This repository forms part of the **Information Exchange Standard (IES)** initiative and is currently under the custodianship of the Department for Business and Trade, acting on behalf of a cross-government group of stakeholders.

---

## Table of Contents

* [Overview](#overview)
* [Repository Status](#repository-status)
* [Governance and Custodianship](#governance-and-custodianship)
* [Repository Contents](#repository-contents)
* [Ontology Artefacts](#ontology-artefacts)
* [Documentation](#documentation)
* [Examples and Competency Questions](#examples-and-competency-questions)
* [Relationship to IES Top and IES Core](#relationship-to-ies-top-and-ies-core)
* [Contributions and Feedback](#contributions-and-feedback)
* [Security](#security)
* [Maintainers](#maintainers)
* [Licensing](#licensing)
* [Attribution and Acknowledgements](#attribution-and-acknowledgements)
* [Release and Version Information](#release-and-version-information)
* [Status of Supporting Material](#status-of-supporting-material)

---

## Overview

The **Information Exchange Standard (IES)** is a UK Government initiative to support consistent, open, and interoperable information exchange across organisations, systems, assets, sectors, and domains.

IES is designed to be modular and extensible. IES Top and IES Core provide the shared ontology foundation, while domain-driven repositories provide extensions for specific areas of subject matter expertise.

The **IES Environment Building** module provides ontology material for representing buildings and related built-environment concepts within the Environment domain.

This repository includes source ontology files, generated serialisations, examples, competency questions, user guidance, and supporting documentation to support adoption, review, and use.

Further information is available on the [IES website](https://www.informationexchangestandard.org).

---

## Repository Status

This is a public IES repository.

The repository contains released and supporting material for the IES Environment Building ontology module. Development and release activity must follow the relevant IES governance, development, and public release processes.

The current repository version is maintained in:

* [VERSION](./VERSION)

Release history is maintained in:

* [CHANGELOG.md](./CHANGELOG.md)

---

## Governance and Custodianship

This is a **domain-driven repository** governed by the Environment Domain Working Group.

The Environment Domain Working Group is responsible for the domain-driven development and stewardship of this module.

Repository-level maintainer, security, and contribution information is provided in dedicated files to ensure clarity, consistency, and ease of access for all users, including those viewing the repository through external tools, documentation sites, or search results.

These files define how the repository is governed, how to report issues or security concerns, and how to engage with the project in a structured way.

* [MAINTAINERS.md](./MAINTAINERS.md)
* [SECURITY.md](./SECURITY.md)
* [CONTRIBUTING.md](./CONTRIBUTING.md)
* [ACKNOWLEDGEMENTS.md](./ACKNOWLEDGEMENTS.md)

---

## Repository Contents

This repository contains:

* [`specification/ontology/`](./specification/ontology/) — source ontology files for the IES Environment Building module
* [`specification/competencies/`](./specification/competencies/) — competency queries associated with the ontology specification
* [`docs/specification/`](./docs/specification/) — generated specification artefacts and serialisations for documentation and publication
* [`docs/examples/`](./docs/examples/) — example RDF data and illustrative material
* [`docs/competencies/`](./docs/competencies/) — competency questions, SPARQL queries, and supporting data used in documentation
* [`docs/user-guides/`](./docs/user-guides/) — user guidance explaining concepts, classifications, properties, events, notation, and usage
* [`docs/diagrams/`](./docs/diagrams/) — rendered diagrams and visual supporting material
* [`docs/assets/`](./docs/assets/) — assets used in documentation, including logos, images, and diagrams
* [`project/design/`](./project/design/) — supporting design and development material
* [`project/sample-data/`](./project/sample-data/) — sample data used to support design, examples, or documentation

---

## Ontology Artefacts

The primary source ontology files are maintained in:

* [`specification/ontology/ies-env-building.ttl`](./specification/ontology/ies-env-building.ttl)
* [`specification/ontology/ies-env-building-classification.ttl`](./specification/ontology/ies-env-building-classification.ttl)

Ordered ontology files are maintained in:

* [`specification/ontology/ordered/`](./specification/ontology/ordered/)

Generated specification artefacts are available under:

* [`docs/specification/`](./docs/specification/)

Generated artefacts may include Turtle, RDF/XML, N3, JSON, and SHACL serialisations where available.

---

## Documentation

User-facing documentation is maintained under:

* [`docs/`](./docs/)

Key documentation areas include:

* [Specification](./docs/specification/)
* [Examples](./docs/examples/)
* [Competency Questions](./docs/competencies/)
* [User Guides](./docs/user-guides/)

The user guides provide explanatory material for concepts, classifications, events, properties, notation, appendices, households, and OS NGD Phase 1A scope and usage.

---

## Examples and Competency Questions

Examples are provided to support understanding and use of the ontology.

Example RDF files are available in:

* [`docs/examples/`](./docs/examples/)

Competency questions and SPARQL queries are available in:

* [`docs/competencies/`](./docs/competencies/)
* [`specification/competencies/`](./specification/competencies/)

These materials are intended to help users understand expected modelling patterns and test whether the ontology supports relevant information exchange requirements.

---

## Relationship to IES Top and IES Core

IES Environment Building is a domain-driven ontology module.

It builds from, extends, or aligns with IES Top and IES Core. IES Top and IES Core provide the shared ontology foundation used across domain-driven development within IES.

Changes in this repository may relate to concepts defined in IES Top and IES Core. Amendments to IES Top or IES Core are managed through separate repositories and governance processes.

---

## Contributions and Feedback

We welcome:

* feedback and structured suggestions
* bug reports and clarifications
* requests for extensions or additional documentation
* comments on examples, competency questions, or explanatory material

For general issues or proposed changes, please open a GitHub issue in this repository and use the most appropriate issue template.

Before raising a new issue, please check whether a related issue already exists.

At this time, direct public pull requests may not be accepted unless they are part of an approved contribution route.

Please see:

* [CONTRIBUTING.md](./CONTRIBUTING.md) for contribution guidelines
* [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) for expected behaviour and reporting concerns
* [MAINTAINERS.md](./MAINTAINERS.md) for repository maintainer information

---

## Security

Security concerns must not be raised through public GitHub issues.

If you believe you have identified a security vulnerability or security-sensitive concern relating to this repository, follow the responsible disclosure process in:

* [SECURITY.md](./SECURITY.md)

---

## Maintainers

Repository maintainer information is maintained in:

* [MAINTAINERS.md](./MAINTAINERS.md)

For general issues, please use GitHub Issues rather than contacting maintainers directly. This supports transparency and traceability.

---

## Attribution and Acknowledgements

When using material from this repository, include the attribution specified in:

* [NOTICE.md](./NOTICE.md)

Acknowledgements are maintained in:

* [ACKNOWLEDGEMENTS.md](./ACKNOWLEDGEMENTS.md)

---

## Release and Version Information

The current version is recorded in:

* [VERSION](./VERSION)

Changes are recorded in:

* [CHANGELOG.md](./CHANGELOG.md)

Public releases must follow the relevant IES public release process. Release records should make clear what has changed, what version has been released, and whether any compatibility, migration, or implementation considerations apply.

---

## Status of Supporting Material

Some folders may contain supporting design, sample, or development material used to explain or validate the ontology.

Where supporting material is not itself part of the normative ontology specification, it should be treated as explanatory or illustrative unless explicitly stated otherwise.

The authoritative ontology source files are maintained under:

* [`specification/ontology/`](./specification/ontology/)

Generated publication artefacts are maintained under:

* [`docs/specification/`](./docs/specification/)

---

## Licensing

This repository contains source code, ontology artefacts, and documentation. Different licence terms may apply to different types of material.

* **Code and software material** — licensed under the [MIT License](./LICENSE.md)
* **Documentation** — licensed under the [Open Government Licence v3.0 (OGL-UK-3.0)](./OGL_LICENSE.md)

By contributing to this repository, you agree that your contributions will be licensed under these terms.

© Crown copyright (2020–2026)

---

## Attribution and Acknowledgements

When using material from this repository, include the attribution specified in:

* [NOTICE.md](./NOTICE.md)

Acknowledgements are maintained in:

* [ACKNOWLEDGEMENTS.md](./ACKNOWLEDGEMENTS.md)

---

## Release and Version Information

The current version is recorded in:

* [VERSION](./VERSION)

Changes are recorded in:

* [CHANGELOG.md](./CHANGELOG.md)

Public releases must follow the relevant IES public release process. Release records should make clear what has changed, what version has been released, and whether any compatibility, migration, or implementation considerations apply.

---

## Status of Supporting Material

Some folders may contain supporting design, sample, or development material used to explain or validate the ontology.

Where supporting material is not itself part of the normative ontology specification, it should be treated as explanatory or illustrative unless explicitly stated otherwise.

The authoritative ontology source files are maintained under:

* [`specification/ontology/`](./specification/ontology/)

Generated publication artefacts are maintained under:

* [`docs/specification/`](./docs/specification/)

