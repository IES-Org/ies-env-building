[![IES Logo](docs/assets/images/logos/IES-logo-dark.png)](docs/assets/images/logos/IES-logo-dark.png)

## IES Building Ontology Module

This repository contains the development artifacts for the IES Building ontology module. It follows the standard IES ontology development repository structure and incorporates shared IES tools and GitHub workflows.

> **This repository is private and governed by the NDTP InnerSource Licence – Version 1.0.**
> It is intended solely for collaboration among IES-Org teams and authorised suppliers.
> It is **not open source** and must not be disclosed, redistributed, or published externally.

## Table of Contents

- [IES Building Ontology Module](#ies-env-building-ontology-module)
- [Repository Structure](#repository-structure)
- [Licensing](#licensing)
- [Attribution](#attribution)
- [Acknowledgements](#acknowledgements)
- [Third Party Components](#third-party-components)
- [Changelog](#changelog)
- [Version](#version)
- [Vulnerability Disclosure](#vulnerability-disclosure)

## Repository Structure

- [docs](docs/) — Documentation
  - [assets](docs/assets/) — Static resources (images, fonts, scripts, stylesheets) used in documentation and presentations.
  - [competencies](docs/competencies/) — SPARQL queries and related files for competency questions and ontology validation.
  - [diagrams](docs/diagrams/) — Rendered diagrams and their specification illustrating ontology structure and concepts.
  - [index](docs/index/) — Complete specification of the ontology module, including all class and property definitions.
  - [examples](docs/examples/) — Sample instance data and worked examples demonstrating ontology usage in Turtle format.
  - [specification](docs/specification/) — Ontology files in different serialisations.
  - [user-guides](docs/user-guides/) — Explanatory guides, appendices, and conceptual documentation for ontology users.
- [hooks](hooks/) — CI/CD helpers.
- [ies_tools](ies_tools/) — General tools.
  - [src](ies_tools/src/) — Tools related to the development workflow.
  - [tests](ies_tools/tests/) — GitHub CLI workflow test suite.
- [imports](imports/) — Imported ontologies and other files.
- [project](project/) — Describes the project history.
  - [design](project/design/) — Design choices in narrative form.
  - [sample-data](project/sample-data/) — Sample data in .json format.
- [specification](specification/) — Complete specification.
  - [competencies](specification/competencies/) — Competency questions / use cases for IES Building Ontology.
  - [ontology](specification/ontology/) — Location of the `ies-env-building.ttl` ontology.

## Licensing

This repository, including all source code, documentation, configuration files, and related materials, is licensed under the:

**NDTP InnerSource Licence – Version 1.0**See [LICENSE.md](LICENSE.md) for the full licence text.

> ⚠️ This repository is **not open source**.
> Redistribution, disclosure, or publication of any part of this repository is prohibited without the **explicit, written approval** of the IES-Org Management Team.

All intellectual property rights are held by the **Department for Business and Trade (UK)** as the governing entity for the National Digital Twin Programme (NDTP).

## Attribution

When using this ontology, you must include the attribution: [© Crown Copyright 2024-2026 (Department for Business and Trade)][copyright].

## Acknowledgements

This repository has benefited from collaboration with various organisations. For a list of acknowledgments, see [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md).

## Third Party Components

This project includes third party software and tools under different licenses. See individual dependency documentation for details.

## Changelog

See [CHANGELOG.md][CHANGELOG] for a list of changes in each release.

## Version

Current version information is maintained in the [VERSION][VERSION] file.

## Vulnerability Disclosure

GOV.UK Pay aims to stay secure for everyone. If you are a security researcher and have discovered a security vulnerability in this repository, we appreciate your help in disclosing it to us in a responsible manner. Please refer to our [vulnerability disclosure policy][vul] and our [security.txt][sec] file for details.

[CHANGELOG]: CHANGELOG.md
[copyright]: https://www.nationalarchives.gov.uk/information-management/re-using-public-sector-information/uk-government-licensing-framework/crown-copyright/
[docs]: docs/index.md
[sec]: https://vdp.cabinetoffice.gov.uk/.well-known/security.txt
[VERSION]: VERSION
[vul]: https://www.gov.uk/help/report-vulnerability
