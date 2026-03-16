# Classifications

> ***Note**: please see the [Index](#index) at the bottom of this document for faster navigation to a particular item of your interest.*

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

## blg-class:ClayOrStoneRoofing

**label:** Clay Or Stone Roofing

**comment:** A roofing that is made of clay tiles or of sheets or stiles of stone

### building:ClassOfRoofingByMaterial

**label:** ClassOfRoofingByMaterial

**comment:** The powertype of `building:Roofing` by the primary constituent material.

We provide the following built-in values:

- blg-class:ClayRoofing
- blg-class:StoneRoofing

## blg-class:ConcreteOrWaterproofMembraneRoofing

**label:** Concrete Or Waterproof Membrane Roofing

**comment:** A roofing that is either made of concrete or consists of a solid surface covered with a continuous water-tight barrier

### building:ClassOfRoofingByMaterial

**label:** ClassOfRoofingByMaterial

**comment:** The powertype of `building:Roofing` by the primary constituent material.

We provide the following built-in values:

- blg-class:ConcreteRoofing
- blg-class:WaterproofMembraneRoofing
- blg-class:BitumenRoofing

## blg-class:DoubleGlazed

**label:** Double Glazed

**comment:** A Glazing specification that has two panes of glass

### building:ClassOfGlazingByPaneCount

**label:** ClassOfGlazingByPaneCount

**comment:** The powertype of `building:Glazing` based on the number of panes of glass.

We provide the following built-in values:

- blg-class:DoubleGlazedBefore2002
- blg-class:DoubleGlazedAfter2002

## blg-class:GlassOrPolycarbonateRoofing

**label:** Glass Or Polycarbonate Roofing

**comment:** A roofing that is made of sheets of glass or polycarbonate or a combination of both, usually supported by a metal or UPVC frame

### building:ClassOfRoofingByMaterial

**label:** ClassOfRoofingByMaterial

**comment:** The powertype of `building:Roofing` by the primary constituent material.

We provide the following built-in values:

- blg-class:GlassRoofing
- blg-class:PolycarbonateRoofing

## blg-class:GraniteOrWhinstoneWalling

**label:** Granite or Whinstone Walling

**comment:** A stone walling that is made of either granite or whinstone blocks bonded together with mortar

### building:ClassOfWallingByMaterial

**label:** Class Of Walling By Material

**comment:** The powertype of  `building:Walling` By the primary material.

We provide the following built-in values:

- blg-class:GraniteWalling
- blg-class:WhinstoneWalling

## blg-class:MasonryWalling

**label:** Brick Or Concrete Or Stone Walling

**comment:** A walling that is made of bricks or stones or concrete blocks bound together with mortar

### building:ClassOfWallingByMaterial

**label:** Class Of Walling By Material

**comment:** The powertype of  `building:Walling` By the primary material.

We provide the following built-in values:

- blg-class:BrickWalling
- blg-class:ConcreteWalling

## blg-class:StoneOrLimestoneWalling

**label:** Stone or Limestone Walling

**comment:** A walling that is made of either stone in general or specifically limestone

### building:ClassOfWallingByMaterial

**label:** Class Of Walling By Material

**comment:** The powertype of  `building:Walling` By the primary material.

We provide the following built-in values:

- blg-class:StoneWalling
- blg-class:LimestoneWalling

## blg-class:StoneWalling

**label:** Stone Walling

**comment:** A walling that is made of blocks of stone glued together with mortar

### building:ClassOfWallingByMaterial

**label:** Class Of Walling By Material

**comment:** The powertype of  `building:Walling` By the primary material.

We provide the following built-in values:

- blg-class:SandstoneWalling
- blg-class:GraniteOrWhinstoneWalling

## blg-class:WaterproofMembraneRoofing

**label:** Waterproof Membrane Roofing

**comment:** A roofing that consists of solid surface covered with a continuous watertight barrier

### building:ClassOfRoofingByMaterial

**label:** ClassOfRoofingByMaterial

**comment:** The powertype of `building:Roofing` by the primary constituent material.

We provide the following built-in values:

- blg-class:GreenRoofing

## building:AccessPoint

**label:** Access Point

**comment:** An `ies:Location` that allows pedestrian or vehicular access to or from a site, consistent with Ordnance Survey's 'Site Access Location' concept.

### building:ClassOfAccessPointByAccessMode

**label:** Class of Access Point by Access Mode

**comment:** The powertype of `building:AccessPoint` by the mode(s) permitted at the access point (pedestrian, vehicular, or both), aligned to OS NGD `accessmodevalue`.

We provide the following built-in values:

- blg-class:AccessPedestrianOnly
- blg-class:AccessVehicularOnly
- blg-class:AccessPedestrianAndVehicular

### building:ClassOfAccessPointByAccessPurpose

**label:** Access Point by Access Purpose

**comment:** The powertype of `building:AccessPoint` by the principal function of the access location (Emergency, Primary Public, Private, or Public), aligned to OS NGD `accesspurposevalue`.

We provide the following built-in values:

- blg-class:EmergencyAccess
- blg-class:PrimaryPublicAccess
- blg-class:PrivateAccess
- blg-class:PublicAccess

### building:ClassOfAccessPointByObstruction

**label:** Access Point by Obstruction

**comment:** The powertype of `building:AccessPoint` by obstruction.

We provide the following built-in values:

- blg-class:UnobstructedAccessPoint
- blg-class:AccessPointObstructedByUnknownObject
- blg-class:AccessPointObstructedByRamp
- blg-class:AccessPointObstructedByStairs

## building:BiofuelFlow

**label:** Biofuel Flow

**comment:** A `building:RenewableEnergyCarrierFlow` that consists of matter deriving from organic elements, such as wood, crops, or organic waste

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:BiomassFlow
- building:BiogasFlow
- building:LiquidBiofuelFlow

## building:Building

**label:** Building

**comment:** An `ies:ArtificialFeature` that is a permanent or semi-permanent construction with walls and a roof, intended for human occupation, use, or shelter. A Building is a coherent physical structure that exists independently, typically identified by a discrete footprint and address. A Building may contain one or more BuildingUnits (such as flats, offices, or retail units) and is bounded by an Envelope that separates its internal Spaces from the external environment. A Building persists through changes to its parts (renovation, extension, partial demolition) as long as continuity of identity is maintained.

Examples include: a detached residential house; a Victorian terrace building containing multiple flats; a mixed-use building with retail and residential units.

### building:ClassOfBuildingByBuiltStatus

**label:** Class Of Building By Built Status

**comment:** The powertype of `building:Building` by its built status.

We provide the following built-in values:

- blg-class:BuildingComplete
- blg-class:UnoccupiedBuilding
- blg-class:Prebuilding
- blg-class:HistoricBuilding
- blg-class:OccupiedBuilding

### building:ClassOfBuildingByCompletionStatus

**label:** Class Of Building By Completion Status

**comment:** The powertype of `building:Building` by its stage of construction or completion.

We provide the following built-in values:

- blg-class:BuildingUnderConstruction
- blg-class:RuinedBuilding

### building:ClassOfBuildingByConnectivity

**label:** Class Of Building By Connectivity

**comment:** The powertype of `building:Building` by its connectivity to neighbouring buildings.

We provide the following built-in values:

- blg-class:EndConnectedBuilding
- blg-class:MultiConnectedBuilding
- blg-class:StandaloneBuilding
- blg-class:SemiConnectedBuilding

### building:ClassOfBuildingByRiskGrade

**label:** Class Of Building By Risk Grade

**comment:** The powertype of `building:Building` by its assessed risk grade, reflecting factors such as high rise, conventional, protected, or system-built construction.

We provide the following built-in values:

- blg-class:ConventionalBuilding
- blg-class:HighRiseBuilding
- blg-class:TraditionalBuilding
- blg-class:SystemBuiltBuilding
- blg-class:ProtectedBuilding

### building:ClassOfBuildingByTopLevelFeature

**label:** Class Of Building By Top Level Feature

**comment:** The powertype of `building:Building` by its most prominent physical or structural feature observable via satellite imaging.

We provide the following built-in values:

- blg-class:BuildingWithMadeSurface
- blg-class:BuildingWithCarParkOnRoof
- blg-class:BuildingWithPathOnRoof
- blg-class:BuildingWithDovecot
- blg-class:BuildingWithLight

## building:BuildingUnit

**label:** Building Unit

**comment:** An `ies:ArtificialFeature` that is a discrete, functionally independent subdivision of a Building capable of separate occupation or use. A BuildingUnit represents a distinct tenancy, ownership, or functional area within a larger Building structure. Each BuildingUnit has its own Envelope that defines its physical boundaries, which may intersect with the Building's Envelope and with the Envelopes of adjacent BuildingUnits.

Common examples include residential flats, individual offices within an office building, retail units within a shopping centre, and hotel rooms. A BuildingUnit is distinguished from a Space by its functional independence - it typically has its own access, services, and can be separately let, sold, or occupied. Examples include: a first-floor flat with self-contained facilities; a ground-floor retail unit with separate street entrance; an office suite leased to a single tenant.

### building:ClassOfBuildingUnitByBuiltForm

**label:** Built Form

**comment:** The powertype of `building:BuildingUnit` that is a classifier of `building:BuildingUnit` that defines the built form of a Building Unit.

We provide the following built-in values:

- blg-class:DetachedBuildingUnit
- blg-class:SemiDetachedBuildingUnit
- blg-class:EndOfTerraceBuildingUnit
- blg-class:MidTerraceBuildingUnit
- blg-class:EnclosedEndOfTerrace
- blg-class:EnclosedMidTerrace

### building:ClassOfBuildingUnitByDwellingType

**label:** Dwelling Type

**comment:** The powertype of `building:BuildingUnit` that defines the dwelling type of a Building Unit.

We provide the following built-in values:

- blg-class:Bungalow
- blg-class:Flat
- blg-class:House
- blg-class:Maisonette
- blg-class:ParkHome

### building:ClassOfBuildingUnitByFunctionalPurpose

**label:** Class Of Building Unit By Functional Purpose

**comment:** The powertype of `building:BuildingUnit` by its primary functional purpose or use.

We provide the following built-in values:

- blg-class:ResidentialBuildingUnit
- blg-class:CommercialBuildingUnit
- blg-class:IndustrialBuildingUnit

### building:ClassOfBuildingUnitByPresenceOfHeating

**label:** Class Of Building Unit By Presence Of Heating

**comment:** The powertype of `building:BuildingUnit` by the presence or absence of heating systems.

We provide the following built-in values:

- blg-class:BuildingUnitNotServicedWithHeating
- blg-class:BuildingUnitServicedWithHeating

### building:ClassOfBuildingUnitByTenure

**label:** Class Of Building Unit By Tenure

**comment:** The powertype of `building:BuildingUnit` by its tenure or ownership status.

We provide the following built-in values:

- blg-class:OwnerOccupiedBuildingUnit
- blg-class:PrivatelyRentedBuildingUnit
- blg-class:SocialHousingBuildingUnit

## building:CoalFlow

**label:** Coal Flow

**comment:** A `building:MineralFuelFlow` that consists of coal, that is, a solid material that has more than 50 percent by mass or 70 percent by volume of carbonaceous matter produced by the compaction and hardening of altered plant remains

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:AnthraciteFlow
- building:SmokelessCoalFlow
- building:BituminousCoalFlow

## building:ElectricityFlow

**label:** Electricity Flow

**comment:** A `building:EnergyCarrierFlow` that consists of electricity, that is, electrons that move across a conductor; electricity per se is neither renewable nor non-renewable, but it can be renewable or non-renewable depending on the primary energy source that is used for its generation

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:GeothermalElectricityFlow
- building:HydroElectricityFlow
- building:NuclearElectricityFlow
- building:FossilElectricityFlow

## building:EnergyCarrierFlow

**label:** Energy Carrier Flow

**comment:** An `ies:Flow` that consists of some energy carrier participating in an event

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:RenewableEnergyCarrierFlow
- building:NonRenewableEnergyCarrierFlow
- building:PartlyRenewableEnergyCarrierFlow
- building:ElectricityFlow

## building:Flooring

**label:** Flooring

**comment:** An `ies:ArtificialFeature` that is an arrangement of building materials, possibly discontinuous, that forms the lowermost physical boundary of an Envelope, providing a surface to support loads and walk upon. Flooring separates and protects the Spaces above from the ground, external air, or unoccupied voids below. Flooring is distinguished from Flooring-CeilingWork in that there is no other occupied Building or BuildingUnit below it.

Examples include: solid concrete flooring laid directly on the ground; suspended timber flooring over a ventilated crawl space; insulated flooring above an unheated garage or cellar.

### building:ClassOfFlooringByConstruction

**label:** Class Of Flooring By Construction

**comment:** The powertype of `building:Roofing` By Construction.

We provide the following built-in values:

- blg-class:SolidFlooring
- blg-class:SuspendedFlooring
- blg-class:FlooringExposedToExternalAir
- blg-class:FlooringExposedToUnheatedSpace

### building:ClassOfFlooringByInsulation

**label:** Class Of Flooring By Insulation

**comment:** The powertype of `building:Roofing` By Insulation.

We provide the following built-in values:

- blg-class:InsulatedFlooring
- blg-class:LimitedFlooringInsulation
- blg-class:NoInsulationInFlooring

## building:Flooring-CeilingWork

**label:** Flooring-Ceiling Work

**comment:** An `ies:ArtificialFeature` that is an arrangement of building materials, possibly discontinuous, forming a shared physical boundary between vertically adjacent Spaces. It provides both a floor surface (for the Space above) and a ceiling surface (for the Space below). Unlike Flooring or Roofing, which bound an Envelope against the external environment, Flooring-CeilingWork is simultaneously part of two or more Envelopes - those of the Building or BuildingUnit above and those below.

Examples include: the reinforced concrete slab between a ground-floor shop and first-floor flat; timber joist floor/ceiling between stacked flats in a converted house; acoustic-rated flooring-ceiling assembly separating vertically adjacent apartments.

### building:ClassOfFlooring-CeilingWorkByVerticalAdjacency

**label:** Class Of Flooring-Ceiling Work By Vertical Adjacency

**comment:** The powertype of `building:Roofing-CeilingWork` that sets out the type of entity that occupies the space above or below the subject

We provide the following built-in values:

- blg-class:AnotherDwellingAbove
- blg-class:OtherPremisesAbove
- blg-class:AnotherDwellingBelow
- blg-class:OtherPremisesBelow

## building:Glazing

**label:** Glazing

**comment:** An `ies:ArtificialFeature` that is an arrangement of building materials, usually discontinuous, where transparency or translucency is the primary functional characteristic. Glazing admits natural light into enclosed Spaces while providing protection from the external environment. This includes windows, glazed doors, skylights, and glazed curtain walls. The distinction between Glazing and Walling is determined by primary function: where the dominant purpose is light transmission, the extent is Glazing; where the dominant purpose is enclosure with incidental glazed openings, the extent is Walling. Glazed doors are classified as DoorWork (not Glazing) because their primary function is access control.

Examples include: double-glazed windows throughout a residential dwelling; a glazed curtain wall façade on an office building; roof lights and skylights in a warehouse.

### building:ClassOfGlazingByPaneCount

**label:** ClassOfGlazingByPaneCount

**comment:** The powertype of `building:Glazing` based on the number of panes of glass.

We provide the following built-in values:

- blg-class:SingleGlazed
- blg-class:DoubleGlazed
- blg-class:TripleGlazed
- blg-class:QuadrupleGlazed

## building:HeatingControlSystem

**label:** Heating Control System

**comment:** A `building:TechnicalSystem` that is designed to be the sub-system of a heating system that regulates the operations of the whole heating system in order to maintain a desired temperature in the serviced area

### building:ClassOfHeatingControlSystem

**label:** Class Of Heating Control System

**comment:** The powertype of `building:HeatingControlSystems

We provide the following built-in values:

- blg-class:UKCtrl_2204
- blg-class:UKCtrl_2106

## building:HeatingOilFlow

**label:** Heating Oil Flow

**comment:** A `building:MineralFuelFlow` that consists of some petroleum-based oil that is typically used for fuelling heating systems

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:KeroseneFlow

## building:LiquidBiofuelFlow

**label:** Liquid Biofuel Flow

**comment:** A `building:BiofuelFlow` that comes in a liquid aggregation state

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:BiodieselFlow
- building:FAMEFlow

## building:MineralFuelFlow

**label:** Mineral Fuel Flow

**comment:** A `building:EnergyCarrierFlow`n that consists of naturally occurring, energy-rich matter coming from the Earth's crust

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:CoalFlow
- building:NaturalGasFlow
- building:LPGFlow
- building:HeatingOilFlow

## building:NonRenewableEnergyCarrierFlow

**label:** Non-Renewable Energy Carrier Flow

**comment:** A `building:EnergyCarrierFlow` consisting of a source that cannot be replenished at a faster rate than it is consumed

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:MineralFuelFlow

## building:PartlyRenewableEnergyCarrierFlow

**label:** Partly Renewable Energy Carrier Flow

**comment:** A `building:EnergyCarrierFlow` consisting of a mixture of different sources, of which some are renewable and some non-renewable

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:B30KFlow

## building:RenewableEnergyCarrierFlow

**label:** Renewable Energy Carrier Flow

**comment:** A `building:EnergyCarrierFlow` consisting of a source that can be replenished at a faster rate than it is consumed

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:WoodFlow
- building:BiofuelFlow
- building:SolarElectricityFlow
- building:WindGeneratedElectricityFlow

## building:RenovationProject

**label:** Renovation Project

**comment:** A `building:ConstructionProject` covering the modification of existing `building:structure`s.

### building:RdSAPWorkType

**label:** RdSAP Work Type

**comment:** A `building:ClassOfRenovationProject` that meet the conditions for RdSAP.

We provide the following built-in values:

- building:EnergyEfficiencyProject
- building:RepairMaintenanceImprovement
- building:OtherProject

## building:Roofing

**label:** Roofing

**comment:** An `ies:ArtificialFeature` that is an arrangement of building materials, possibly discontinuous, that forms the uppermost physical boundary of an Envelope, covering the Spaces below and protecting them from the external environment (atmospheric agents, precipitation, solar radiation, etc.). Roofing is distinguished from Flooring-CeilingWork in that it is directly exposed to the external environment above, rather than forming a shared boundary with another Building or BuildingUnit.

Examples include: the pitched, tiled roofing of a detached house; flat roofing with waterproof membrane on a commercial building; thatched roofing of a traditional cottage.

### building:ClassOfRoofingByCompassOrientation

**label:** Class Of Roofing By Compass Orientation

**comment:** The powertype of `building:Roofing` by the orientation towards a particular compass direction.

We provide the following built-in values:

- blg-class:NorthFacingRoofing
- blg-class:SouthFacingRoofing
- blg-class:EastFacingRoofing
- blg-class:WestFacingRoofing
- blg-class:NorthEastFacingRoofing
- blg-class:NorthWestFacingRoofing
- blg-class:SouthEastFacingRoofing
- blg-class:SouthWestFacingRoofing

### building:ClassOfRoofingByConstruction

**label:** Class Of Roofing By Construction

**comment:** The powertype of `building:Roofing` By Construction

We provide the following built-in values:

- blg-class:FlatRoofing
- blg-class:PitchedRoofing
- blg-class:RoofRooms
- blg-class:ThatchedRoofing

### building:ClassOfRoofingByInsulationLocation

**label:** Class Of Roofing By Insulation Location

**comment:** The powertype of `building:Roofing` By Insulation Location

We provide the following built-in values:

- blg-class:CeilingInsulated
- blg-class:Insulated
- blg-class:AdditionalInsulation
- blg-class:InsulatedAtRafters
- blg-class:InsulatedWithThatched
- blg-class:LimitedInsulation
- blg-class:LoftInsulation
- blg-class:NoInsulationInRoof
- blg-class:ThatchedWithAdditionalInsulation

### building:ClassOfRoofingByInsulationThickness

**label:** Class Of Roofing By Insulation Thickness

**comment:** The powertype of `building:Roofing` By Insulation Thickness

We provide the following built-in values:

- blg-class:0mm_RoofingInsulation
- blg-class:100mm_RoofingInsulation
- blg-class:12mm_RoofingInsulation
- blg-class:150mm_RoofingInsulation
- blg-class:200mm_RoofingInsulation
- blg-class:250mm_RoofingInsulation
- blg-class:25mm_RoofingInsulation
- blg-class:270mm_RoofingInsulation
- blg-class:300mm_RoofingInsulation
- blg-class:350mm_RoofingInsulation
- blg-class:400mm_RoofingInsulation
- blg-class:50mm_RoofingInsulation
- blg-class:75mm_RoofingInsulation
- blg-class:MoreThan300mm_RoofingInsulation
- blg-class:MoreThan400mm_RoofingInsulation

### building:ClassOfRoofingByMaterial

**label:** ClassOfRoofingByMaterial

**comment:** The powertype of `building:Roofing` by the primary constituent material.

We provide the following built-in values:

- blg-class:TileOrStoneOrSlateRoofing
- blg-class:ClayOrStoneRoofing
- blg-class:MetalRoofing
- blg-class:SlateRoofing
- blg-class:GlassOrPolycarbonateRoofing
- blg-class:ThatchRoofing
- blg-class:AsbestosRoofing
- blg-class:ConcreteOrWaterproofMembraneRoofing
- blg-class:FabricRoofing
- blg-class:MixedMaterialRoofing
- blg-class:TileRoofing
- blg-class:SheetRoofing

### building:ClassOfRoofingByShape

**label:** ClassOfRoofingByMaterial

**comment:** The powertype of `building:Roofing` by the shape of the roof.

We provide the following built-in values:

- blg-class:MixedRoofing

## building:Walling

**label:** Walling

**comment:** An `ies:ArtificialFeature` that is a vertical or near-vertical arrangement of building materials, possibly discontinuous, that forms the lateral boundaries of enclosed Spaces. Walling serves to enclose, divide, or protect internal spaces from the external environment or from adjacent spaces. Unlike Glazing, walling is primarily opaque, though it may incorporate openings or glazed sections.

Examples include: the exterior brick walling of a Victorian terrace; party walling shared between semi-detached houses; internal partition walling dividing office spaces.

### building:ClassOfWalling

**label:** Class Of Walling

**comment:** The powertype of  `building:Walling`. Instances of this class provide orthogonal categorisations of walling extents, such as by construction method, insulation status, structural function, or orientation.

We provide the following built-in values:

- blg-class:SystemBuiltWalling

### building:ClassOfWallingByInsulation

**label:** Class Of Walling By Insulation

**comment:** The powertype of  `building:Walling` By Insulation.

We provide the following built-in values:

- blg-class:AdditionalWallInsulation
- blg-class:ExternalInsulation
- blg-class:FilledWallCavityInsulation
- blg-class:InsulatedWalling
- blg-class:InternalInsulation
- blg-class:NoInsulationInWalling
- blg-class:PartiallyInsulatedWalling

### building:ClassOfWallingByMaterial

**label:** Class Of Walling By Material

**comment:** The powertype of  `building:Walling` By the primary material.

We provide the following built-in values:

- blg-class:MasonryWalling
- blg-class:StoneOrLimestoneWalling
- blg-class:TimberFrameWalling
- blg-class:SteelFrameWalling
- blg-class:GlassWalling
- blg-class:PolycarbonateWalling
- blg-class:BrickCladWalling
- blg-class:SolidBrickWalling
- blg-class:SlateCladWalling
- blg-class:TimberCladWalling
- blg-class:FibreCementCladWalling
- blg-class:MetalCladWalling
- blg-class:CobWalling

## building:WoodFlow

**label:** Wood Flow

**comment:** A `building:RenewableEnergyCarrierFlow` that consists of wood, that is, the strengthening and nutrient-conducting tissues of trees, lianas, and shrubs.

### building:ClassOfEnergyCarrierFlow

**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`

We provide the following built-in values:

- building:WoodLogsFlow
- building:WoodChipsFlow
- building:WoodPelletsFlow

## ies:Structure

**label:** Structure

**comment:** An `ies:Entity` that maintains coherent form and exhibits structural integrity.

### building:ClassOfStructureByPhysicalState

**label:** Class Of Structure By Physical State

**comment:** The powertype of `ies:Structure` by its physical state.

We provide the following built-in values:

- blg-class:CompletedStructure
- blg-class:StructureUnderConstruction
- blg-class:DerelictStructure

### building:ClassOfStructureByUse

**label:** Class Of Structure By Use

**comment:** The powertype of `ies:Structure` by its primary functional use.

We provide the following built-in values:

- blg-class:AgricultureAndAquacultureStructure
- blg-class:MedicalOrHealthStructure
- blg-class:MixedUseStructure
- blg-class:ConstructionTransitionalStructure
- blg-class:ConstructionStructure
- blg-class:ResidentialStructure
- blg-class:UnknownNaturalStructure
- blg-class:UtilitiesAndEnvironmentalProtectionStructure
- blg-class:UnknownArtificialStructure
- blg-class:SportsAndRecreationStructure
- blg-class:GovernmentOrPublicAdministrationStructure
- blg-class:HistoricOrHeritageStructure
- blg-class:HospitalityAndTemporaryStayStructure
- blg-class:EducationStructure
- blg-class:DefenceStructure
- blg-class:AttractionOrActivityStructure
- blg-class:CommercialAnimalServicesStructure
- blg-class:CommercialDistributionOrStorageStructure
- blg-class:CommercialOtherStructure
- blg-class:CommercialIndustrialOrManufacturingStructure
- blg-class:CommercialRetailStructure
- blg-class:CommunityEmergencyServicesStructure
- blg-class:CommunityFuneralServicesStructure
- blg-class:CommunityOtherStructure
- blg-class:CommunityReligiousStructure
- blg-class:AirTransportStructure
- blg-class:WaterTransportStructure
- blg-class:RoadTrackOrPathTransportStructure
- blg-class:RailTransportStructure

## None

**label:** None

**comment:** None

### building:UkDomesticEnergyPerformanceBand

**label:** Energy Performance Band

**comment:** A `building:EnergyPerformanceBand` according to UK Domestic SAP.  Note that values tested are rounded before being tested against the band.

We provide the following built-in values:

- building:UKDomesticEPC_G
- building:UKDomesticEPC_F
- building:UKDomesticEPC_E
- building:UKDomesticEPC_A
- building:UKDomesticEPC_B
- building:UKDomesticEPC_C
- building:UKDomesticEPC_D

## Index

- [Built In Classifiers](#built-in-classifiers)
- [blg-class:ClayOrStoneRoofing](#blg-classclayorstoneroofing)
  - [building:ClassOfRoofingByMaterial](#buildingclassofroofingbymaterial)
- [blg-class:ConcreteOrWaterproofMembraneRoofing](#blg-classconcreteorwaterproofmembraneroofing)
  - [building:ClassOfRoofingByMaterial](#buildingclassofroofingbymaterial)
- [blg-class:DoubleGlazed](#blg-classdoubleglazed)
  - [building:ClassOfGlazingByPaneCount](#buildingclassofglazingbypanecount)
- [blg-class:GlassOrPolycarbonateRoofing](#blg-classglassorpolycarbonateroofing)
  - [building:ClassOfRoofingByMaterial](#buildingclassofroofingbymaterial)
- [blg-class:GraniteOrWhinstoneWalling](#blg-classgraniteorwhinstonewalling)
  - [building:ClassOfWallingByMaterial](#buildingclassofwallingbymaterial)
- [blg-class:MasonryWalling](#blg-classmasonrywalling)
  - [building:ClassOfWallingByMaterial](#buildingclassofwallingbymaterial)
- [blg-class:StoneOrLimestoneWalling](#blg-classstoneorlimestonewalling)
  - [building:ClassOfWallingByMaterial](#buildingclassofwallingbymaterial)
- [blg-class:StoneWalling](#blg-classstonewalling)
  - [building:ClassOfWallingByMaterial](#buildingclassofwallingbymaterial)
- [blg-class:WaterproofMembraneRoofing](#blg-classwaterproofmembraneroofing)
  - [building:ClassOfRoofingByMaterial](#buildingclassofroofingbymaterial)
- [building:AccessPoint](#buildingaccesspoint)
  - [building:ClassOfAccessPointByAccessMode](#buildingclassofaccesspointbyaccessmode)
  - [building:ClassOfAccessPointByAccessPurpose](#buildingclassofaccesspointbyaccesspurpose)
  - [building:ClassOfAccessPointByObstruction](#buildingclassofaccesspointbyobstruction)
- [building:BiofuelFlow](#buildingbiofuelflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:Building](#buildingbuilding)
  - [building:ClassOfBuildingByBuiltStatus](#buildingclassofbuildingbybuiltstatus)
  - [building:ClassOfBuildingByCompletionStatus](#buildingclassofbuildingbycompletionstatus)
  - [building:ClassOfBuildingByConnectivity](#buildingclassofbuildingbyconnectivity)
  - [building:ClassOfBuildingByRiskGrade](#buildingclassofbuildingbyriskgrade)
  - [building:ClassOfBuildingByTopLevelFeature](#buildingclassofbuildingbytoplevelfeature)
- [building:BuildingUnit](#buildingbuildingunit)
  - [building:ClassOfBuildingUnitByBuiltForm](#buildingclassofbuildingunitbybuiltform)
  - [building:ClassOfBuildingUnitByDwellingType](#buildingclassofbuildingunitbydwellingtype)
  - [building:ClassOfBuildingUnitByFunctionalPurpose](#buildingclassofbuildingunitbyfunctionalpurpose)
  - [building:ClassOfBuildingUnitByPresenceOfHeating](#buildingclassofbuildingunitbypresenceofheating)
  - [building:ClassOfBuildingUnitByTenure](#buildingclassofbuildingunitbytenure)
- [building:CoalFlow](#buildingcoalflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:ElectricityFlow](#buildingelectricityflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:EnergyCarrierFlow](#buildingenergycarrierflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:Flooring](#buildingflooring)
  - [building:ClassOfFlooringByConstruction](#buildingclassofflooringbyconstruction)
  - [building:ClassOfFlooringByInsulation](#buildingclassofflooringbyinsulation)
- [building:Flooring-CeilingWork](#buildingflooring-ceilingwork)
  - [building:ClassOfFlooring-CeilingWorkByVerticalAdjacency](#buildingclassofflooring-ceilingworkbyverticaladjacency)
- [building:Glazing](#buildingglazing)
  - [building:ClassOfGlazingByPaneCount](#buildingclassofglazingbypanecount)
- [building:HeatingControlSystem](#buildingheatingcontrolsystem)
  - [building:ClassOfHeatingControlSystem](#buildingclassofheatingcontrolsystem)
- [building:HeatingOilFlow](#buildingheatingoilflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:LiquidBiofuelFlow](#buildingliquidbiofuelflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:MineralFuelFlow](#buildingmineralfuelflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:NonRenewableEnergyCarrierFlow](#buildingnonrenewableenergycarrierflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:PartlyRenewableEnergyCarrierFlow](#buildingpartlyrenewableenergycarrierflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:RenewableEnergyCarrierFlow](#buildingrenewableenergycarrierflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [building:RenovationProject](#buildingrenovationproject)
  - [building:RdSAPWorkType](#buildingrdsapworktype)
- [building:Roofing](#buildingroofing)
  - [building:ClassOfRoofingByCompassOrientation](#buildingclassofroofingbycompassorientation)
  - [building:ClassOfRoofingByConstruction](#buildingclassofroofingbyconstruction)
  - [building:ClassOfRoofingByInsulationLocation](#buildingclassofroofingbyinsulationlocation)
  - [building:ClassOfRoofingByInsulationThickness](#buildingclassofroofingbyinsulationthickness)
  - [building:ClassOfRoofingByMaterial](#buildingclassofroofingbymaterial)
  - [building:ClassOfRoofingByShape](#buildingclassofroofingbyshape)
- [building:Walling](#buildingwalling)
  - [building:ClassOfWalling](#buildingclassofwalling)
  - [building:ClassOfWallingByInsulation](#buildingclassofwallingbyinsulation)
  - [building:ClassOfWallingByMaterial](#buildingclassofwallingbymaterial)
- [building:WoodFlow](#buildingwoodflow)
  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)
- [ies:Structure](#iesstructure)
  - [building:ClassOfStructureByPhysicalState](#buildingclassofstructurebyphysicalstate)
  - [building:ClassOfStructureByUse](#buildingclassofstructurebyuse)
- [None](#none)
  - [building:UkDomesticEnergyPerformanceBand](#buildingukdomesticenergyperformanceband)
