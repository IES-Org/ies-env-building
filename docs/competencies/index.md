# competencies Examples

We illustrate a number of queries to address various dimensions of the sample data provided.  Each sample .json file has been transcribed to .ttl files in full or in part.  These files form the combined test data for the queries that follow.

In order to reproduce the results here you need to get the following files into a rdf triple store:

**Ontology files**

- specification/ontology/ies-building-classification.ttl 
- specification/ontology/ies-building.ttl
- specification/ontology/ies-extension.ttl

**Sample data files**

- docs/examples/42_alltan_place_partial.ttl
- docs/examples/fairwinds.ttl
- docs/examples/napoleon_full.ttl
- docs/examples/rde_hospital.ttl
- docs/examples/rosemountterrace6_partial.ttl
- docs/examples/woodbine_full.ttl


## Find all building units with an Energy Performance Certificate of category "C" or worse.

```
{% include-markdown "../competencies/query1.rq" %}
```

## Find all building units with an Energy Performance Rating of better than 75

```
{% include-markdown "../competencies/query2.rq" %}
```

## Describe the make up of the building unit corresponding to certificate "8835-7022-4639-9107-7906" in the EPC register of England and Wales

```
{% include-markdown "../competencies/query3.rq" %}
```

{{ read_csv('woodbine.csv') }}

## List buildings by their south facing roof areas in descending order 

```
{% include-markdown "../competencies/query4.rq" %}
```

## Households Examples

```
{% include-markdown "../competencies/households_competencies.sparql" %}
```