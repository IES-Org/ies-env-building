= `ies-building` A Domain Ontology of `ies`

In this document we set out an exposition of how the `ies-building` domain ontology arose through reference to  IES 4.2 and later 4.3 release candidate, and the IRIS (retrofit) demonstrator within the National Digital Twin Project (NDTP).

== Background

The National Digital Twin Project (NDTP) is building a series of demonstrator applications to illustrate various use cases and benefits to be gained from an integration architecture that is grounded in a formal data standard.  The data standard used is based on the IES (Information Exchange Standard).

The IES standard is currently at version 4.2. However, review includes version 4.3 release candidate.  In this document, we document a set of proposals to change and extend IES to accommodate the parts of the NDTP use cases that focus on the (mainly) residential built environment.  In doing so, we allocate additions to the **building:** namespace.  Here we document the changes necessary to support the IRIS "retrofit" demonstrator.  The net effect of this activity will be the first version of the `ies:building` domain ontology.

Retrofit involves combining data from a number of data sources, which are elaborated in the section below.  The specific use case is to facilitate the identification of residential dwellings that meet certain energy and household criteria.

== Interpretation Notes and Diagrams

All the diagrams in this document follow the basic nomenclature that is standard in the IES community by way of colours and use of stereotypes.  When it comes to sample data we reject meaningful human readable URIs in favour of using and displaying the corresponding `rdfs:label` instead.

include::../../tests/README.adoc[leveloffset=+1]

include::../requirements/requirements.adoc[leveloffset=+1]

== Sample Dataset

We received two files as sample data for the "retrofit" use case.  The first relates to the base address data; the second is constructed from the EPC (Energy Performance Certificate) database.  

Each of these has been passed through a profiling tool and the results are linked below:

[Address Base](../../src/data/address_base_prototype.html) 

[EPC Profile](../../src/data/address_profiling_prototype.html)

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

== Feature: Precisely identify structures in the built environment

IES 4.3rc has `ies:RealEstate` which is both an `ies:Location` and `ies:Asset`.  The as-is extract for this is shown in the figure below:

image::./generated_diagrams/RealEstateAsIs.png[Real Estate in v4.3rc]

We identified two issues with this.  Not all buildings meet the requirement to be both permanently located and available for sale as suggested by the definition of `ies:RealEstate` *"A Location (and an Asset) that has been defined or constructed for the purpose of ownership"*.  Also, some of our sample data clearly related to parts of a building (like a flat or maisonette within a larger building).

Our solution to this is to recommend a new `rdfs:subClassOf ies:Entity`, `building:Structure`.  `building:Structure` is defined more generally as *"An `ies:Entity` that is human-made, has a defined shape and stability and is meant to protect a region of space from atmospheric agents; a structure can exist in different states over time.  The `building:Space` that is enclosed by a structure is often divided into smaller `building:Space`s by various arrangement of `building:BuiltElement`s."*.  This more general entity allows us to accommodate many different configurations and purposes, including mobile homes, sites offices etc.  These two constructs are shown in the diagram below:

image::./generated_diagrams/StructureAndSpace.png[Structure and Space]

=== A brief diversion into UPRN

The UK's Unique Property Reference Number (UPRN) system is an integral part of the nation's address management infrastructure. Each UPRN is a unique identifier assigned to every spatial address in the United Kingdom. This system, managed by [GeoPlace](https://www.geoplace.co.uk/), ensures that every property, from residential homes to commercial buildings, can be precisely identified and referenced. UPRNs are widely used by government bodies, emergency services, and businesses for various applications including planning, development, and service delivery. By providing a consistent and unambiguous way to identify properties, the UPRN system plays a crucial role in improving the efficiency and accuracy of location-based services across the UK.

UPRNs are also assigned to non-buildings like post-boxes, bus stops, and even defibrillators.  We thus, propose `building:UPRN` as an `ies:GeoIdentity` used to identify some `building:AddressableLocation` which we propose adding as `rdfs:subClassOf ies:Location`. The relationship to `ies` is shown below.

image::./generated_diagrams/AddressableLocation.png[UPRN and Addressable Location]

=== Putting it together

We can now identify an `building:AddressableLocation` by its `building:UPRN`, as shown in the example below.  We have additionally added `ies:PostalCode` and `ies:FirstLineOfAddress`.

image::./generated_diagrams/UPRNExample.png[UPRN Example]

What can we expect to find at that `building:AddressableLocation`?  This is where we need the more nuanced aspects of `building:Structure`, `building:Building`, `building:StructureUnit`, and `building:Space`.

The area in the UK corresponding to PO30 1AE is displayed in the Google earth image below.

image::./supporting_assets/google_earth_PO30_1AE.png[Google Earth View]

Our sample data refers to a specific `building:AddressableLocation` which requires either the `building:UPRN` or the `ies:FirstLineOfAddress` namely "53 Woodbine Close".  As you can see from the Google street view of the residence it is part of a multi-residence structure.

image::./supporting_assets/google_street_view_PO30_1AE.png[Google Street View]

The homes are clearly joined up sharing some parts of walls between them. How are we to describe these and deal with other matters like apartments in multi-use, multi-storey buildings?

The diagram below shows a large and complex building and some of the floor plans of units within it.  This will act as the backdrop for the exposition that follows.

image::./supporting_assets/buildings_context.png[Context of buildings]

We subClass `building:Structure` with the `building:Building` class; which is defined as *"A `building:Structure` that is created to serve specific functions, typically for human occupation or use, such as residential, commercial, industrial, or public purposes. Like other structures, a building can exist in various states over time and is characterized by aspects like architectural design, construction methods, and materials used."*

In the case of the `building:Building` being spread across multiple horizontal layers, we additionally need `building:Storey`; *"An `ies:Entity` that is a (primarily) horizontal aggregation of `building:Space`s, vertically delimited by structural boundaries such as floors and ceilings."*

The diagram below shows the basic building blocks.

image::./generated_diagrams/BuildingBasic.png[Structue, Building, and Storey]

Returning to the sample data at 53 Woodbine Close.  From the street level it is difficult to tell how integrated it is into the surrounding units.  The aerial view provides more detail, clearly showing that multiple units are joined together.  This is the case with most terraces.  So we need to describe the `building:Building` and the `building:StructureUnit` that is part of it.

The diagram below shows this detail for our sample of 53 Woodbine Close.

image::./generated_diagrams/ConstructedStateExample.png[Constructed State Example]

Notice that we differentiate in location, and construction state between the building and the part of it that is 53 Woodbine Close.  There may be many modelling situations where this level of detail is not needed and users of the ontology will need to make informed choices in this regard.

In most cases construction takes place *in situ* and we need to recognize the association of a `building:Building` to its `ies:Location` identified by the postal code only, and the `building:StructureUnit` to the `building:AddressableLocation` which can be identified by postal code and one of UPRN or first line of address.  This is achieved by instances of `ies:ConstructedState`, which can carry construction start and end dates.  An alternative for `building:Structures` (like site offices or park homes) is a simpler `ies:State` that has the `building:Structure` with an `ies:inLocation` relationship with the  `building:AddressableLocation`.

We include below the `turtle` snippet for the 53 Woodbine.

```turtle
ex:PROTO_da6be1e8 a building:StructureUnit ;
    ies:isPartOf ex:769214a3 ;
    rdfs:label "The StructureUnit regarded as 53, Woodbine" ; 
    ies:inLocation ex:LOC_f48d60dd, ex:LOC_1e9467 ;
    ies:isIdentifiedBy  ex:UPRN_10023713141, ex:_6c60c62a, ex:PCODE_PO30_1AE .
```

Notice the difference between `ies:inLocation` and `ies:isIdentifiedBy`.  In this case the `building:StructureUnit` has three identifiers.  The URPN identifies both this `building:StructureUnit` as well as the associated `building:AddressableLocation`.  Similarly, for the `ies:PostalCode` which (partially) identifies this `building:StructureUnit` as well as the general area `ies:Location`, which will have many other `building:Structure` in it.

The data asserts that there is a state of the `building:Building` that was a `building:ConstructedState` between the illustrative dates of 1 January 2003 and 31 December 2006 in the `ies:Location` - in fact we only know somewhere within the area defined by the postal code at this stage.  In addition, we have a similar `building:StructureUnit` which is what we would recognize as  53 Woodbine Close.  Other features of this domain will address the energy efficiency assessments of this `building:StructureUnit.`

We now turn our attention to flats, apartments and other designated spaces within a `buildingBuilding`. 

The image below is another row of the sample data, namely 49 Napoleons Landing.

image::./supporting_assets/google_earth_PO36_8JS.png[Aerial view of Napoleons Landing]

49 is on the third floor of the 9 storey building second from the left in the image.  To record this information we need some additional classes: `building:Storey` - the mainly horizontal group of `building:StructureUnit`s or `building:Space`s; and the count of `building:Storey`s that are part of the building; which is achieved by grouping them into a finite set of `building:Storey`s.

The classes for this shown in the diagram below:

image::./generated_diagrams/MultiStoreyBuilding.png[Multi-storey Building]

Adding the sample data, we get

image::./generated_diagrams/MultiStoreyBuildingExample.png[Multi-storey Building Example]

Inspecting the above diagram together with the Google Earth view showing the area covered by the postal code below, we get the following English like description read from 49 Napoleons Landing.

49 Napoleons Landing is a `building:StructureUnit` which is part of the 3rd `building:LevelInStructure`, which is a `building:Storey` that part of the 9 `building:AllStoreysOfInStructure` which are part of Napoleons Landing which is a `building:Building` located in the area of land identified by the `ies:PostalCode` PO36 8JS.  We have used the very stilted language above to show the utility of the ontology snippet covered here.

image::./supporting_assets/google_searth_PO36_8JS_area.png[Area covered by postal code PO36 8JS]

== Partially addressing competency questions

As seen in the requirements above, competency questions CQ3, CQ4 and CQ9 depend on being able to identify a `building:Structure`.  We derive three feature related competency questions:

**Feature:Identity-CQ1:** Identify all `building:Structure` within a certain `ies:PostalCode`.

**Feature:Identity-CQ2:** Identify all `building:Structure` within a group of `ies:PostalCode`.

**Feature:Identity-CQ3:** Identify all `building:Structure` that can be addressed via a `building:UPRN`

**Feature:Identity-CQ1:**

The query below shows how this competency question is translated into a `sparql` query.  It has been added to the test suite and reported on in the section Test Results below:

include::../../tests/unit/mustrd_specs/structures_at_a_postal_code.adoc[]

The query proceeds as follows: find all postal codes represented by the provided sequence of character; for each of those, find all `ies:Locations`; find all the structures at those locations.

An important point is the use of the construct `rdfs:subClassOf*`, this returns everything at or below that on the subClass hierarchy.  In situations where inference is turned on in the rdf data store, the appropriate statements may already be present and we would have `rdfs:subClassOf`.

**Feature:Identity-CQ2:**

The query below shows how this competency question is translated into a `sparql` query.  It has been added to the test suite and reported on in the section Test Results below:

include::../../tests/unit/mustrd_specs/structures_at_a_postal_code_collection.adoc[]

**Feature:Identity-CQ3:**

The query below shows how this competency question is translated into a `sparql` query.  It has been added to the test suite and reported on in the section Test Results below:

include::../../tests/unit/mustrd_specs/structures_at_a_uprn.adoc[]

== Test Results

Test results are kept up to date and can be found in the folder under the tests directory - test_run_log.

As of the commit associated with this report, all test were passed or met their technical thresholds

== Conclusion

The report described the first feature of the ies-building domain ontology: Identifying structures.  It incorporates a number of tests that have been successfully passed.
