# building:isHeatedBy

**Label(s):** is Heated By

**Comment(s):**
- A `building:isServicedBy` relationship that obtains between a state of a structure unit or space and the heating system that is put in place for heating it; a structure unit or space state can be heated even by a heating system that is located far away from it: for example, a flat can be heated by a community heating system whose heat production system is installed in another part of the building; when a heating system heats an entire structure unit, the relation building:isHeatedBy obtains between the entire structure unit state and the heating system, as well as between each individual space and the heating system

## rdf:type

- owl:ObjectProperty

## rdfs:range

- building:HeatingSystem

## rdfs:subPropertyOf

- building:isServicedBy

## skos:note

- "from RC1 rdfs:domain building:StructureUnitOrSpaceState"

![Generated Diagram](cbd_diagrams/building_isHeatedBy_cbd.png)

[Return to Index](INDEX.md)