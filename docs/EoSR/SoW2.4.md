# End of Sprint Review 2.4

## ies-building as-at 2025-02-25

---

# Objective

Publish v1.0.0 of the `ies-building` domain ontology under the new IES governance and publication mechanisms

We envisage three packets of work arranged in 'features':

    - Feature 1: Identify a (residential) unit
    - Feature 2: Record basic energy performance certificate (EPC) data
    - Feature 3: Record details supporting the EPC awarded
    - Feature 4: Record details of heating systems and fuel types

For each of these work proceeds in three sequential activities:

    1. Development
    2. Testing
    3. Prepare for QA review  

---

# Status

`ies:building` has completed a first pass QA review (Matteo).  10 issues/observations were raised. 9 of the 10 resulted in no change or minor change to the domain ontology.

One relates to the 'fusion' deployment within the domain ontology, and needs more attention.  There seems to be some conflict between powertypes and FiniteClassOfElement that needs further analysis; which is planned for the next sprint.

---

# Additional work

In addition to work on `ies:building` we:

- assisted with `ies:geo` setup on github (not yet complete)
- tested IRIS data for conformance with `ies:building`.  A meeting is being set up to review the results and the implications for the wider programme around IRIS.