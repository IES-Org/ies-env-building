# User Guide: Recording Health Conditions for ECO4

This ontology is intended for modelling information about health conditions of residents that may make them vulnerable to living in a cold home.

This information helps assess their eligibility for ECO4 grants.

You will typically record:

* the resident, which is a person state (`ies:PersonState`)
* the health condition affecting that resident

Health conditions are ascribed to person *states*, because many conditions affect persons for only a period of their life, not necessarily for their entire life.

# 1. Main Health Condition Categories (ECO4)

The ECO4 guidance identifies four main categories that make persons vulnerable to living in a cold home.

You will typically record one of the following:

| Health condition         | Class to use                                      |
| ------------------------ | ------------------------------------------------- |
| Cardiovascular condition | `building:PersonStateWithCardiovascularCondition` |
| Respiratory disease      | `building:PersonStateWithRespiratoryDisease`      |
| Limited mobility         | `building:PersonStateWithLimitedMobility`         |
| Immunosuppression        | `building:PersonStateWithImmunosuppression`       |

# 2. Recording a Health Condition

To record that a resident has a health condition during a given time period, create a **person state** and assign it the appropriate class.

### Example: Respiratory disease

```
ex:Jack_2025 a building:PersonStateWithRespiratoryDisease .
```

Meaning:

* Jack has/had a respiratory disease in 2025.


# 3. Representing General Vulnerability to Cold Homes

In some cases, you may only know that a resident is vulnerable to living in a cold home, without knowing their specific condition.

In those cases, use the general class `building:PersonStateSensitiveToColdSpaces`.

### Example

```
ex:Helena_2025 a building:PersonStateSensitiveToColdSpaces .
```

Meaning:

* Helena is/was vulnerable to living in a cold home in 2025.


# 4. Choosing the Right Level of Specificity

Model the most specific information available: if the condition is known, record the specific condition:

```
ex:Jack_2025 a building:PersonStateWithRespiratoryDisease .
```

If the condition is unknown, Use the general vulnerability class:

```
ex:Helena_2025 a building:PersonStateSensitiveToColdSpaces .
```

Both approaches can be valid, depending on the available information.

# 5. What Counts as a Health Condition

Health conditions include:

* diseases
* disorders
* injuries
* impairments
* traumas
* certain risk states (e.g. pregnancy)

Not every health-related factor counts; for example, family history of a disease is not considered a health condition.

# 6. Step-by-step Rules of Thumb

When recording data:

1. Identify the resident - namely, a person
2. Identify the person state of interest - usually linked to a year or assessment period
1. Assign them to the relevant health condition class

### Example 

* Resident: Jack
* Year: 2025
* Condition: respiratory disease

Resulting triples:

```
ex:Jack a ies:Person .

ex:Jack_2025 a ies:PersonState ;
    ies:isStateOf ex:Jack ;
    ies:inPeriod ex:year_2025 ;
    a building:PersonStateWithRespiratoryDisease .
```

# 7. Querying Health Conditions

In the ontology, all health condition classes are instances of the meta-class `building:ClassOfPersonStateByHealthCondition`. 

Because they are all instances of a certain meta-class, it is possible to query all health conditions in a general way, without needing to list the conditions one by one.

## Example

You can write a query that will retrieve all the recorded health conditions of the residents from a given household:

```
SELECT ?resident ?health_condition
WHERE {
   ?resident a ies:Person .
   ?state ies:residesIn ?resident .
   ?state ies:isPartOf ?household_state .
   ?household_state ies:residesIn ?building_unit .
   ?building_unit ies:isStateOf ex:158_Constable_Avenue .
   ?building_unit ies:inPeriod ex:year_2025 .
   ?state a ?health_condition .
   ?health_condition a building:ClassOfPersonStateByHealthCondition .
}
```

The query above will return all the residents living at 158 Constable Avenue who have some recorded health condition - together with the respective health condition.
