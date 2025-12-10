# Various properties in ies-building

`ies-building` follows the IES pattern of using class instances instead of properties wherever possible.  Instead of saying "Bob hasHairColour 'red'", we prefer: "There is a state of Bob's hair when it is an instance of RedThings".

## Counting Things

The `ies-building` original requirements set out two properties that were a count of some kind: Number Of Storeys (of a Building), and Number of Open Fireplaces.  We illustrate here the IES approach using `ies:FiniteClassOfElement` and the IES property `ies:finiteMembershipCount` to counting things.  More details can be found in the IES documentation.

### Number of Storeys

Suppose we have a building the in 2024 consisted of 5 storey's, which during 2025 had an additional storey added. This is illustrated in the turtle below.

```
{% include-markdown "../examples/illustration9.ttl" %}
```

**Note:** This is simply the standard deployment of the `ies:FiniteClassOfElement` pattern.  It is included here for completeness and to highlight an additional requirement on data providers.

`ies-ext:eachIsPartOf` links Class to the state of the building in such a way that were we to come to know about a specific Storey of the building, we would expect it to be listed as `ies:isPartOf` the building state.

`rdfs:subClassOf building:Storey` indicates that all instances of this Class are indeed `building:Storey`s.

This arrangement is shown in the diagram below:

![Illustration 9](assets/illustration9_diagram.png)

### Number of open fireplaces

