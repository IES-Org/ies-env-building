# Notation

In this domain ontology we adopt the following standards for diagrams.

Consider the following diagram from [properties.md](properties.md) which shows a maisonette with a natural gas boiler.  The purpose here is not deal with the content of this illustration; rather to explain the symbols and colours used throughout this domain ontology. 

![illustration 11](../diagrams/rendered/illustration11_diagram.png)

All diagrams have containers for each namespace.  Here you see all five containers: `ies-common`, `ies-extension`, `ies-building`- this ontology, `classification` in this domain, and sample `data`.

The legend below highlights the way in which the diagram can be interpreted:

![generic](../diagrams/rendered/generic%20class.png)

Where,

x can take on the following values:

- C - to indicate a class
- I - to indicate an individual [^1]
- n - to indicate the number of Classes of which it is an instant in the case of multiple `rdfs:type` statements.

[^1]: The top level shown is always I as no further super classes are shown

<< xxx >> xxx is the immediate super class. [^2]

[^2]: We do not show the supe class stereotype for data instances.

We adopt the following colour palette closely following that of `ies-common`:

<span style="display:inline-block; width:12px; height:12px; background:#000000;"></span> Data Instance

<span style="display:inline-block; width:12px; height:12px; background:#D3D3D3;"></span> owl:ObjectProperty

<span style="display:inline-block; width:12px; height:12px; background:#34ebd6;"></span> ies:ClassOfClassOfElement

<span style="display:inline-block; width:12px; height:12px; background:#34a5eb;"></span> ies:ClassOfElement

<span style="display:inline-block; width:12px; height:12px; background:#ebe134;"></span> ies:Entity

<span style="display:inline-block; width:12px; height:12px; background:#f5c720;"></span> ies:State

<span style="display:inline-block; width:12px; height:12px; background:#00ccff;"></span> ies:ClassOfState

<span style="display:inline-block; width:12px; height:12px; background:#FFC0CB;"></span> ies:Event

<span style="display:inline-block; width:12px; height:12px; background:#FFA500;"></span> ies:PeriodOfTime

<span style="display:inline-block; width:12px; height:12px; background:#eeeeee;"></span> default

The diagram below is the legend for relationships:

![lines](../diagrams/rendered/line%20legend.png)

Giving the following interpretation:

```
:E rdfs:subClassOf :F .
:G ies:powertype :H .
:A :property :B .
:C a :D .
```