# Classifications

IES provides `ies:ClassOfElement` and its various subclasses, which together with the property `ies:powertype` provides a powerful mechanism for classification.

Consider the scenario where we have a `building:BuildingUnit` that begins a shop and is subsequently turned into a residential dwelling.  We can think of this as "Classification By Purpose Of Use".  

The definition of `ies:ClassOfElement` is "An rdfs:Class and an `ies:Thing` whose instances are classes of Element".  We deploy this pattern as follows:

Create a subClassOf of this by subClassing the appropriate ClassOf... class.  In our case `building:ClassOfBuildingUnit`.

```
building:BuildingUnitByPurposeOfUse a rdfs:Class;
  rdfs:subClassOf building:ClassOfBuildingUnit .
```

Instances of this class are automatically[^1] subclasses of `building:buildingUnit` via the `ies:powertype` on `building:BuildingUnit`. 

[^1]: As we do not rely on inference based on `ies:powertype`, it is best practice to set up explicit subclasses.  So we can now define:

```
building:CommercialUnit a building:BuildingUnitByPurposeOfUse ;
  rdfs:subClassOf building:Building .

building:ResidentialDwelling a building:BuildingUnitByPurposeOfUse ;
  rdfs:subClassOf building:Building .
```

And we can use these classifiers in our scenario described above.

```
ex:MyCommercialUnit a building:CommercialUnit .

ex:MyResidentialUnit a building:ResidentialUnit ;
    ies:successorTo ex:MyCommercialUnit .
```

We further, place all of these classification instances into their own file `ies-building-classification.ttl`.  This allows teams to replace the built-in classifiers with their own values.

## Built In Classifiers

We have included a number of useful classifiers.  These classifiers were built from two major sources: Ordnance Survey National Geographic Data (NGD - buildings theme) and the UK Reduced Data SAP for Energy Performance Certificates and extended where appropriate by PAS 2023 which mandates full SAP in retrofit projects.

The NGD classifiers generally applies at the level of `building:Site` and `building:Building` as they are usually sourced from satellite imaging and analysis, while the balance are applicable to `building:BuildingUnit`, `building:Envelope`, or envelope components like `building:Walling`, `building:Roofing`, etc.

## Structure Classifiers

OS NGD data suggests a classifier for both buildings and building unit.  However, an inspection of these reveal that they can be applied to many other structures.  The diagram below set out the position of the classifiers in the overall ontology.

![Structure Classifiers](assets/structure_basic.png)

### Structure By Use

We establish `building:ClassOfStructureByUse` as follows:

The snippet shows the definition of this classifier and a single value.

```
building:ClassOfStructureByUse a rdfs:Class ;
    rdfs:label "Class Of Structure By Use"@en-gb ;
    rdfs:comment "A `ies:ClassOfStructure` that classifies `ies:Structure` by its primary functional use." ;
    rdfs:subClassOf ies-ext:ClassOfStructure .

clayer:ConstructionStructure a rdfs:Class, ies-ext:StructureByUse ;
  rdfs:label "Construction Structure" ;
  rdfs:comment "A `ies:Structure` that is actively involved in the construction process, such as scaffolding, cranes, or temporary buildings used on construction sites." ;
  rdfs:subClassOf ies-ext:Structure .
```

The full list of built-in values is set out below:

- AgricultureAndAquacultureStructure
- AirTransportStructure
- AttractionOrActivityStructure
- CommercialAnimalServicesStructure
- CommercialDistributionOrStorageStructure
- CommercialIndustrialOrManufacturingStructure
- CommercialOtherStructure
- CommercialRetailStructure
- CommunityEmergencyServicesStructure
- CommunityFuneralServicesStructure
- CommunityOtherStructure
- CommunityReligiousStructure
- ConstructionStructure
- ConstructionTransitionalStructure
- DefenceStructure
- EducationStructure
- GovernmentOrPublicAdministrationStructure
- HistoricOrHeritageStructure
- HospitalityAndTemporaryStayStructure
- MedicalOrHealthStructure
- MixedUseStructure
- RailTransportStructure
- ResidentialStructure
- RoadTrackOrPathTransportStructure
- SportsAndRecreationStructure
- UnknownArtificialStructure
- UnknownNaturalStructure
- UtilitiesAndEnvironmentalProtectionStructure
- WaterTransportStructure

### Structure By Physical State

The snippet shows the definition of this classifier and a single value.

```
building:ClassOfStructureByPhysicalState a rdfs:Class ;
    rdfs:label "Class Of Structure By Physical State"@en-gb ;
    rdfs:comment "A `ies:ClassOfStructure` that classifies `ies:Structure` by its physical state." ;
    rdfs:subClassOf ies-ext:ClassOfStructure .

clayer:DerelictStructure a rdfs:Class, building:ClassOfStructureByPhysicalState ;
  rdfs:label "Derelict Structure" ;
  rdfs:comment "A Structure that is in a derelict or severely neglected condition" ;
  rdfs:subClassOf building:Structure .
```

The full list of built-in values is set out below:

- CompletedStructure
- DerelictStructure
- StructureUnderConstruction

## Building Classifiers

The diagram below shows the overarching pattern of powertype and ClassOff... classes that stretches from `ies-building` back into `ies-common`.  Note the repeated pattern of powertypes.  We now explore the various classifiers of `building:Building.

![Building Classifiers](assets/building_powertype.png)

### Building By Function

We introduce the class `building:BuildingByFunction` to create subclasses of `building:Building` differentiated on the basis of their primary function.  The following snippet shows the definition and a single instance.

```
building:ClassOfBuildingByFunction a rdfs:Class ;
    rdfs:label "Class Of Building By Function"@en-gb ;
    rdfs:comment "A `ies:ClassOfBuilding` that classifies `building:Building` by its primary function or use." ;
    rdfs:subClassOf building:ClassOfBuilding .

clayer:Windmill a rdfs:Class, building:ClassOfBuildingByFunction ;
  rdfs:label "Windmill" ;
  rdfs:comment "A Building that is designed to be wind‑driven for milling or pumping and typically comprises an occupiable tower with sails." ;
  rdfs:subClassOf building:Building .
```

The complete list of built-in values is set out below:

- BoatHouse 
- Castle 
- Columbarium 
- Kiln 
- Lighthouse 
- MultistoreyCarPark 
- Pagoda 
- PoliceCallBox 
- RoofedBandstand 
- SignalBox 
- WheelHouse 
- Windmill 

### Building By Top Level Feature

The OS NGD analysis has categories devoted to visible top-level or additional roof features. The following snippet shows the definition and a single instance.

```
building:ClassOfBuildingByTopLevelFeature a rdfs:Class ;
    rdfs:label "Class Of Building By Top Level Feature"@en-gb ;
    rdfs:comment "A `ies:ClassOfBuilding` that classifies `building:Building` by its most prominent physical or structural feature observable via satellite imaging." ;
    rdfs:subClassOf building:ClassOfBuilding .

clayer:BuildingWithMadeSurface a rdfs:Class, building:ClassOfBuildingByTopLevelFeature ;
  rdfs:label "Building And Made Surface" ;
  rdfs:comment "A BuiltEntity that is a man‑made surface which simultaneously serves as the roof to a Building below." ;
  rdfs:subClassOf building:Building .
```

The complete list of built-in values is set out below:

- BuildingWithMadeSurface
- BuildingWithCarParkOnRoof
- BuildingWithPathOnRoof
- BuildingWithDovecot
- BuildingWithLight

#### Usage example

Consider the case of a multi-storey car park with a dovecot on the roof.  This would simply defined as follows

```
@prefix clayer: <- > .

ex:MySpecialBuilding a blg-class:MultistoreyCarPark, clayer:BuildingWithDovecot .
```

and of course we know that it is an instance of `building:Building` via the `ies:powertype` and explicit `rdfs:subClassOf` properties.

### Building By Completion Status

The OS NGD analysis has categories devoted to the completion status of a building.  These are modelled in the same way as `building:ClassOfBuildingByCompletionStatus`.  It has just two values:

- BuildingUnderConstruction
- RuinedBuilding

#### Usage example

Consider a Castle from construction to ruin.  These can easily modelled as follows:

```
ex:MyBuildingStage1 a blg-class:BuildingUnderConstruction .

ex:MyBuildingAsACastle a blg-class:Castle ;
    ies:successorTo ex:MyBuildingStage1 .

ex:MyRuinedCastle a blg-class:Castle, blg-class:RuinedBuilding ;
    ies:successorTo ex:MyBuildingStage1 .
```

For completeness it would be quite acceptable to additionally track these as states of a building as follows:

```
ex:MyBuilding a building:Building .

ex:MyBuildingStage1 ies:isStateOf ex:MyBuilding .

ex:MyBuildingAsACastle ies:isStateOf ex:MyBuilding .

ex:MyRuinedCastle ies:isStateOf ex:MyBuilding .
```

Doing so, provides a single uri to refer to the building over all its states - known as the whole-life object.

### Building By Risk Grade

The following snippet shows the definition and a single instance.

```
building:ClassOfBuildingByRiskGrade a rdfs:Class ;
    rdfs:label "Class Of Building By Risk Grade"@en-gb ;  
    rdfs:comment "A `building:ClassOfBuilding` that classifies `building:Building` by its assessed risk grade, reflecting factors such as high rise, conventional, protected, or system-built construction." ;
    rdfs:subClassOf building:ClassOfBuilding .

clayer:HighRiseBuilding a rdfs:Class, building:ClassOfBuildingByRiskGrade ;
  rdfs:label "High Rise Building" ;
  rdfs:comment "A Building that is classified as high rise in terms of its risk grade, generally defined as a building significantly taller than the surrounding structures, often requiring special safety and evacuation measures." ;
  rdfs:subClassOf building:Building .
```

The complete list of built-in values is set out below:

- ConventionalBuilding
- HighRiseBuilding
- ProtectedBuilding
- SystemBuiltBuilding
- TraditionalBuilding

### Building By Connectivity

The following snippet shows the definition and a single instance.

```
building:ClassOfBuildingByConnectivity a rdfs:Class ;
    rdfs:label "Class Of Building By Connectivity"@en-gb ;
    rdfs:comment "A `ies:ClassOfBuilding` that classifies `building:Building` by its connectivity to neighbouring buildings." ;
    rdfs:subClassOf building:ClassOfBuilding .

clayer:EndConnectedBuilding a rdfs:Class, building:ClassOfBuildingByConnectivity ;
  rdfs:label "End COnnected Building" ;
  rdfs:comment "A Building that is connected to one or more of its neighbours at its end" ;
  rdfs:subClassOf building:Building .
```

The complete list of built-in values is set out below:

- EndConnected
- MultiConnected
- Standalone
- SemiConnected

### Building By Built Status

The following snippet shows the definition and a single instance.

```
building:ClassOfBuildingByBuiltStatus a rdfs:CLass ;
  rdfs:label "Class Of Building By Built Status" ;
    rdfs:comment "A `ies:ClassOfBuilding` that classifies `building:Building` by its built status." ;
    rdfs:subClassOf building:ClassOfBuilding .

clayer:HistoricBuilding a rdfs:Class, building:ClassOfBuildingByBuiltStatus ;
  rdfs:label "Historic Building" ;
  rdfs:comment "A Building recognised as historic due to age, heritage, or cultural significance" ;
  rdfs:subClassOf building:Building .

```

The complete list of built-in values is set out below:

- BuildingComplete
- UnoccupiedBuilding
- PrebuiltBuilding
- HistoricBuilding
- OccupiedBuilding

## BuildingUnit Classifiers

The diagram shows the classifier setup for `building:BuildingUnit`.  The majority of the built-in classifiers have been inspired by the SAP lists for UK Energy Performance.

![Building Unit Classification](assets/buildingunit_powertype.png)

### BuildingUnitByBuiltForm

The following snippet shows the definition and a single instance.

```
building:ClassOfBuildingUnitByBuiltForm a rdfs:Class ;
    rdfs:label "Built Form"@en-gb ;
    rdfs:comment "A `building:ClassOfBuildingUnit` that is a classifier of `building:BuildingUnit` that defines the built form of a Building Unit." ;
    rdfs:label "Built Form" ;
    skos:example "Detached", "Semi-Detached", "End of Terrace" ;
    rdfs:subClassOf building:ClassOfBuildingUnit .

clayer:SemiDetachedBuildingUnit a rdfs:Class, building:ClassOfBuildingUnitByBuiltForm ;
  rdfs:label "Semi-Detached Building Unit" ;
  rdfs:comment "A Building Unit that is a residence sharing one common wall with another residence." ;
  rdfs:subClassOf building:BuildingUnit . 
```

The complete list of built-in values is set out below:

- DetachedBuildingUnit
- SemiDetachedBuildingUnit
- EndOfTerraceBuildingUnit
- MidTerraceBuildingUnit
- EnclosedEndOfTerrace
- EnclosedMidTerrace

### Building Unit By Dwelling Type

The following snippet shows the definition and a single value.

```
building:ClassOfBuildingUnitByDwellingType a rdfs:Class ;
    rdfs:label "Accomodation Type"@en-gb ;
    rdfs:comment "A `building:ClassOfBuildingUnit` that is a classifier of `building:BuildingUnit` that defines the dwelling type of a Building Unit." ;
    rdfs:label "Dwelling Type" ;
    skos:example "House", "Flat", "Maisonette" ;
    rdfs:subClassOf building:ClassOfBuildingUnit .

clayer:Bungalow a building:ClassOfBuildingUnitByDwellingType ;
    rdfs:label "Bungalow"@en-gb ;
    rdfs:comment "A `building:BuildingUnit` that is a type of low-rise residential building, typically consisting of a single story or a partial second story built into a sloped roof. Bungalows are characterised by their compact layout, often featuring a broad, covered porch, wide eaves, and a low-pitched roof." ;
    rdfs:subClassOf building:BuildingUnit .
```

The complete list of built-in values is set out below:

- Bungalow
- Flat
- House
- Maisonette
- ParkHome

### Building Unit By Tenure

The following snippet shows the definition and single value.

```
building:ClassOfBuildingUnitByTenure a rdfs:Class ;
    rdfs:label "Class Of Building Unit By Tenure"@en-gb ;
    rdfs:comment "A `building:ClassOfBuildingUnit` that classifies `building:BuildingUnit` by its tenure or ownership status." ;
    rdfs:subClassOf building:ClassOfBuildingUnit .  

clayer:OwnerOccupiedBuildingUnit a rdfs:Class, building:ClassOfBuildingUnitByTenure ;
    rdfs:label "Owner Occupied Building Unit" ;
    rdfs:comment "A Building Unit that is occupied by the individual or entity that owns it." ;
    rdfs:subClassOf building:BuildingUnit .
```

The complete list of built-in values is set out below:

- OwnerOccupiedBuildingUnit
- PrivatelyRentedBuildingUnit
- SocialHousingBuildingUnit

## Roofing Classifiers

The diagram shows the classifier setup for `building:Roofing`.

![Roofing Classifiers](assets/roofing_and_classifier.png)

### Roofing By Material

The classification for roofing material has some additional structure as illustrated below:

![Roofing Additional Classifiers](assets/roofing_material.png)

Notice that every instance of StoneRoofing is also an instance of ClayOrStoneRoofing which is an instance of Roofing.   This allows for the uncertainty of satellite collected data where the imagining software produces uncertain results.

The following snippet shows the definition for the diagram above.

```
building:ClassOfRoofingByMaterial a rdf:Class ;
  rdfs:label "ClassOfRoofingByMaterial" ;
  rdfs:comment "A classifier of Roofing by the primary constituent material" ;
  rdfs:subClassOf building:ClassOfRoofing .

clayer:ClayOrStoneRoofing a rdfs:Class, building:ClassOfRoofingByMaterial ;
   rdfs:label "Clay Or Stone Roofing" ;
   rdfs:comment "A roofing that is made of clay tiles or of sheets or stiles of stone" ;
   rdfs:subClassOf building:Roofing .

clayer:ClayRoofing a rdfs:Class, building:ClassOfRoofingByMaterial ;
   rdfs:label "Clay Roofing" ;
   rdfs:comment "A roofing that is made of clay tiles" ;
   rdfs:subClassOf clayer:ClayOrStoneRoofing .

clayer:StoneRoofing a rdfs:Class, building:ClassOfRoofingByMaterial ;
   rdfs:label "Stone Roofing" ;
   rdfs:comment "A roofing that is made of tiles or sheets of stone" ;
   rdfs:subClassOf clayer:ClayOrStoneRoofing .
```

The complete list of built-in values is shown below:

- AsbestosRoofing
- BitumenRoofing
- ClayOrStoneRoofing
- ClayRoofing
- ConcreteOrWaterproofMembraneRoofing
- ConcreteRoofing
- FabricRoofing
- GlassOrPolycarbonateRoofing
- GlassRoofing
- GreenRoofing
- MetalRoofing
- MixedMaterialRoofing
- PolycarbonateRoofing
- SheetRoofing
- SlateRoofing
- StoneRoofing
- ThatchRoofing
- TileRoofing
- WaterproofMembraneRoofing

### Roofing By Construction

The following snippet shows the definition and single value.

```
building:ClassOfRoofingByConstruction a rdfs:Class ;
  rdfs:label "Class Of Roofing By Construction" ;
  rdfs:comment "A classifier of Roofing By Construction" ;
  rdfs:subClassOf building:ClassOfRoofing .

clayer:FlatRoof a rdfs:Class, building:ClassOfRoofingByConstruction ;
  rdfs:label "Flat Roof" ;
  rdfs:comment "A Roofing construction that is predominantly flat or low-pitched" ;
  rdfs:subClassOf building:Roofing .
```

- FlatRoof
- PitchedRoof
- RoofRooms
- ThatchedRoof

### Roofing By Insulation Location

The following snippet shows the definition and single value.

```
building:ClassOfRoofingByInsulationLocation a rdfs:Class ;
  rdfs:label "Class Of Roofing By Insulation Location" ;
  rdfs:comment "A classifier of Roofing By Insulation Location" ;
  rdfs:subClassOf building:ClassOfRoofing .

clayer:InsulatedAtRafters a rdfs:Class, building:ClassOfRoofingByInsulationLocation ;
  rdfs:label "Insulated At Rafters" ;
  rdfs:comment "A Roofing specification in which insulation is located at the rafters" ;
  rdfs:subClassOf building:Roofing .

```

The complete list of built-in values is set out below:
 
- CeilingInsulated
- Insulated
- InsulatedAtRafters
- InsulatedWithThatched
- LimitedInsulation
- LoftInsulation
- NoInsulationInRoof
- AdditionalInsulation
- ThatchedWithAdditionalInsulation

### Roofing By Insulation Thickness

The following snippet shows the definition and single value.

```
building:ClassOfRoofingByInsulationThickness a rdfs:Class ;
  rdfs:label "Class Of Roofing By Insulation Thickness" ;
  rdfs:comment "A classifier of Roofing By Insulation Thickness" ;
  rdfs:subClassOf building:ClassOfRoofing .

clayer:100mm_RoofingInsulation a rdfs:Class, building:ClassOfRoofingByInsulationThickness ;
  rdfs:label "100mm Roofing Insulation" ;
  rdfs:comment "A Roofing specification that has 100mm of insulation thickness" ;
  rdfs:subClassOf building:Roofing .
```

The complete list of built-in values is set out below:

- 0mm_RoofingInsulation
- 100mm_RoofingInsulation
- 12mm_RoofingInsulation
- 150mm_RoofingInsulation
- 200mm_RoofingInsulation
- 250mm_RoofingInsulation
- 25mm_RoofingInsulation
- 270mm_RoofingInsulation
- 300mm_RoofingInsulation
- 350mm_RoofingInsulation
- 400mm_RoofingInsulation
- 50mm_RoofingInsulation
- 75mm_RoofingInsulation
- MoreThan300mm_RoofingInsulation
- MoreThan400mm_RoofingInsulation

### Roofing By Compass Orientation

The following snippet shows the definition and single value.

```
building:ClassOfRoofingByCompassOrientation a rdfs:Class ;
  rdfs:label "Class Of Roofing By Compass Orientation" ;
  rdfs:comment "A classifier of Roofing by the orientation towards a particular compass direction." ;
  rdfs:subClassOf building:ClassOfRoofing .

clayer:NorthFacingRoof a rdfs:Class, building:ClassOfRoofingByCompassOrientation ;
    rdfs:label "North Facing Roof" ;
    rdfs:comment "Roofing that faces north." ;
    rdfs:subClassOf building:Roofing .
```

The complete list of built-in values is set out below:

- EastFacingRoof
- NorthEastFacingRoof
- NorthFacingRoof
- NorthWestFacingRoof
- SouthEastFacingRoof
- SouthFacingRoof
- SouthWestFacingRoof
- WestFacingRoof

## Flooring Classifiers

The diagram shows the classifier setup for `building:Flooring`.

![Flooring Classifier](assets/flooring_and_classifier.png)

### Flooring By Construction

The following snippet shows the definition and single value.

```
building:ClassOfFlooringByConstruction a rdfs:Class ;
  rdfs:label "Class Of Flooring By Construction" ;
  rdfs:comment "A classifier of Flooring By Construction" ;
  rdfs:subClassOf building:ClassOfFlooring .

clayer:Solid a rdfs:Class, building:ClassOfFlooringByConstruction ;
  rdfs:label "Solid" ;
  rdfs:comment "A Flooring construction that is solid and typically in direct contact with the ground or substrate" ;
  rdfs:subClassOf building:Flooring .
```

The complete list of built-in values is set out below:

- Solid
- Suspended
- ToExternalAir
- ToUnheatedSpace

### Flooring By Insulation

The following snippet shows the definition and single value.

```
building:ClassOfFlooringByInsulation a rdfs:Class ;
  rdfs:label "Class Of Flooring By Insulation" ;
  rdfs:comment "A classifier of Flooring By Insulation" ;
  rdfs:subClassOf building:ClassOfFlooring .

clayer:InsulatedFloor a rdfs:Class, building:ClassOfFlooringByInsulation ;
  rdfs:label "Insulated Floor" ;
  rdfs:comment "A Flooring specification in which insulation is present" ;
  rdfs:subClassOf building:Flooring .
```

The complete list of built-in values is set out below:

- InsulatedFloor
- LimitedFloorInsulation
- NoInsulationInFloor

## Flooring-Ceiling Work

The energy performance sample data includes a classifier of the entities above (not the roof) and below (not the floor) a building unit.  We use the term "Flooring-Ceiling Work" to describe that situation.  The diagram below shows the setup of it.

![Flooring-Ceiling Work Classifier](assets/flooring_ceilingwork_and_classifier.png)

### Flooring-Ceiling Work By Vertical Adjacency

The following snippet shows the definition and single value.

```
building:ClassOfFlooring-CeilingWork a rdfs:Class ;
    rdfs:label "Class Of Flooring-Ceiling Work"@en-gb ;
    rdfs:subClassOf ies:ClassOfEntity ;
    rdfs:comment """
    A classifier of building:Flooring-CeilingWork. Instances of this class provide orthogonal categorisations of
    flooring-ceiling work extents, such as by construction method, acoustic rating, or fire resistance.
    """@en-gb .

clayer:AnotherDwellingBelow a rdfs:Class, building:ClassOfFlooring-CeilingWorkByVerticalAdjacency ;
  rdfs:label "Another Dwelling Below" ;
  rdfs:comment "A Flooring–Ceiling adjacency condition where another dwelling is located below" ;
  rdfs:subClassOf building:Flooring-CeilingWork .
```

The complete list of built-in values is set out below:

- AnotherDwellingAbove
- OtherPremisesAbove
- AnotherDwellingBelow
- OtherPremisesBelow

## Glazing

The diagram shows the classifier setup for `building:Glazing`.

![Glazing and Classifier](assets/glazing_and_classifier.png)

### Glazing By Pane Count

The following snippet shows the definition and single value.

```
building:ClassOfGlazingByPaneCount a rdfs:Class ;
  rdfs:label "ClassOfGlazingByPaneCount" ;
  rdfs:comment "A classifier of glazing based on the number of panes of glass." ;
  rdfs:subClassOf building:Glazing .

clayer:SingleGlazed a rdfs:Class, building:ClassOfGlazingByPaneCount ;
  rdfs:label "Single Glazed" ;
  rdfs:comment "A Glazing specification that has one pane of glass" ;
  rdfs:subClassOf building:Glazing .
```

The complete list of built-in values is set out below:

- DoubleGlazedAfter2002
- DoubleGlazedBefore2002
- QuadrupleGlazed
- SingleGlazed
- TripleGlazed

## Walling

The diagram shows the classifier setup for `building:Walling`.

![Walling Classifiers](assets/walling_and_classifier.png)

### Walling By Material

The following snippet shows the definition a few values of this classifier.

```
building:ClassOfBuildingByMaterial a rdfs:Class ;
  rdfs:label "Class Of Building By Material" ;
  rdfs:comment "A classifier of Walling by the primary material" ;
  rdfs:subClassOf building:ClassOfWalling .

clayer:BrickOrConcreteOrStoneWalling a rdfs:Class, building:ClassOfWallingByMaterial ;
   rdfs:label "Brick Or Concrete Or Stone Walling" ;
   rdfs:comment "A walling that is made of bricks or stones or concrete blocks or panels glued together with mortar" ;
   rdfs:subClassOf building:Walling .

clayer:BrickWalling a rdfs:Class, building:ClassOfWallingByMaterial ;
   rdfs:label "Brick Walling" ;
   rdfs:comment "A walling that is made of bricks glued together with mortar" ;
   rdfs:subClassOf building:BrickOrConcreteOrStoneWalling .

clayer:ConcreteWalling a rdfs:Class, building:ClassOfWallingByMaterial ;
   rdfs:label "Concrete Walling" ;
   rdfs:comment "A walling that is made of blocks or panels of concrete" ;
   rdfs:subClassOf building:BrickOrConcreteOrStoneWalling .

```
Notice that this classifier also has some additional classes and associated structure to support uncertain analysis of satellite images.

The complete list of built-in values is:

- BrickCladWalling
- BrickOrConcreteOrStoneWalling
- BrickWalling
- ConcreteWalling
- FibreCementCladWalling
- GlassWalling
- GraniteWalling
- LimestoneWalling
- MetalCladWalling
- PolycarbonateWalling
- SandstoneWalling
- SlateCladWalling
- SteelFrameWalling
- StoneWalling
- TimberCladWalling
- TimberFrameWalling

### Walling By Insulation

The following snippet shows the definition and single value.

```
building:ClassOfWallingByInsulation a rdfs:Class ;
  rdfs:label "Class Of Walling By Insulation" ;
  rdfs:comment "A classifier of Walling By Insulation" ;
  rdfs:subClassOf building:ClassOfWalling .

clayer:ExternalInsulation a rdfs:Class, building:ClassOfWallingByInsulation ;
  rdfs:label "External Insulation" ;
  rdfs:comment "A Walling specification in which insulation is applied externally" ;
  rdfs:subClassOf building:Walling .
```

The complete list of built-in values is set out below:

- AdditionalWallInsulation
- ExternalInsulation
- FilledWallCavityInsulation
- InsulatedWall
- InternalInsulation
- NoInsulationInWall
- PartialInsulation

---

We are asserting, inter alia, that: Stage 1 is a state of the structure that had the structure unit, the Villa, as (the only) part of it, and the villa was used as a residential dwelling; Stage 2 is a state of the structure where the villa was used used for medical or health care; finally, Stage 3 is a state of the structure where it had four flats as part of it. Of course the flats could subsequently be converted into another use, for example a doctors rooms. 6 7


[^6]: We took a shortcut here by not calling out the separate states each flat as `building:ResidentialDwelling`.  The focus of this illustration is not detailed modelled of usage, rather we are illustrating the utility of differentiating between the structure and the structure unit.

[^6a]: While we use some classifications in this illustration, a detailed discussion of them are in a later section.

## Classifications ENDS HERE

### Access Points

We now illustrate how to record the various points of access into a site, structure, or structure unit.  In the image below we see a station parking lot, with two access points: a ramp and a set of stairs.

![Access to a Station](assets/station-access.png)

#### Illustration 8

```turtle
{% include-markdown "../examples/illustration8.ttl" %}
```

Notice how we record the access points as part of the current state of the station, as access points can change over time.

In the balance of the guide we will delve into more details into the extent and usage of the building extension.
