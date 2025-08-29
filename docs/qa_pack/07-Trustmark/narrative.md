# TrustMark retrofit data

## 1. Introduction

TrustMark (2005) Limited is a not-for-profit organisation, operating under a Master Licence Agreement, issued by the Government's Department for Business & Trade. It is the only UK Government-Endorsed Quality Scheme for work carried out in and around the home.

Businesses that are issued a TradeMark licence collect data relating to the property and send them to a Data Warehouse and Retrofit Portal where they are collected for long-term storage and retrieval.

While the TrustMark scheme covers a wide range of renovation works, this conceptualisation focuses on energy efficiency (also known as Retrofit) works to homes and their corresponding measurements. The conceptual model is based on the design patterns specified in the IES top-level ontology, and is integrated to the existing concepts already present in the `ies-building` ontology at the time of writing.

## 2. Personal Data

The TrustMark privacy notice (v1.4) makes the distinction between personal data, which are the data regarding the legal occupier of a house, and data related to the property own and/or occupied when the renovation work was carried out. The name of a person or organisation that has residence in a given `building:Structure` is identified with the class `ies:Name`,  which is a generic representation limited to a given context. This representation can be linked to a `building:Resident`, i.e. the temporal state of a Responsible Actor characterised by having legal domicile in a given `building:Structure`, using the existing property `ies:hasName`. 

A generic property, `building:hasDomicileIn`, relates the `building:Resident` to its legal domicile in a `building:StructureUnitState`, while a more specific `building:residesIn` sub-property is used to state that a physical person (`ies:PersonState`)  has legal domicile in a `building:ResidentialDwelling`.

The personal data section also includes fields identifying the contractor who carried out the retrofit work, which is modelled with the generic class `building:Installer`, which is an `ies:EventParticipant` where a `ies:ResponsibleActor` has a role in a `building:ConstructionProject`.  The more specific sub-class `building:TMInstaller` is reserved to TrustMark installers only, which have been certified under the TrustMark quality scheme and own a corresponding `building:TMLicence`. The property `building:hasTMLicence` is specifically designed to connect a `building:TMInstaller` to its `building:TMLicence`, while the standard `ies:isIdentifiedBy` top-level property connects the licence to its corresponding `building:TMLicenceNumber`.

## 3. Project and Property details

Many of the fields contained in the TrustMark data model involve references to types of projects, assessments, tests, their stages and characteristics, along with structural information about a building, such as the solid walls, cavity walls, high rise walls, and various others. 

A generic class of `building:ConstructionProject` has been created as a sub-class of `ies:Event` to accommodate a taxonomy of the work types specified in the data model. Three sister sub-classes,  `building:Demolition`,  `building:NewBuild`,  and `building:RenovationProject`, are defined to further classify the type of construction project. Note that the demolition and construction of new buildings are not in the scope of TrustMark, but are here defined for completeness. The class of renovation projects has powertype `building:ClassOfRenovationProject`, and uses its sub-class `building:RdSAPWorkType` as a classifier, whose instances are also sub-classes of  `building:RenovationProject`. The data dictionary specifies three instances of work type:  `building:EnergyEfficiencyProject`,  `building:RepairMaintenanceImprovement`,  and `building:OtherProject`. 

The Data Dictionary specifies a “Measure Category” and a “Measure Type” field, which are meant to record the *parts* or the *equipment* of the structure that are targeted by the work, with measure types being more specific than measure categories. For example, “Park home insulation” is a measure category value, whereas “Park home insulation - floor” is a measure type value.  The following table shows an example of instances of work type, measure category, and measure type for the "Assessment" category:

| Work Type                         | Measure Category | Measure Type                        |
| :-------------------------------- | :--------------- | :---------------------------------- |
| Energy Efficiency                 | Assessment       | Aerial & Satellite Installations    |
| Energy Efficiency                 | Assessment       | Retrofit                            |
| Repair, Maintenance & Improvement | Assessment       | Spray Foam Assessment               |
| Repair, Maintenance & Improvement | Assessment       | Damp and Timber Survey              |
| Repair, Maintenance & Improvement | Assessment       | Independent Surveillance Assessment |
| Repair, Maintenance & Improvement | Assessment       | Conservatory Roof Replacement       |

Trustmark and rdSAP have similar lists when describing the activities associated with energy performance improvement; with a large overlap. The overlap comes from the fact that both were shaped around the same policy drivers: the UK’s energy-efficiency retrofit programmes (ECO, PAS 2030/2035) and the EPC framework. TrustMark needed a controlled vocabulary of retrofit measures to support compliance and lodgement, while RdSAP needed a set of improvement options to model energy savings and generate EPC recommendations. Because both drew from the same technical standards (BREDEM, PAS specifications, Ofgem ECO measure lists), their vocabularies converge on the main energy-efficiency interventions — insulation, glazing, heating, hot water, ventilation, renewables — with only a few divergences (e.g. appliances and storage in TrustMark but not RdSAP, or lighting and secondary heating in RdSAP but less prominent in TrustMark).

Consequently, we combined the lists into the following `rdfs:subClass(es)Of` `building:EnergyEfficiencyProject`:

| Project                                                            | Group            | Coverage                       | Notes                                                                                                                                                |
|--------------------------------------------------------------------------|------------------|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| Improve cavity wall insulation                                           | Insulation       | Both                           | PAS/TM: Cavity Wall Insulation; RdSAP: Cavity wall insulation.                                                                                       |
| Improve solid wall insulation - internal (IWI)                           | Insulation       | Both                           | PAS/TM: Solid Wall Insulation (internal); RdSAP: Solid wall insulation (internal).                                                                   |
| Improve solid wall insulation - external (EWI)                           | Insulation       | Both                           | PAS/TM: Solid Wall Insulation (external); RdSAP: Solid wall insulation (external).                                                                   |
| Improve loft insulation                                                  | Insulation       | Both                           | PAS/TM: Roof/Loft insulation; RdSAP: Loft insulation.                                                                                                |
| Improve room-in-roof insulation                                          | Insulation       | Both                           | PAS/TM: Room-in-roof; RdSAP: Room-in-roof insulation.                                                                                                |
| Improve floor insulation                                                 | Insulation       | Both                           | PAS/TM: Floor insulation; RdSAP: Floor insulation.                                                                                                   |
| Improve park home insulation                                             | Insulation       | TM-primary (RdSAP special)     | PAS/TM: Park Home Insulation; RdSAP: Modelled per conventions, limited/conditional.                                                                  |
| Upgrade windows (double/triple glazing)                                  | Glazing & Doors  | Both                           | PAS/TM: Windows; RdSAP: Glazing improvements.                                                                                                        |
| Upgrade external doors                                                   | Glazing & Doors  | Both (limited in RdSAP)        | PAS/TM: Doors; RdSAP: Door improvements variably represented via U-values/assumptions.                                                               |
| Replace boiler                                                           | Heating          | Both                           | PAS/TM: Boiler; RdSAP: Boiler replacement improvement.                                                                                               |
| Install air source heat pump (ASHP)                                      | Heating          | Both                           | PAS/TM: Other Heating/Microgeneration; RdSAP 10: Heat pumps supported.                                                                               |
| Install ground source heat pump (GSHP)                                   | Heating          | Both                           | PAS/TM: Other Heating/Microgeneration; RdSAP 10: Heat pumps supported.                                                                               |
| Upgrade heating controls (programmer/room stat/TRVs/zoning/compensation) | Heating          | Both                           | PAS/TM: Controls under building services; RdSAP: Heating control improvements.                                                                       |
| Install or upgrade electric storage heating (incl. high heat retention)  | Heating          | Both                           | PAS/TM: Electric Storage Heating; RdSAP: Electric storage heating options.                                                                           |
| Connect to or upgrade district heating (incl. HIU)                       | Heating          | Both                           | PAS/TM: District Heating; RdSAP: Community/district heating options.                                                                                 |
| Upgrade secondary heating (e.g. room heater, gas/electric fire, wood stove) | Heating        | RdSAP-primary (TM other)       | PAS/TM: Other Heating; RdSAP: Secondary heating recognised, limited improvement recommendations.                                                      |
| Insulate hot water cylinder                                              | Hot Water        | Both                           | PAS/TM: Hot water; RdSAP: Cylinder insulation improvement.                                                                                           |
| Upgrade hot water system / controls                                      | Hot Water        | Both                           | PAS/TM: Hot water; RdSAP: Efficient water heating / controls where supported.                                                                        |
| Install mechanical extract ventilation (MEV)                             | Ventilation/IAQ  | TM-primary (RdSAP partial)     | PAS/TM: Ventilation systems; RdSAP 10: Expanded inputs; improvement recommendation may be indirect.                                                  |
| Install mechanical ventilation with heat recovery (MVHR)                 | Ventilation/IAQ  | TM-primary (RdSAP partial)     | PAS/TM: Heat recovery/MVHR; RdSAP 10: Partial/indirect handling.                                                                                     |
| Enhance airtightness (fabric sealing)                                    | Ventilation/IAQ  | TM-primary (RdSAP input)       | PAS/TM: Fabric QA; RdSAP 10: Accepts measured air test, but not typically a standalone recommendation.                                               |
| Install solar photovoltaics (PV)                                         | Renewables       | Both                           | PAS/TM: Micro-Generation; RdSAP: Solar PV improvement.                                                                                               |
| Install solar thermal hot water                                          | Renewables       | Both                           | PAS/TM: Micro-Generation; RdSAP: Solar hot water improvement.                                                                                        |
| Install battery storage                                                  | Renewables       | TM-only                        | PAS/TM: Storage referenced; RdSAP: Generally not directly modelled.                                                                                  |
| Upgrade lighting (low-energy lamps/fixtures)                             | Lighting         | Both                           | PAS/TM: Lighting; RdSAP: Low energy lighting improvement.                                                                                            |
| Replace or service appliances (efficient models)                         | Appliances       | TM-only                        | PAS/TM: Appliance intervention area; RdSAP: Appliances not modelled.                                                                                 |

We add an `rdfs:subClass(es)Of` `ies:EventParticipant`, `building:RenovationProjectTarget` to identify the participation of the target of the renovation project irrespective of whether it is the `building:Structure`, `building:StructureUnit`, `building:BuiltEntity`, or `building:TechnicalSystem`.

Consider for example, the case where we replace the boiler, but do not have any details on the old or the new boiler.  We follow the established IES pattern for associating the `ies:Entity` to the `ies:Event` via its `ies:State` as an `ies:EventParticipant`.:

```turtle
ex:TheWorkDone a building:ReplaceBoiler .    # ies:Event

ex:MyFlat a building:StructureUnit, building:Flat .

ex:MyRecentUpgrade a building:RenovationProjectTarget ;
    ies:isParticipationOf ex:MyFlat ;
    ies:isParticipantIn ex:TheWorkDone .
```

## 4. Tenure

The concept of `building:Tenure` has been expressed as a sub-class of `building:ClassOfStructureUnitState`, meaning that is classifier for the temporal state of a dwelling which is occupied for a particular purpose. Four possible tenure types are specified in the TrustMark data model and they are modelled as instances of `building:Tenure` and `rdfs:subClassOf building:StructureUnitState`. The possible tenure types are:

* `building:OwnerOccupied`,
* `building:PrivateRentalSector`,
* `building:SocialHousing`, and
* `building:OtherTenure`.

## 5. Energy Supplier

The data vocabulary term `ecoSupplierReference` is used for commercial or residential dwellings, but the sample data from the [TrustMark Retrofit Integration repository](https://github.com/trustmark-2005-ltd/TrustMark-Retrofit-Integration) do not contain any example of use for this term. Despite the lack of an example of usage, the class `building:ECOSupplier` was defined for an event participant supplying energy under the ECO scheme  (e.g. `ies:isParticipantIn building:EnergySupply`). An ECO supplier is identified by a `building:ECOSupplierReference`. A new object property was defined to capture the temporal state that defines the function of an event participant in an event, such as in: `building:ECOSupplier building:hasRole building:EnergyCompanyObligation`. This object property has domain `ies:EventParticipant` and range `ies:State`; its general character makes this class naturally suited for the IES-Commons top ontology.

## 6. Property By Risk Grade

The data dictionary has a *PropertyType* field to classify dwellings according to the RdSAP Appendix S1 (Dwelling types), using one instance of `building:StructureUnitType` and one of `building:BuiltForm`.  This classification is declared using the object property `building:hasPropertyType`, which has domain `building:StructureUnitState` and range one of the sub-classes of `building:ClassOfStructureUnitState`. Alternatively, the type of dwelling can be declared using the top-level `ies:isStateOf`.

The meta-class `building:StructureUnitByRiskGrade` is a classifier of `building:StructureUnit` by the risk grade. The five instances of this class provide the values for the *PropertyConstruction* type according to PAS 2023-19 Table B.1, criterion 5. These property construction types are: `building:Conventional`, `building:Traditional `, `building:System-Built`. `building:HighRise`, and `building:Protected`. 

The assessed property construction type is modelled as an instance of the existing class `building:AssessConstructionMethod` and connected to the powertype of `building:StructureUnitState` with the new object property `building:assessedEachStateOf`,  which connects an assessment to a class of states.

## 7. Occupancy

The occupancy of a dwelling is modelled using a set of classes and properties that capture both the state and characteristics of occupancy. The `building:OccupancyState` represents a temporal state of a `building:ResidentialDwelling`, describing whether or not it is occupied by one or more persons, and as such is a sub-class of `building:StructureUnitOrSpaceState`. The number of occupants is specified with the class `building:NumberOfOccupants`, which is a sub-class of `ies:Measure`.  We then apply the qudt pattern for a unitless numeric value, as set out in the fake example below:.

```turtle
ex:MyHome a building:StructureUnit, building:House .

ex:MyHomeOnCensusDay a building:OccupancyState ;
    ies:isStateof ex:MyHome ;
    building:hasNumberOfOccupants [
        a building:NumberOfOccupants ;
        building:hasQuantity [ 
            a qudt:QuantityValue ;
            qudt:numericValue 3 ;
            qudt:unit unit:UNITLESS 
    ]] .
```

To state that a `building:StructureUniteOrSpace` is occupied, we add a status `building:Occupied`.  

## 8.  Value in square meters

We have already provided `building:SurfaceArea` to be used in conjunction with qudt to express "the extent of an exposed building surface". 

## 9. Building services

The retrofit data model includes the concept of building services, which are modelled as a `building:TechnicalSystem` delivering a certain type of service to the dwelling. 

The model provides only one level of taxonomic differentiation between the services, as the data is a list of how many of these systems are present. The following new sub-classes of technical system cover the some of the services: `building:GasSupplySystem`, `building:ElectricitySupplySystem`, `building:VentilationSystem`, and `building:HotWaterSupplySystem`. 

## 10. Ventilation Systems

In the original EPC formulations ventilation was expressed as a state of the building.  This is changed to a `rdfs:subClassOf` `building:TechnicalSystem`.  

The TrustMark data model contains seven instances of ventilation systems, adding to the three systems already present in the ontology. 

## 11.  Out of Scope

Trustmark collects a lot more data than covered here.  Here are the broad categories that were deemed out of scope:

- Defects and their location
- Project Details including Goals
- Project Risk Assessment
- Cost Savings

## 12. Data Examples

RDF serialisation based on the sanitised JSON data from [TrustMark-Retrofit-Integration](https://github.com/trustmark-2005-ltd/TrustMark-Retrofit-Integration). The file `project-hil.json` is based on `ReadmeIntegration-example-hil-standalonelodgement.md` (a standalone Home Improvement Lodgement work), with made-up data replacing the sanitised fields.

Each field in the JSON data is part of the assessment, e.g. `address`, `propertyInformation`, `tenure`, etc.

The sample data comprises two dwellings identified with the IRIs `ex:PROTO_f48d60dd` and `ex:PROTO_931507ab`, located within the same postcode but having different UPRN numbers and constructed in age bands B and D, respectively. For the first dwelling, two TrustMark assessments are recorded, with two different handover dates. For dwelling 2, only one assessment is recorded. 

This sample allows to compare assessment dates and identify the most recent assessed properties, or which dwelling is in need of new retrofit works because it has the oldest assessment entry. 

One of the TrustMark assessments of dwelling 1 is linked to two `building:StructureUnitState`s, one at the beginning of the assessment, and one after retrofit works. The two states are linked to different EPC ratings, and are ordered using a `ies:after` relation, allowing to querying for the current EPC rating, or for which structure unit did not have any retrofit work done --thus potentially flagging it as eligible for e.g. ECO4 scheme.

We proceed to recognize this data as follow:

1.  Create the two dwellings:

- Dwelling 1: `ex:PROTO_f48d60dd`
- Dwelling 2: `ex:PROTO_931507ab`

2.  Recognize the three states:

- Dwelling 1: before `ex:PROTO_ST_965f2752a`, after `ex:PROTO_ST_162ade61`.
- Dwelling 2: `ex:PROTO_ST_184ba9fc`

3.  Create the assessment (event)

- Dwelling 1: before `ex:AS_1160b7cb`, after `ex:AS_60cf6061`
- Dwelling 2: `ex:AS_1265cd4e`

4.  What is being assessed?

While the range of `ies:assessed` is `ies:Resource` (anything) we need to assert that we are assessing the states of the dwellings at a certain time.  Hence:

- Dwelling 1: `ex:AS_1160b7cb` is linked to `ex:PROTO_ST_965f2752a` only, while `ex:AS_60cf6061` is linked to both the before and after states `ex:PROTO_ST_965f2752a`, and `ex:PROTO_ST_162ade61`.

- Dwelling 2: `ex:AS_1265cd4e` is linked to `ex:PROTO_ST_184ba9fc`

5. Create the Project.

`ex:Project1 a building:ReplaceBoiler .`

6. Identify the participating target of the project.

`ex:MSR_10dff924 a building:RenovationProjectTarget ;`

7. Identify who did the work.

We have established the certified TMLicensee (`ies:OrganisationState`).  So we simply have to have the as an `building:TMInstaller` as an `ies:participantIn ex:AS_1160b7cb, ex:Project1 ;` asserting that they both worked on the project **and** the assessment.

7. Create the various EPC certificates.

Three EPC certificates are needed two for dwelling 1 and one for dwelling 2.

EPC_12f3e150 (grade E), EPC_38c9b3ef (grade C), and EPC_b45248ba (grade D)

8. Issue them as part of the assessment

In the snippet below notice how for the old EPC D, we have the created two event participants which is associated with the certificate, it was presumably created through some earlier assessment `ex:AS_1160b7cb` and acts a "reference" for the second assessment.  Whereas, the new one has it's created event participant associate with the assessment which must have followed the project work.

```
ex:EPC_b45248ba a building:UK_DOM_EPC_D ;
    rdfs:label "A specific UK domestic EPC certificate rating before retrofit works." .
    # ies:isPartOf ex:PROTO_ST_965f2752a, ex:AS_1160b7cb .

ex:EPC_b45248ba_Created a ies:Created ;
    ies:isParticipationOf ex:EPC_b45248ba ;
    ies:isParticipantIn ex:AS_1160b7cb .

ex:EPC_b45248ba_Reference a ies:EventParticipant ;
    skos:note "The before reference (D) for the new EPC (C)" ;
    ies:isParticipationOf ex:EPC_b45248ba ;
    ies:isParticipantIn ex:AS_60cf6061 .

ex:EPC_38c9b3ef a building:UK_DOM_EPC_C ;
    rdfs:label "A specific UK domestic EPC certificate rating after retrofit works." .
    # ies:isPartOf ex:PROTO_ST_162ade61, ex:AS_1160b7cb .

ex:EPC_38c9b3ef_Created a ies:Created ;
    ies:isParticipationOf ex:EPC_38c9b3ef ;
    ies:isParticipantIn ex:AS_60cf6061 .
```

## 13. Competency Questions
### CQ14
Identify the kind of tenure of all the properties within a given postal code, e.g. "BA13 3CD".

### CQ15
Identify all the properties that are "OwnerOccupied" in a given postal code, e.g. "BA13 3CD".

### CQ16
Identify all the properties that were built in a particular period of time, e.g. in 1910.

### CQ17
For a particular UPRN, when was the last energy improvement (or retrofit) project performed?
**Variant**
List the property with the oldest TrustMark assessment in a certain area.

### CQ18
List the kind of work (workConducted) that was performed in all the properties within a given postal code.

### CQ19
List the most recent EPC rating of all dwellings within a given postcode, e.g. "BA13 3CD".

### CQ20
List the properties within a given postcode with no record of change in EPC rating as a result of some TrustMark retrofit project.
This query is executed by filtering the properties with two states linked by a `ies:after` relation.
**Variant**
List the properties within a given postal code with no record of energy improvement (or retrofit) project performed.
This query is executed by excluding properties which have a `building:RenovationProjectTarget` declared.