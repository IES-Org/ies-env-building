# Testing technical features using SHACL

We recommend domain ontologies conform to some basic technical standards related to the use of standard predicates and annotation properties.

## Table of Contents

- [Testing technical features using SHACL](#testing-technical-features-using-shacl)
- [Mandatory predicates](#mandatory-predicates)
- [Recommended](#recommended)
- [Usage](#usage)
- [Results](#results)

## Mandatory predicates

We regard the following as mandatory and therefore they should be present in every Class and Property:

-`rdfs:comment` used to provide a definition

-`rdfs:label` relied on by user interfaces and automated reports

We expect 100% conformance with these.

## Recommended

It is useful to use `skos` predicates to further elaborate on each Class and Property:

-`skos:note` used to add annotations beyond the basic definition

-`skos:example` used to provide human readable examples of the Class or Property

We simply monitor the use of these predicates and report them as the overall key performance metrics.

## Usage

To see help for the runner, use:

```bash
python <PATH_TO>/ontology_kpi_test_runner.py --help
```

This command displays the help message for the runner.

Or, if using Poetry:

```bash
oetry run kpi-runner
```

This command runs the KPI runner using Poetry.

The output will look like:

```
usage: kpi-runner [-h] [--kpi_directory KPI_DIRECTORY] [--new_ontology NEW_ONTOLOGY] [--results RESULTS]

Run all shacl validations in a given directory

options:
  -h, --help            show this help message and exit
  --kpi_directory KPI_DIRECTORY
                        Path to kpi directory
  --new_ontology NEW_ONTOLOGY
                        Path to the new ontology
```

We have placed the standard KPI SHACL files in the KPI sub-directory.

## Results

The standard SHACL results for each file in the KPI directory are written to individual result ttl files.
