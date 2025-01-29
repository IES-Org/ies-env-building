# End of Sprint Review 2.2

## ies-building as-at 2025-01-29

---

# Objective

Publish v1.0.0 of the `ies-building` domain ontology under the new IES governance and publication mechanisms

We envisage three packets of work arranged in 'features':

    - Feature 1: Identify a (residential) unit
    - Feature 2: Record basic energy performance certificate (EPC) data
    - Feature 3: Record details supporting the EPC awarded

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

[x] Develop

[x] Test

[ ] Prepare for QA

Note: While testing feature 3 it emerged that we didn't provide an estimate for the integration testing and QA preparation of the fuel types which was handed over from Matteo B.  This requires some further work which we have loaded as Feature 4:  Fuel Types.

We are attempting to complete this by the milestone date, but might go 2-3 days into the next sprint.

---

# Competency Questions from the Requirements

| CQ Number | Description | Status |
|-----------|------------|--------|
| CQ1 | As a retrofit agent, I want to know all the residential properties with a particular energy performance score above or below a certain level. | In-progress |
| CQ2 | Same as CQ1, but based on a particular EPC letter (A-G). | Done |
| CQ3 | As CQ1 and CQ2, but restricted to a single UK postal code. | Done for CQ2 |
| CQ4 | As in CQ1-3, but for a group of postal codes. | Done for CQ2 |
| CQ5 | As in CQ1-3, but for an area defined by a latitude/longitude boundary. | Awaiting Geolocation |
| CQ6 | As in CQ1-3, but for an area defined by a UK Ordnance Survey boundary. | Awaiting Geolocation |
| CQ7 | As in any of CQ1-6, with the specific details of: Window Insulation, Wall Insulation, Floor Insulation, Ceiling Insulation. | In progress |
| CQ8 | As in any of CQ1-6, with specific details of the heating systems installed with particular emphasis on the fuel types used. | Feature 4 |
| CQ9 | Provide the details of the energy performance review for a single property identified by the UPRN for that property. | In progress |

---

# Ends