# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog][keep-change-log]
and this project adheres to [Semantic Versioning][semver].

## [v1.0.1]
- HOTFIX missed examples, change `ies:Area` to `env:Area`

## [V1.0.0] (Released 2026-04-01)

## Re-introduced an extension layer

IES Environment Domain Working Group introduced a layer that applies across the whole environment domain.  Consequently, some of the changes proposed of `ies-common` are housed here and will deprecated in favour of `ies-common` classes as `ies-common` evolves.

### Renamed repo and all associated content to ies-env-building

`ies-env` domain working group requested all environment domains follow the naming pattern of `ies-env-xxx`.

### Removed ies-extension.ttl

IES Steering group suggested removing `ies-extension.ttl` preferring to use git to control and use controlled branches to handle extensions.

## [V1.0.0-RC3] (unreleased at 2026-02-05)

### Added
- **Households ontology:** introduced a comprehensive ontology for households, families, couples, and membership, including age categories, household composition, counting/cardinality patterns, and extensive sample data, competency questions, and user documentation.
- **Building & site modelling:** added and refined site, facility, and geographic feature patterns to align with OS NGD / VISTA Phase 1A concepts, with supporting examples and user guides.
- **Building classifications:** expanded and refined classifications for roofs, walling, glazing, materials, and shapes, including new and renamed `ClassOf*` concepts.
- **Documentation & visuals:** added and expanded user guides, diagrams, and images to illustrate building structures, households, ownership, and counting patterns.

### Changed
- **Ontology refactoring:** significant restructuring and refinement of building, household, and extension ontologies, including prefix changes, class renames, meta-class adjustments, and alignment with reviewed modelling patterns.
- **Naming & prefixes:** standardised class names and namespaces (e.g. roofing, walling, glazing, age categories, ownership relations) across ontologies, data, queries, and documentation.
- **Sample data & queries:** revised sample data models and SPARQL competency questions to reflect updated classifications, counting patterns, and ontology structure.
- **Project structure:** reorganised folders, moved and consolidated ontology, data, documentation, and diagram specification files.

### Fixed
- Numerous **typos, linting issues, and documentation errors** following QA review.
- Minor ontology and specification fixes identified during review and integration.
- Ignored generated site artefacts by adding them to `.gitignore`.

## [V1.0.0-RC2] - 2026-01-28

### Added
- **Energy Performance Certificates (EPC):** introduced `EnergyPerformanceBand`, updated EPC band patterns, and added new examples and sample queries.
- **Heating systems & fuels:** added heating system operation events and support for energy carrier / fuel flows.
- **Building classifications:** expanded classification coverage including building fabric (glazing, walls, floors, roofs), tenure, risk grade, built status, connectivity/physical state, and structure-by-use.
- **Building technical systems:** added `building:TechnicalSystem` and related subclasses.

### Changed
- **SAP / EPC alignment:** renamed `hasSAPRating` to `assessedSAPRating` and aligned associated data models, queries, and documentation.

### Fixed
- Corrected SAP band handling.
- General documentation, navigation, linting, and typo fixes.

## [v1.0.0 RC1] - 2025-08-30

Introduces `ies-building` which provides for:

- Basic ontology of buildings and their parts conforming to IES
- Methods for recording energy performance certificates

[keep-change-log]: https://keepachangelog.com/en/1.0.0/
[semver]: https://semver.org/spec/v2.0.0.html
[Unreleased]: https://github.com/IES-Org/ies-building/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/IES-Org/ies-building/releases/tag/v0.1.0
