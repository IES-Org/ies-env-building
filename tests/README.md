# Tests

There are three main categories of tests:

1. Ontology technical key performance indicators (KPIs)
1. Sample data validation tests
1. Competency tests

## Technical Key Performance Indicators (KPIs)

Here we define and report on our expectations for the ontology in general.  We have four KPIs and associated thresholds:

1. Every `rdfs:Class`, `owl:ObjectProperty`, and `owl:DataProperty` **must** have an `rdfs:label`.
1. Every `rdfs:Class`, `owl:ObjectProperty`, and `owl:DataProperty` **must** have an `rfs:comment` that acts as a definition.
1.  Every `rdfs:Class`, `owl:ObjectProperty`, and `owl:DataProperty` **may** have `skos:note`s that provide further background information and explanation.
1.  Every `rdfs:Class`, `owl:ObjectProperty`, and `owl:DataProperty` **may** have `skos:exmaple`s that highlight how to use the associated ontology item.

## Sample data validation tests

The formal interpretation of `rdfs:domain` and `rdfs:range` is that they allow for the inference
of class membership for subjects (`rdfs:domain`) and objects (`rdfs:range`) of RDF triples based on the specified properties.

For example:

>If a property `ex:hasName` has an `rdfs:domain` of `ex:Person`, and there is a triple `<ex:John ex:hasName "John">`, it can be inferred that `ex:John` is an instance of `ex:Person`.

In ontology development, we **do not** follow this approach.  Rather, we are attempting to prove that the sample data conforms to the intention of the ontology.  In this setting if this proof fails, we either have an error in the ontology or an error in the sample data.

Either of these would need attention.  Zero errors are allowed from this test.

## Competency questions

Given, clean sample data that conforms to the ontology, we provide example `SPARQL` queries and the expected result from running the query.

This allows for regression testing and illustrates how to ontology supports the questions the users need to have answered.


## ToDo:

  - Test setup instructions
  - How to run tests
  - Test coverage information
  - Required tools/dependencies
