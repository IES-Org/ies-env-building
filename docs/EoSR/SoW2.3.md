# End of Sprint Review 2.3

## ies-building as-at 2025-02-12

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

# Where are we

## Feature 1:

[x] Prepare for QA

## Feature 2:

[x] Prepare for QA

## Feature 3:

[x] Prepare for QA

## Feature 4:

[x] Develop

[x] Test

[x] Prepare for QA
---

# Competency Questions from the Requirements

| CQ Number | Description | Status |
|-----------|------------|--------|
| CQ1 | As a retrofit agent, I want to know all the residential properties with a particular energy performance score above or below a certain level. | Done |
| CQ2 | Same as CQ1, but based on a particular EPC letter (A-G). | Done |
| CQ3 | As CQ1 and CQ2, but restricted to a single UK postal code. | Done |
| CQ4 | As in CQ1-3, but for a group of postal codes. | Done |
| CQ5 | As in CQ1-3, but for an area defined by a latitude/longitude boundary. | Done using a minor addition in `building` domain* |
| CQ6 | As in CQ1-3, but for an area defined by a UK Ordnance Survey boundary. | Recommend removing as it is an unlikely use case |
| CQ7 | As in any of CQ1-6, with the specific details of: Window Insulation, Wall Insulation, Floor Insulation, Ceiling Insulation. | Done |
| CQ8 | As in any of CQ1-6, with specific details of the heating systems installed with particular emphasis on the fuel types used. | Done |
| CQ9 | Provide the details of the energy performance review for a single property identified by the UPRN for that property. | Done |

Note: The work in `ies-geo` will have impacts on `ies` and this domain ontology which will require some re-work that has to assessed and scheduled.

---

# Ends