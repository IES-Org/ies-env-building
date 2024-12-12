# `ies-building` A Domain Ontology of `ies`

In this document we set out an exposition of how the `ies-building` domain ontology arose through reference to  IES 4.2 and later 4.3 release candidate, and the IRIS (retrofit) demonstrator within the National Digital Twin Project (NDTP).

## Background

The National Digital Twin Project (NDTP) is building a series of demonstrator applications to illustrate various use cases and benefits to be gained from an integration architecture that is grounded in a formal data standard.  The data standard used is based on the IES (Information Exchange Standard).

The IES standard is currently at version 4.2. However, review includes version 4.3 release candidate.  In this document, we document a set of proposals to change and extend IES to accommodate the parts of the NDTP use cases that focus on the (mainly) residential built environment.  In doing so, we allocate additions to the **building:** namespace.  Here we document the changes necessary to support the IRIS "retrofit" demonstrator.  The net effect of this activity will be the first version of the `ies:building` domain ontology.

Retrofit involves combining data from a number of data sources, which are elaborated in the section below.  The specific use case is to facilitate the identification of residential dwellings that meet certain energy and household criteria.

## Interpretation Notes and Diagrams

All the diagrams in this document follow the basic nomenclature that is standard in the IES community by way of colours and use of stereotypes.  When it comes to sample data we reject meaningful human readable URIs in favour of using and displaying the corresponding `rdfs:label` instead.

## Sample Dataset

We received two files as sample data for the "retrofit" use case.  The first relates to the base address data; the second is constructed from the EPC (Energy Performance Certificate) database.  

Each of these has been passed through a profiling tool and the results are linked below:

[Address Base](../sample_data/address_base_prototype.html)

[EPC Profile](../sample_data/address_profiling_prototype.html)

Where there are relatively few categorical options, we include all of the options indicated by the sample data.

Most of the discussion below is in respect of a property at 53, Woodbine Close; Newport as set out below:

**LMK_KEY:** 1392526679062015120317481791078835

**UPRN:** 10023713141

**Address:** 53, Woodbine Close, Newport, PO30 1AE

**Postcode:** PO30 1AE

**EnvironmentalImpactRating:** 73.0

**tCO2:** 2.3

**HeatingCost(£/yr):** 381.0

**SAPRating:** 74.0

**SAPBand:** C ['F', 'D', nan, 'E', 'C', 'G', 'B', 'A']

**LodgementDate:** 2015-12-03

**PropertyType:** House ['House', 'Other', 'Bungalow', nan, 'Flat', 'Maisonette']

**ConstructionAgeBand:** 2003-2006 ['1900-1929', '1983-1990', nan, '1930-1949', '1967-1975', '1976-1982', '1996-2002', '2003-2006', '2007Onwards', '1950-1966', '2021', '2022', '1991-1995', '2007-2011', '2023', '2019', '2012Onwards', '2018', '2017', '2020', '2014']

**BuiltForm:** MidTerrace ['Detached', nan, 'SemiDetached', 'MidTerrace', 'EndTerrace', 'EnclosedEndTerrace', 'EnclosedMidTerrace']

**StoreysCount:** None

**FlatLevel:** None

**MainHeatingCategory:** BoilerRadiatorsMainsGas ['ElectricHeaters', 'BoilerRadiatorsMainsGas', nan, 'Other', 'BoilerRadiatorsLPG', 'BoilerRadiatorsDualFuel', 'BoilerUnderfloorMainsGas', 'BoilerRadiatorsOil', 'BoilerRadiatorsWood', 'BoilerRadiatorsElectric' 'NoSystemPresent', 'CommunityScheme', 'AirSourceHeatPump' 'GroundSourceHeatPump', 'RoomHeatersMainsGas', 'WarmAirMainsGas', 'ElectricUnderfloor', 'WaterSourceHeatPump']

**MainFuelType:** MainsGas ['Electricity', 'MainsGas', nan, 'Coal', 'LPG', 'DualFuel', 'Oil', 'WoodLogs', 'NoSystem', 'Biomass', 'WoodPellets', 'Invalid', 'SmokelessCoal', 'Anthracite', 'WoodChips']

**MainHeatingControl:** 2106 [87 values]

**RoofConstruction:** Pitched ['Pitched', nan, 'RoofRooms', 'AnotherDwellingAbove', 'OtherPremisesAbove', 'Thatched', 'Flat']

**RoofInsulationLocation:** LoftInsulation ['LoftInsulation', nan, 'CeilingInsulated', 'InsulatedAssumed', 'NoInsulationAssumed', 'Insulated', 'InsulatedAtRafters', 'LimitedInsulationAssumed', 'NoInsulation', 'LimitedInsulation', 'NoInsulationassumed', 'Other', 'Thatched', 'ThatchedWithAdditionalInsulation']

**RoofInsulationThickness:** 200mm ['100mm', '200mm', nan, '25mm', '250mm', '150mm', '350mm', '300+mm', '400+mm', '75mm', '300mm', '50mm', '270mm', '400mm', '12mm', '0mm']

**WallConstruction:** TimberFrame ['CavityWall', 'Other', 'GraniteOrWhinstone', 'SolidBrick', 'TimberFrame', 'Sandstone', 'ParkHomeWall', 'SystemBuilt', 'Cob']

**WallInsulationType:** Insulated ['NoInsulation', nan, 'Insulated', 'PartialInsulation', 'ExternalInsulation', 'InternalInsulation']

**FloorConstruction:** Suspended ['Suspended', nan, 'Solid', 'OtherPremisesBelow', 'AnotherDwellingBelow', 'Other']

**FloorInsulation:** Insulated ['NoInsulation', nan, 'LimitedInsulation', 'Insulated']

**MultipleGlazingType:** DoubleGlazingAfter2002 ['SecondaryGlazing', 'DoubleGlazingAfter2002', 'DoubleGlazingBefore2002', nan, 'DoubleGlazing', 'SingleGlazing', 'TripleGlazing']

**OpenFireplacesCount:** 0

**Renewables:** 0

**Ventilation:** Natural ['Natural', nan, 'Mechanical, Supply And Extract',
       'Mechanical, Extract Only']

**WaterHeatingCost(£/yr):** 122.0

**LightingCost(£/yr):** 81.0

**TotalFloorArea:** 84.0

**FuzzyMatched:** 0

**CertificateType:** domestic ['domestic', 'non_domestic']

In addition to this example, we use another row of the sample in order to have values for **StoreysCount** and **FlatLevel**.  For this we choose 49 Napoleons Landing, Esplanade, Sandown, PO36 8JS.  At this location we have a Flat on the 3rd floor of a 9 storey building.  These values will be the subject of Delta 7 below.

## Theme 1: Structure, Space, AddressableLocation

IES 4.3rc has `ies:RealEstate` which is both an `ies:Location` and `ies:Asset`.  The as-is extract for this is shown in the figure below:

![Real Estate in v4.3rc](./generated_diagrams/RealEstateAsIs.png)

We identified two issues with this.  Not all buildings meet the requirement to be both permanently located and available for sale as suggested by the definition of `ies:RealEstate` *"A Location (and an Asset) that has been defined or constructed for the purpose of ownership"*.  Also, some of our sample data clearly related to parts of a building (like a flat or maisonette within a larger building).

Our solution to this is to recommend a new `rdfs:subClassOf ies:Entity`, `building:Structure`.  `building:Structure` is defined more generally as *"An `ies:Entity` that is human-made, has a defined shape and stability and is meant to protect a region of space from atmospheric agents; a structure can exist in different states over time.  The `building:Space` that is enclosed by a structure is often divided into smaller `building:Space`s by various arrangement of `building:BuiltElement`s."*.  This more general entity allows us to accommodate many different configurations and purposes, including mobile homes, sites offices etc.  These two constructs are shown in the diagram below:

![Structure and Space](/Users/simonshapiro/dbt/Sprint_2/ies-building/qa_submission_documentation/StructureAndState.png)


### A brief diversion into UPRN

The UK's Unique Property Reference Number (UPRN) system is an integral part of the nation's address management infrastructure. Each UPRN is a unique identifier assigned to every spatial address in the United Kingdom. This system, managed by [GeoPlace](https://www.geoplace.co.uk/), ensures that every property, from residential homes to commercial buildings, can be precisely identified and referenced. UPRNs are widely used by government bodies, emergency services, and businesses for various applications including planning, development, and service delivery. By providing a consistent and unambiguous way to identify properties, the UPRN system plays a crucial role in improving the efficiency and accuracy of location-based services across the UK.

UPRNs are also assigned to non-buildings like post-boxes, bus stops, and even defibrillators.  We thus, propose `building:UPRN` as an `ies:GeoIdentity` used to identify some `building:AddressableLocation` which we propose adding as `rdfs:subClassOf ies:Location`. The relationship to `ies` is shown below.

![UPRN and Addressable Location](/Users/simonshapiro/dbt/Sprint_2/ies-building/qa_submission_documentation/AddressableLocation.png)

### Putting it together

We can now identify an `building:AddressableLocation` by its `building:UPRN`, as shown in the example below.  We have additionally added `ies:PostalCode` and `ies:FirstLineOfAddress`.

![UPRN Example](Sprint_2/ies-building/qa_submission_documentation/UPRNExample.png)

What can we expect to find at that `building:AddressableLocation`?  This is where we need the more nuanced aspects of `building:Structure` and `building:Space`.

The area in the UK corresponding to PO30 1AE is displayed in the Google earth image below.

![Google Earth View](/Users/simonshapiro/dbt/Sprint_2/ies-building/qa_submission_documentation/google_earth_PO30_1AE.png)

Our sample data refers to a specific `building:AddressableLocation` which requires either the `building:UPRN` or the `ies:FirstLineOfAddress` namely "53 Woodbine Close".  As you can see from the Google street view of the residence it is part of a multi-residence structure.

![Google Street View](/Users/simonshapiro/dbt/Sprint_2/ies-building/qa_submission_documentation/google_street_view_PO30_1AE.png)

The homes are clearly joined up sharing some parts of walls between them.  Since we are not concerned about that, we regard 53 Woodbine as a `building:Structure`.  Later in this document we describe an apartment, which is handled differently.