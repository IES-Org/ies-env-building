# Competencies - Examples

We illustrate a number of queries to address various dimensions of the sample data provided.  Each sample .json file has been transcribed to .ttl files in full or in part.  These files form the combined test data for the queries that follow.

## Table of Contents

- [EPC Category C or Worse](#find-all-building-units-with-an-energy-performance-certificate-of-category-c-or-worse)
- [EPC Rating &gt; 75](#find-all-building-units-with-an-energy-performance-rating-of-better-than-75)
- [Unit for Certificate 8835...7906](#describe-the-make-up-of-the-building-unit-corresponding-to-certificate-8835-7022-4639-9107-7906-in-the-epc-register-of-england-and-wales)
- [South Facing Roof Areas](#list-buildings-by-their-south-facing-roof-areas-in-descending-order)
- [Households Examples](#households-examples)

In order to reproduce the results here you need to get the following files into a rdf triple store:

**Ontology files**

- [ies-env-building-classification.ttl](../specification/ies-env-building-classification.ttl)
- [ies-env-building.ttl](../specification/ies-env-building.ttl)

**Sample data files**

- [42_alltan_place_partial.ttl](../examples/42_alltan_place_partial.ttl)
- [fairwinds.ttl](../examples/fairwinds.ttl)
- [napoleon_full.ttl](../examples/napoleon_full.ttl)
- [rde_hospital.ttl](../examples/rde_hospital.ttl)
- [rosemountterrace6_partial.ttl](../examples/rosemountterrace6_partial.ttl)
- [woodbine_full.ttl](../examples/woodbine_full.ttl)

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

---

*© Crown Copyright 2020-2026*
