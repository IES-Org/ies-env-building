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


## building:AccessPoint



**label:** Access Point

**comment:** An `ies:Location` that allows pedestrian or vehicular access to or from a site, consistent with Ordnance Survey's 'Site Access Location' concept.



### building:ClassOfAccessPointByAccessMode


**label:** Class of Access Point by Access Mode

**comment:** A `building:ClassOfAccessPoint` that classifies `building:AccessPoint` by the mode(s) permitted at the access point (pedestrian, vehicular, or both), aligned to OS NGD accessmodevalue.


We provide the following built-in values:


- clayer:AccessPedestrianOnly

- clayer:AccessVehicularOnly

- clayer:AccessPedestrianAndVehicular



### building:ClassOfAccessPointByAccessPurpose


**label:** Access Point by Access Purpose

**comment:** A `building:ClassOfAccessPoint` that classifies `building:AccessPoint` by the principal function of the access location (Emergency, Primary Public, Private, or Public), aligned to OS NGD `accesspurposevalue`.


We provide the following built-in values:


- clayer:EmergencyAccess

- clayer:PrimaryPublicAccess

- clayer:PrivateAccess

- clayer:PublicAccess



### building:ClassOfAccessPointByObstruction


**label:** Access Point by Obstruction

**comment:** A `building:ClassOfAccessPoint` that classifies `building:AccessPoint` by any obstruction.


We provide the following built-in values:


- clayer:UnobstructedAccessPoint

- clayer:AccessPointObstructedByUnknownObject

- clayer:AccessPointObstructedByRamp

- clayer:AccessPointObstructedByStairs




## building:Building



**label:** Building

**comment:** An `ies-ext:ArtificialFeature` that is a permanent or semi-permanent constructed structure with walls and a roof, intended for human occupation, use, or shelter. A Building is a coherent physical structure that exists independently, typically identified by a discrete footprint and address. A Building may contain one or more BuildingUnits (such as flats, offices, or retail units) and is bounded by an Envelope that separates its internal Spaces from the external environment. A Building persists through changes to its parts (renovation, extension, partial demolition) as long as continuity of identity is maintained. Examples include: a detached residential house; a Victorian terrace building containing multiple flats; a mixed-use building with retail and residential units.



### building:ClassOfBuildingByBuiltStatus


**label:** Class Of Building By Built Status

**comment:** A `ies:ClassOfBuilding` that classifies `building:Building` by its built status.


We provide the following built-in values:


- clayer:BuildingComplete

- clayer:UnoccupiedBuilding

- clayer:PrebuiltBuilding

- clayer:HistoricBuilding

- clayer:OccupiedBuilding



### building:ClassOfBuildingByCompletionStatus


**label:** Class Of Building By Completion Status

**comment:** A `ies:ClassOfBuilding` that classifies `building:Building` by its stage of construction or completion.


We provide the following built-in values:


- clayer:BuildingUnderConstruction

- clayer:RuinedBuilding



### building:ClassOfBuildingByConnectivity


**label:** Class Of Building By Connectivity

**comment:** A `ies:ClassOfBuilding` that classifies `building:Building` by its connectivity to neighbouring buildings.


We provide the following built-in values:


- clayer:EndConnectedBuilding

- clayer:MultiConnectedBuilding

- clayer:StandaloneBuilding

- clayer:SemiConnectedBuilding



### building:ClassOfBuildingByRiskGrade


**label:** Class Of Building By Risk Grade

**comment:** A `building:ClassOfBuilding` that classifies `building:Building` by its assessed risk grade, reflecting factors such as high rise, conventional, protected, or system-built construction.


We provide the following built-in values:


- clayer:ConventionalBuilding

- clayer:HighRiseBuilding

- clayer:TraditionalBuilding

- clayer:SystemBuiltBuilding

- clayer:ProtectedBuilding



### building:ClassOfBuildingByTopLevelFeature


**label:** Class Of Building By Top Level Feature

**comment:** A `ies:ClassOfBuilding` that classifies `building:Building` by its most prominent physical or structural feature observable via satellite imaging.


We provide the following built-in values:


- clayer:BuildingWithMadeSurface

- clayer:BuildingWithCarParkOnRoof

- clayer:BuildingWithPathOnRoof

- clayer:BuildingWithDovecot

- clayer:BuildingWithLight




## building:BuildingUnit



**label:** Building Unit

**comment:** An `ies-ext:ArtificialFeature` that is a discrete, functionally independent subdivision of a Building capable of separate occupation or use. A BuildingUnit represents a distinct tenancy, ownership, or functional area within a larger Building structure. Each BuildingUnit has its own Envelope that defines its physical boundaries, which may intersect with the Building's Envelope and with the Envelopes of adjacent BuildingUnits. Common examples include residential flats, individual offices within an office building, retail units within a shopping centre, and hotel rooms. A BuildingUnit is distinguished from a Space by its functional independence - it typically has its own access, services, and can be separately let, sold, or occupied. Examples include: a first-floor flat with self-contained facilities; a ground-floor retail unit with separate street entrance; an office suite leased to a single tenant.



### building:ClassOfBuildingUnitByBuiltForm


**label:** Built Form

**comment:** A `building:ClassOfBuildingUnit` that is a classifier of `building:BuildingUnit` that defines the built form of a Building Unit.


We provide the following built-in values:


- clayer:DetachedBuildingUnit

- clayer:SemiDetachedBuildingUnit

- clayer:EndOfTerraceBuildingUnit

- clayer:MidTerraceBuildingUnit

- clayer:EnclosedEndOfTerrace

- clayer:EnclosedMidTerrace



### building:ClassOfBuildingUnitByDwellingType


**label:** Dwelling Type

**comment:** A `building:ClassOfBuildingUnit` that is a classifier of `building:BuildingUnit` that defines the dwelling type of a Building Unit.


We provide the following built-in values:


- clayer:Bungalow

- clayer:Flat

- clayer:House

- clayer:Maisonette

- clayer:ParkHome



### building:ClassOfBuildingUnitByFunctionalPurpose


**label:** Class Of Building Unit By Functional Purpose

**comment:** A `building:ClassOfBuildingUnit` that classifies `building:BuildingUnit` by its primary functional purpose or use.


We provide the following built-in values:


- clayer:ResidentialBuildingUnit

- clayer:CommercialBuildingUnit

- clayer:IndustrialBuildingUnit



### building:ClassOfBuildingUnitByTenure


**label:** Class Of Building Unit By Tenure

**comment:** A `building:ClassOfBuildingUnit` that classifies `building:BuildingUnit` by its tenure or ownership status.


We provide the following built-in values:


- clayer:OwnerOccupiedBuildingUnit

- clayer:PrivatelyRentedBuildingUnit

- clayer:SocialHousingBuildingUnit




## building:ConcreteOrWaterproofMembraneRoofing



**label:** None

**comment:** None



### building:ClassOfRoofingByMaterial


**label:** ClassOfRoofingByMaterial

**comment:** A classifier of Roofing by the primary constituent material


We provide the following built-in values:


- clayer:ConcreteRoofing

- clayer:WaterproofMembraneRoofing

- clayer:BitumenRoofing




## building:Flooring



**label:** Flooring

**comment:** 
    ArtificialFeature that is an arrangement of building materials, possibly discontinuous, that forms the lowermost
    physical boundary of an Envelope, providing a surface to support loads and walk upon. Flooring separates and
    protects the Spaces above from the ground, external air, or unoccupied voids below. Flooring is distinguished from
    Flooring-CeilingWork in that there is no other occupied Building or BuildingUnit below it.

    Examples include: solid concrete flooring laid directly on the ground; suspended timber flooring over a ventilated
    crawl space; insulated flooring above an unheated garage or cellar.
    



### building:ClassOfFlooringByConstruction


**label:** Class Of Flooring By Construction

**comment:** A classifier of Flooring By Construction


We provide the following built-in values:


- clayer:Solid

- clayer:Suspended

- clayer:ToExternalAir

- clayer:ToUnheatedSpace



### building:ClassOfFlooringByInsulation


**label:** Class Of Flooring By Insulation

**comment:** A classifier of Flooring By Insulation


We provide the following built-in values:


- clayer:InsulatedFloor

- clayer:LimitedFloorInsulation

- clayer:NoInsulationInFloor




## building:Flooring-CeilingWork



**label:** Flooring-Ceiling Work

**comment:** 
    ArtificialFeature that is an arrangement of building materials, possibly discontinuous, forming a shared physical
    boundary between vertically adjacent Spaces. It provides both a floor surface (for the Space above) and a ceiling
    surface (for the Space below). Unlike Flooring or Roofing, which bound an Envelope against the external
    environment, Flooring-CeilingWork is simultaneously part of two or more Envelopes - those of the Building or
    BuildingUnit above and those below.

    Examples include: the reinforced concrete slab between a ground-floor shop and first-floor flat; timber joist
    floor/ceiling between stacked flats in a converted house; acoustic-rated flooring-ceiling assembly separating
    vertically adjacent apartments.
    



### building:ClassOfFlooring-CeilingWorkByVerticalAdjacency


**label:** Class Of Flooring-Ceiling Work By Vertical Adjacency

**comment:** A classifier of the Flooring-CeilingWorks that sets out the type of entity that occupies the space above or below the subject


We provide the following built-in values:


- clayer:AnotherDwellingAbove

- clayer:OtherPremisesAbove

- clayer:AnotherDwellingBelow

- clayer:OtherPremisesBelow




## building:Roofing



**label:** Roofing

**comment:** 
    ArtificialFeature that is an arrangement of building materials, possibly discontinuous, that forms the uppermost
    physical boundary of an Envelope, covering the Spaces below and protecting them from the external environment
    (atmospheric agents, precipitation, solar radiation, etc.). Roofing is distinguished from Flooring-CeilingWork in
    that it is directly exposed to the external environment above, rather than forming a shared boundary with another
    Building or BuildingUnit.

    Examples include: the pitched, tiled roofing of a detached house; flat roofing with waterproof membrane on a
    commercial building; thatched roofing of a traditional cottage.
    



### building:ClassOfRoofingByCompassOrientation


**label:** Class Of Roofing By Compass Orientation

**comment:** A classifier of Roofing by the orientation towards a particular compass direction.


We provide the following built-in values:


- clayer:NorthFacingRoof

- clayer:SouthFacingRoof

- clayer:EastFacingRoof

- clayer:WestFacingRoof

- clayer:NorthEastFacingRoof

- clayer:NorthWestFacingRoof

- clayer:SouthEastFacingRoof

- clayer:SouthWestFacingRoof



### building:ClassOfRoofingByConstruction


**label:** Class Of Roofing By Construction

**comment:** A classifier of Roofing By Construction


We provide the following built-in values:


- clayer:FlatRoof

- clayer:PitchedRoof

- clayer:RoofRooms

- clayer:ThatchedRoof



### building:ClassOfRoofingByInsulationLocation


**label:** Class Of Roofing By Insulation Location

**comment:** A classifier of Roofing By Insulation Location


We provide the following built-in values:


- clayer:CeilingInsulated

- clayer:Insulated

- clayer:AdditionalInsulation

- clayer:InsulatedAtRafters

- clayer:InsulatedWithThatched

- clayer:LimitedInsulation

- clayer:LoftInsulation

- clayer:NoInsulationInRoof

- clayer:ThatchedWithAdditionalInsulation



### building:ClassOfRoofingByInsulationThickness


**label:** Class Of Roofing By Insulation Thickness

**comment:** A classifier of Roofing By Insulation Thickness


We provide the following built-in values:


- clayer:0mm_RoofingInsulation

- clayer:100mm_RoofingInsulation

- clayer:12mm_RoofingInsulation

- clayer:150mm_RoofingInsulation

- clayer:200mm_RoofingInsulation

- clayer:250mm_RoofingInsulation

- clayer:25mm_RoofingInsulation

- clayer:270mm_RoofingInsulation

- clayer:300mm_RoofingInsulation

- clayer:350mm_RoofingInsulation

- clayer:400mm_RoofingInsulation

- clayer:50mm_RoofingInsulation

- clayer:75mm_RoofingInsulation

- clayer:MoreThan300mm_RoofingInsulation

- clayer:MoreThan400mm_RoofingInsulation



### building:ClassOfRoofingByMaterial


**label:** ClassOfRoofingByMaterial

**comment:** A classifier of Roofing by the primary constituent material


We provide the following built-in values:


- clayer:ClayOrStoneRoofing

- clayer:MetalRoofing

- clayer:SlateRoofing

- clayer:GlassOrPolycarbonateRoofing

- clayer:ThatchRoofing

- clayer:AsbestosRoofing

- clayer:ConcreteOrWaterproofMembraneRoofing

- clayer:FabricRoofing

- clayer:MixedMaterialRoofing

- clayer:TileRoofing

- clayer:SheetRoofing




## building:UKDomesticEPC



**label:** UK Domestic Energy Performance Certificate (EPC)

**comment:** An `ies:ClassOfIndividualDocument` that is the Energy Performance Certificate (EPC) for a domestic building in the United Kingdom, which provides information about the energy efficiency of the building and recommendations for improvement.



### ies:ClassOfIndividualDocument


**label:** Class Of Individual Document

**comment:** The powertype of IndividualDocument


We provide the following built-in values:


- building:UKDomesticEPC_G

- building:UKDomesticEPC_F

- building:UKDomesticEPC_E

- building:UKDomesticEPC_A

- building:UKDomesticEPC_B

- building:UKDomesticEPC_C

- building:UKDomesticEPC_D




## building:Walling



**label:** Walling

**comment:** 
    ArtificialFeature that is a vertical or near-vertical arrangement of building materials, possibly discontinuous,
    that forms the lateral boundaries of enclosed Spaces. Walling serves to enclose, divide, or protect internal spaces
    from the external environment or from adjacent spaces. Unlike Glazing, walling is primarily opaque, though it may
    incorporate openings or glazed sections.

    Examples include: the exterior brick walling of a Victorian terrace; party walling shared between semi-detached
    houses; internal partition walling dividing office spaces.
    



### building:ClassOfWallingByInsulation


**label:** Class Of Walling By Insulation

**comment:** A classifier of Walling By Insulation


We provide the following built-in values:


- clayer:AdditionalWallInsulation

- clayer:ExternalInsulation

- clayer:FilledWallCavityInsulation

- clayer:InsulatedWall

- clayer:InternalInsulation

- clayer:NoInsulationInWall

- clayer:PartialInsulation




## clayer:ClayOrStoneRoofing



**label:** Clay Or Stone Roofing

**comment:** A roofing that is made of clay tiles or of sheets or stiles of stone



### building:ClassOfRoofingByMaterial


**label:** ClassOfRoofingByMaterial

**comment:** A classifier of Roofing by the primary constituent material


We provide the following built-in values:


- clayer:ClayRoofing

- clayer:StoneRoofing




## clayer:GlassOrPolycarbonateRoofing



**label:** Glass Or Polycarbonate Roofing

**comment:** A roofing that is made of sheets of glass or polycarbonate or a combination of both, usually supported by a metal or UPVC frame



### building:ClassOfRoofingByMaterial


**label:** ClassOfRoofingByMaterial

**comment:** A classifier of Roofing by the primary constituent material


We provide the following built-in values:


- clayer:GlassRoofing

- clayer:PolycarbonateRoofing




## clayer:WaterproofMembraneRoofing



**label:** Waterproof Membrane Roofing

**comment:** A roofing that consists of solid surface covered with a continuous watertight barrier



### building:ClassOfRoofingByMaterial


**label:** ClassOfRoofingByMaterial

**comment:** A classifier of Roofing by the primary constituent material


We provide the following built-in values:


- clayer:GreenRoofing




## ies-ext:Structure



**label:** Structure

**comment:** An `ies:Entity` that maintains coherent form and exhibits structural integrity.



### building:ClassOfStructureByPhysicalState


**label:** Class Of Structure By Physical State

**comment:** A `ies:ClassOfStructure` that classifies `ies:Structure` by its physical state.


We provide the following built-in values:


- clayer:CompletedStructure

- clayer:StructureUnderConstruction

- clayer:DerelictStructure



