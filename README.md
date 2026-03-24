[![IES Logo](docs/assets/images/logos/IES-logo-dark.png)](docs/assets/images/logos/IES-logo-dark.png)

## IES Environment Building

This repository contains the development artifacts for the IES Environment Building ontology module. It follows the standard IES ontology development repository structure and incorporates shared IES tools and GitHub workflows.

> This repository is public and forms part of the Information Exchange Standard initiative and is currently under the custodianship of the Department for Business and Trade (UK), acting on behalf of a cross-government group of stakeholders.

This code is licensed under the MIT License (see [LICENSE.md](LICENSE.md)).

**Note:** All documentation in this repository is licensed under the Open Government Licence v3.0 (OGL-3.0).

For full terms, see [OGL_LICENSE.md](OGL_LICENSE.md).

## Table of Contents

- [IES Environment Building](#ies-environment-building)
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

This repository contains **both source code and documentation**, each covered by different licences:

- **Code**: Licensed under the **[MIT License](LICENSE.md)**
- **Documentation**: Licensed under the **[Open Government Licence v3.0 (OGL-UK-3.0)](OGL_LICENSE.md)**

By contributing to this repository, you agree that your contributions will be licensed under these terms.

© Crown copyright (2020–2026)

## Attribution

When using this ontology, you must include the attribution: [© Crown Copyright 2024-2026 (Department for Business and Trade)](https://www.nationalarchives.gov.uk/information-management/re-using-public-sector-information/uk-government-licensing-framework/crown-copyright/).

## Acknowledgements

This repository has benefited from collaboration with various organisations. For a list of acknowledgments, see [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md).

## Third Party Components

This project includes third party software and tools under different licenses. See individual dependency documentation for details.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for a list of changes in each release.

## Version

Current version information is maintained in the [VERSION](VERSION) file.

## Vulnerability Disclosure

GOV.UK Pay aims to stay secure for everyone. If you are a security researcher and have discovered a security vulnerability in this repository, we appreciate your help in disclosing it to us in a responsible manner. Please refer to our [vulnerability disclosure policy](https://www.gov.uk/help/report-vulnerability) and our [security.txt](https://vdp.cabinetoffice.gov.uk/.well-known/security.txt) file for details.
