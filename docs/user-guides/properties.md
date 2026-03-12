# Various properties in ies-env-building

`ies-env-building` follows the IES pattern of using class instances instead of properties for properties that are at the intrinsic of the Element; like Mass or Volume.  Instead of saying "Bob hasHairColour 'red'", we prefer: "There is a state of Bob's hair when it is an instance of RedThings".

In other cases we establish relationships and utilise `qudt` for units and quantities.

---

## Table of Contents

- [Counting Things](#counting-things)
  - [Number of Storeys](#number-of-storeys)
- [Measuring Things](#measuring-things)
  - [Roof Area](#roof-area)
- [Object Properties](#object-properties)

---

## Counting Things

The `ies-env-building` original requirements set out two properties that were a count of some kind: Number Of Storeys (of a Building), and Number of Open Fireplaces.  We illustrate here the IES approach using `ies:FiniteClassOfElement` and the IES property `ies:finiteMembershipCount` to counting things.  More details can be found in the IES documentation.

### Number of Storeys

Suppose we have a building the in 2024 consisted of 5 storey's, which during 2025 had an additional storey added. This is illustrated in the turtle below.

```
{% include-markdown "../examples/illustration9.ttl" %}
```

[Link](../examples/illustration9.ttl)

**Note:** This is simply the standard deployment of the `ies:FiniteClassOfElement` pattern.  It is included here for completeness and to highlight an additional requirement on data providers.

`ies:eachIsPartOf` links Class to the state of the building in such a way that were we to come to know about a specific Storey of the building, we would expect it to be listed as `ies:isPartOf` the building state.

`rdfs:subClassOf building:Storey` indicates that all instances of this Class are indeed `building:Storey`s.

This arrangement is shown in the diagram below:

![Illustration 9](../diagrams/rendered/illustration9_diagram.png)

## Measuring Things

### Roof Area

Consider a building with a 2500m2 thatch roof.  We would record it as follows:

```
{% include-markdown "../examples/illustration10.ttl" %}
```

[Link](../examples/illustration10.ttl)

![Illustration 10](../diagrams/rendered/illustration10_diagram.png)

## Object Properties

Other properties follows the standard pattern used in `rdfs` and can be found in the detailed specification.

For example, consider a building unit that has a mains gas boiler.  The rdf snippet below illustrates this:

```
{% include-markdown "../examples/illustration11.ttl" %}
```

[Link](../examples/illustration11.ttl)

![Illustration 11](../diagrams/rendered/illustration11_diagram.png)
