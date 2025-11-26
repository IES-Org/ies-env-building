# Motivation for RC2

## Background

`ies-building` is currently in v1.0.0 release candidate 1.  Work on user guidance documentation has commenced for this release.  It currently has just over 600 classes which is larger than the current `ies-common` on which it is based.  This seems too high and we want to recommend some simplifications.

In addition, in reviewing the release candidate for extension into the balance of the Ordnance Survey National Geographic Data, further refinements and simplifications are indicated.

In this short note, we summarise the issues and suggest a scope of work for rc2 to commence in the next Scope of Work.

## Diagnosis and suggestions

### Multiple hierarchies for each class

It has been assumed that for any new class, `:NewThing`, we would also need `:NewThingState`, `:ClassOfNewThing`, `:ClassOfNewThingState`, `:ClassOfClassOfNewThing`, and `:ClassOfClassOfNewThingState`.  This means that *any* new class is actually adding 6 class definitions to the domain ontology.

We are new suggesting that this is unnecessary. For example, say we were to add `:Roof` and `:Floor`, do we need `:RoofState` and `:FloorState`?  When using the ontology, we would say:

```turtle
ex:MyRoof a :Roof .

ex:MyRoofNow a :RoofState ;
    ies:isStateOf :MyRoof .
```

But we know that `:MyRoof` is an instance of `:Roof`.  So we could just as easily asserted

```turtle
ex:MyRoof a :Roof .

ex:MyRoofNow a :State ;
    ies:isStateOf :MyRoof .
```

saving the need for the extra classes.

### Classification Pattern

In a similar vain, we make extensive use of the powertype pattern.  We need to review it to ensure that it follows the `ies` guidance of only being used when there are indeed multiple categories for a particular class.

### Building Material and Fuel Type Taxonomies

We provide quite detailed taxonomies for both building materials and fuel types.  These involve an interpretation of the `ies:Stuff` pattern that may not be what was intended by the authors of `ies`.  The intended use will be raised with them under a separate process.  Here we consider the need for the taxonomies in this domain.

For example, we have to assert that a "roof is made of tile".  To do so, we placed `:Tile` in the building material taxonomy and introduced the `:madeOf` relationship.  It could be argued that we could just as easily have asserted "the **tile roof** is part of the building";  having a `:TileRoof` as a `rdfs:subClassOf` `:Roof`.  This may obviate the need for these hierarchies.

### Sections

Another area where we have parallel hierarchies are where we consider sections of walls, floors etc.  So we have `:Roof`, `:RoofSection`; `:Floor`, `:FloorSection` and so on.  There may be a simplification where we can have just `:AllOrPartOfRoof`, `:AllOrPartOfFloor` etc; since we make extensive use of `ies:isPartOf`, we can easily work out which is the part (section) because it is explicitly stated via `ies:isPartOf`.

### Structure Unit

Finally we also have `:StructureUnit` which is defined as an aggregation of `:Spaces`.  Since `:Space` can have parts this separate class may no longer be necessary other than to set out that a grouping of `:Spaces`. It may in fact be an `ies:Asset` something that is "man-made ... [or] defined in such a way as to specify ownership.", which can be simply handled as such.

```turtle
ex:MyBuilding a :Structure .

ex:MyApartment a :Space, ies:Asset ;
    ies:isPartOf :MyBuilding .
```

### Reliance on ies v5.1

Many of the design patterns listed here also require changes in v5.1 which would delay release of `ies-building` until finalisation of v5.1.  This may not be necessary under the assumptions here; which would accelerate our ability to release sooner than v5.1.

## Implications

If everything described here makes sense to be implemented, we can expect a significant simplification (reduction in the number of classes).

In order to confirm this we suggest a piece of work that will tackle the suggestions listed here, modify the sample data and queries accordingly, and perform the necessary regression testing.

