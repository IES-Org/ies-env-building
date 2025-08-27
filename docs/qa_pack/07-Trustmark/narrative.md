# TrustMark retrofit data

## 1. Introduction

TrustMark (2005) Limited is a not-for-profit organisation, operating under a Master Licence Agreement, issued by the Government's Department for Business & Trade. It is the only UK Government-Endorsed Quality Scheme for work carried out in and around the home.

Businesses that are issued a TradeMark licence collect data relating to the property and send them to a Data Warehouse and Retrofit Portal where they are collected for long-term storage and retrieval.

While the TrustMark scheme covers a wide range of renovation works, this conceptualisation focuses on energy efficiency (also known as Retrofit) works to homes and their corresponding measurements. The conceptual model is based on the design patterns specified in the IES top-level ontology, and is integrated to the existing concepts already present in the `ies-building` ontology at the time of writing.

## 2. Personal Data

The TrustMark privacy notice (v1.4) makes the distinction between personal data, which are the data regarding the legal occupier of a house, and data related to the property own and/or occupied when the renovation work was carried out. The name of a person or organisation that has residence in a given `building:Structure` is identified with the class `ies:Name`,  which is a generic representation limited to a given context. This representation can be linked to a `building:Resident`, i.e. the temporal state of a Resposible Actor characterised by having legal domicile in a given `building:Structure`, using the existing property `ies:hasName`. A generic property, `building:hasDomicileIn`, relates the `building:Resident` to its legal domicile in a `building:StructureUnitState`, while a more specific `building:residesIn` sub-property is used to state that a physical person (`ies:PersonState`)  has legal domicile in a `building:ResidentialDwelling`.

The personal data section also includes fields identifying the contractor who carried out the retrofit work, which is modelled with the generic class `building:Installer`, which is an `ies:EventParticipant` where a `ies:ResponsibleActor` has a role in a `building:ConstructionProject`.  The more specific sub-class `building:TMInstaller` is reserved to TrustMark installers only, which have been certified under the TrustMark quality scheme and own a corresponding `building:TMLicence`. The property `building:hasTMLicence` is specifically designed to connect a `building:TMInstaller` to its `building:TMLicence`, while the standard `ies:isIdentifiedBy` top-level property connects the licence to its corresponding `building:TMLicenceNumber`.

## 3. Project and Property details

Many of the fields contained in the TrustMark data model involve references to types of projects, assessments, tests, their stages and characteristics, along with structural information about a building, such as the solid walls, cavity walls, high rise walls, and various others.

A generic class of `building:ConstructionProject` has been created as a sub-class of `ies:Event` to accommodate a small taxonomy of the work types specified in the data model. The top-level class of Event appears to be too generic for general concepts such as *Assigment* and *Project*. It is recommended to create the corresponding sub-classes of `ies:Event` directly in IES-Common and to amend the definition of construction project in `ies:building`. Three sister sub-classes,  `building:Demolition`,  `building:NewBuild`,  and `building:RenovationProject`, are defined to further classify the type of construction project. Note that the demolition and construction of new buildings are not in the scope of TrustMark, but are here defined for completeness. The class of renovation projects has powertype `building:ClassOfRenovationProject`, and uses its sub-class `building:RdSAPWorkType` as a classifier, whose instances are also sub-classes of  `building:RenovationProject`. The data dictionary specifies three instances of work type:  `building:EnergyEfficiencyProject`,  `building:RepairMaintenanceImprovement`,  and `building:OtherProject`. 

Due to the difficulty of (or lack of top-level modelling concepts for) expressing norms and laws in IES, the concept of `building:Tenure` has been expressed as a sub-class of `building:ClassOfStructureUnitState`, meaning that is classifier for the temporal state of a dwelling which is occupied for a particular purpose. Four possible tenure types are specified in the TrustMark data model and they are modelled as instances of `building:Tenure` and `rdfs:subClassOf building:StructureUnitState`. The possible tenure types are:
* `building:OwnerOccupied`,
* `building:PrivateRentalSector`,
* `building:SocialHousing`, and
* `building:OtherTenure`.

A minimal set of normative concepts have been defined in the `building:` name space, which are general enough to be eventually be migrated to the `ies:` top level. The class `building:NormativeRule` represents norms and is modelled as an `ies:State` of actors bound by agreements, laws, or policies. Two sub-classes of normative rule are: `building:Constraint`, which focuses on legal constraints governing the behaviour of individuals or organisations, and `building:Obligation`, which is a legal bond by which one or more parties are bound to act or refrain from acting. This framework allows to finally define:

* The sub-class of obligation, `building:EnergyCompanyObligation` (ECO), which  is a government energy efficiency scheme in Great Britain designed to tackle fuel poverty and help reduce carbon emissions.
* The sub-class of Constraint, `building:PlanningConstraint`, covering the constraints imposed by the local planning authority or a building control body. The data model requires this field only to be populated with a Yes/No value.

The data vocabulary term `ecoSupplierReference` is used for commercial or residential dwellings, but the sample data from the [TrustMark Retrofit Integration repository](https://github.com/trustmark-2005-ltd/TrustMark-Retrofit-Integration) do not contain any example of use for this term. Despite the lack of an example of usage, the class `building:ECOSupplier` was defined for an event participant supplying energy under the ECO scheme  (e.g. `ies:isParticipantIn building:EnergySupply`). An ECO supplier is identified by a `building:ECOSupplierReference`. A new object property was defined to capture the temporal state that defines the function of an event participant in an event, such as in: `building:ECOSupplier building:hasRole building:EnergyCompanyObligation`. This object property has domain `ies:EventParticipant` and range `ies:State`; its general character makes this class naturally suited for the IES-Commons top ontology.

The data dictionary has a *PropertyType* field to classify dwellings according to the RdSAP Appendix S1 (Dwelling types), using one instance of `building:StructureUnitType` and one of `building:BuiltForm`.  This classification is declared using the object property `building:hasPropertyType`, which has domain `building:StructureUnitState` and range one of the sub-classes of `building:ClassOfStructureUnitState`. Alternatively, the type of dwelling can be declared using the top-level `ies:isStateOf`.

The meta-class `building:StructureUnitByRiskGrade` is a classifier of `building:StructureUnit` by the risk grade. The five instances of this class provide the values for the *PropertyConstruction* type according to PAS 2023-19 Table B.1, criterion 5. These property construction types are: `building:Conventional`, `building:Traditional `, `building:System-Built`. `building:HighRise`, and `building:Protected`. The construction type is linked to one or more instances of `building:WallConstruction` via the new object property `building:hasBuiltPart`, which is a `ies:relationship` connecting the state of a built entity to a classifier of a built entity.

The assessed property construction type is modelled as an instance of the existing class `building:AssessConstructionMethod` and connected to the powertype of `building:StructureUnitState` with the new object property `building:assessedEachStateOf`,  which connects an assessment to a class of states.

The occupancy of a dwelling is modelled using a set of classes and properties that capture both the state and characteristics of occupancy. The `building:OccupancyState` represents a temporal state of a `building:ResidentialDwelling`, describing whether or not it is occupied by one or more persons, and as such is a sub-class of `building:StructureUnitOrSpaceState`. A specific sub-class of `building:OccupancyState` is the `building:TypicalOccupancy`, which qualitatively states if a dwelling is typically occupied. The number of occupants in a `building:ResidentialDwelling` is specified with the class `building:NumberOfOccupants`, which is a sub-class of both `ies:MeasureValue` and `building:OccupancyState`, allowing it to be used as a quantitative state. The state of a residential dwelling is stated with the object property `building:hasOccupancyState`, which is a sub-property of `ies:hasState` with domain: `building:ResidentialDwelling` and range: `building:OccupancyState`.

## 4. Measure categories and types

Three new sub-classes of `building:EnergyPerformanceAssessment` are created which identify the Standard Assessment Procedure, `building:SAP`, the Reduced Data SAP, `building:RdSAP`, and assessments carried out following the TrustMark procedure,  `building:TrustMarkAssessment`. The instances of these classes are used when modelling the data representing the record of a particular assessment. These instances can be linked to the measurement values and data recorded using the top-level `ies:documentedBy` property.

The Data Dictionary specifies a “Measure Category” and a “Measure Type” field, which are meant to record the *parts* or the *equipment* of the structure that are targeted by the work, with measure types being more specific than measure categories. For example, “Park home insulation” is a measure category value, whereas “Park home insulation - floor” is a measure type value.  The following table shows an example of instances of work type, measure category, and measure type for the "Assessment" category:

| Work Type                         | Measure Category | Measure Type                        |
| :-------------------------------- | :--------------- | :---------------------------------- |
| Energy Efficiency                 | Assessment       | Aerial & Satellite Installations    |
| Energy Efficiency                 | Assessment       | Retrofit                            |
| Repair, Maintenance & Improvement | Assessment       | Spray Foam Assessment               |
| Repair, Maintenance & Improvement | Assessment       | Damp and Timber Survey              |
| Repair, Maintenance & Improvement | Assessment       | Independent Surveillance Assessment |
| Repair, Maintenance & Improvement | Assessment       | Conservatory Roof Replacement       |

The *Measure Category* field in the data dictionary is expressed with instances of the dedicated class `building:ClassOfRenovationProjectMeasure`, which is a classifier (or powertype) of `building:RenovationProjectMeasure`, which covers measures taken during renovation projects, e.g. a TrustMark retrofit work. The object property `building:hasMeasureCategory` connects the domain `building:RdSAPWorkType` to its range `building:ClassOfRenovationProjectMeasure`, which contains instances covering all entries in the data vocabulary.

The *Measure Type* field can refer to `building:Space` (e.g. Bathroom), `building:TechnicalSystem` (e.g. Air Source Heat Pump), or `building:EnergyPerformanceAssessment` (e.g. Spray Foam Assessment). Because of the broad range of types covered, the object property `building:hasMeasureType` only specifies its domain `building:RdSAPWorkType`, leaving the range open. The data vocabulary lists 193 measure types, which are not included in the current version of the ontology.

The work type of a particular instance of a TrustMark assessment is stated using the object property `building:hasWorkType`, which connects an instance of `building:RdSAPWorkType` to one of the three classifiers of `building:RenovationProject`.

The `building:ValueInSquareMetres` is a unit of measure specified in the data model and it is defined as a sub-class of `ies:StandardMeasureValue`.

## 5. Building services

The retrofit data model includes the concept of building services, which are modelled as a `building:TechnicalSystem` delivering a certain type of service to the dwelling. The model provides only one level of taxonomic differentiation between the services, as the data is a list of how many of these systems are present. The following new sub-classes of technical system cover the some of the services: `building:BuildingServicesGas`, `building:BuildingServicesElectricity`, `building:BuildingServicesVentilation`, and `building:BuildingServicesHotWater`. Two additional services are specified as `skos:altLabel` of existing classes. "Building Services Heating" is classified as an alternative label of `building:HeatingSystem`, while  "Building Services Heating Controls" is an alternative label of `building:HeatingControlSystem`. The class of `building:BuildingServicesVentilation` replaces the "StructureUnit by Ventilation class, formerly called `building:VentilationClass` and placed as a sub-class of `building:ClassOfStructureUnitState`.

## 6. Ventilation Systems

The *type of ventilation* field is specified using the existing `building:BuildingServicesVentilation` class. The TrustMark data model contains seven instances of ventilation systems, adding to the three systems already present in the ontology. The additional systems are modelled following the same design pattern, i.e. each system is an instance of `building:BuildingServicesVentilation` and a class of `building:StructureUnitState`. The data model also specifies the correct abbreviation to use for each system, which is specified using the `skos:altLabel` predicate. The data model contains a field to qualitatively assert whether the ventilation provided in a building is acceptable or not. This information is modelled with the class `building:ExistingVentilationProvided`, which is a `building:StructureUnitState`.

## 7. Defects type and location

The concept of structural defects is modelled as a temporal state of a building element using the class `building:Defect`, which is a sub-class of `building:BuiltEntityState`. The classification of various types of defects is modelled using the powertype pattern, by defining a `building:DefectType` class which is a sub-class of `building:ClassOfBuiltEntityState`, and then creating the corresponding instances for the defect types listed in the data model:

- `building:CracksPointingDefects`

- `building:StructuralDefect`

- `building:Leaks`

- `building:Condensation`

- `building:MouldGrowth`

- `building:RubbleinCavity`

- `building:RisingDamp`

- `building:WetRotDryRot`

- `building:OtherDescribe`

The location of a defect is represented by `building:DefectLocation` as a sub-class of `ies:Location` and is connected to the defect itself via the object property `building:hasDefectLocation`. The type of a particular instance of a defect is declared with the `building:hasDefectType` relation.

> We  may want to relate defects to the affected building element using the object property `ies:isStateOf`.

## 8. Savings and Ratings

The Data Dictionary and the retrofit model include various rows and fields for recording an array of specific measures, such as carbon cost effectiveness, potential energy rating, annual CO2 savings, and so on. In IES, those seem best modelled as subclasses of ies:Measure; a dedicated ontology work will need to assess whether some special unit of measure has to be added for representing those measures.

The ratings of technical systems have been modelled by defining the meta-class `building:ClassOfTechnicalSystemState` as a sub-class of an `ies:ClassOfState`. This meta-class is a classifier and powertype of `building:TechnicalSystemState`. Particular ratings of technical systems are those of ventilation systems, which are expressed with the classes `building:PreRetrofitPulseAirTightnessTestRating` and `building:PreRetrofitBlowerDoorAirTightnessTestRating`.

When the results of a retrofit assessment are submitted, an *Assessment Reference* is generated on the  TrustMark Retrofit data platform. These results are collectively grouped as sub-classes of a `building:EnergyPerformanceAssessmentResult` and include sub-classes like `building:SuitableBackgroundVentilationPresent` and `building:AppraisalOfHeritage`.

The data collected with the various assessments is used to calculate an estimate of annual fuel use, fuel
costs, and carbon dioxide emissions using a recognized domestic energy model such as the SAP, RdSAP, or PHPP. These fields are submitted as measured values of `building:ImprovementOptionEvaluation` , which is modelled as an `ies:EventParticipant`  of an evaluation and is a sister class of `building:EnergyPerformanceAssessmentResult` . The evaluated improvement options listed in the TrustMark data model are defined as sub-classes of `building:ImprovementOptionEvaluation` and are: 

* `building:AnnualFuelCostSaving`
* `building:AnnualCO2Saving`
* `building:SAPSavings`
* `building:PotentialEnergyRating`
* `building:CarbonCostEffectiveness`

The retrofit data model includes a dedicated table for the intended outcomes of a retrofit; the rows include, for example, “reduction of energy costs” and “reduction of emissions”. These fields are modelled using the top-level concept of *Goal*, which is temporarily defined in this ontology. The intended outcomes of a `building:RenovationProject`  are modelled with the class `building:IntendedOutcome`, which is a sub-class of `ies:Goal`. The intended outcomes are defined in the PAS 2035:2019 and cover the sub-classes:

* `building:ReductionEnergyUse`
* `building:ReductionInEnergyCosts`
* `building:ReductionsInEmmisions`
* `building:ImprovementsInInternalComfort`
* `building:ImprovementsOfIaq`
* `building:EliminationDampCondensationMould`
* `building:ReduceRiskOverheating`
* `building:ImprovementsInEnergyRating`
* `building:MeetPerformanceStandard`
* `building:ImprovementsInUsefulnessAndSustainability`
* `building:ProtectBuildingAgainstDecay`
* `building:ResistanceFloodAndWaterPenetration`
* `building:ProtectionArchitecturalHeritage`
* `building:IntegrationEemsAndOtherImprovements`

## 9. Risk Assessment

The retrofit data model includes rows for recording various types of risk related to retrofit works, such as “declared project risk” and “highest risk combination”.  The concept of risk associated with a project go beyond the domain of buildings, therefore it is recommended to model those concepts in a domain extension dealing with systems in general. As a workaround, the class of `ies:RiskAssessment` (a `ies:Assessment`) and `ies:RiskAssessmentResult` (a `ies:EventParticipant`) are defined in the `ies-common` name space. The latter class is used to classify the risk elements evaluated by the retrofit coordinator: `building:RiskPropertyConstructionBuiltForm`, `building:DeclaredProjectRisk`, `building:CalculatedProjectRisk`, and `building:InstallerQualityAssuranceClaimed`.

## 10. Additions to IES-Common

The following top-level concepts have been defined in `ies-building` using the `building:` name space but they will be migrated to a future version of the `ies-common` ontology.

```turtle
ies:Measure a rdfs:Class ;
    ies:powertype ies:ClassOfMeasure .

ies:ClassOfMeasure a rdfs:Class ;
    rdfs:label "Class Of Measure"@en-gb ;
    rdfs:comment "The powertype of `ies:Measure`." ;
    skos:note "A Measure Category in TrustMark " ;
    rdfs:subClassOf ies:ClassOfClassOfElement .

ies:Goal a rdfs:Class ;
    rdfs:label "Goal"@en-gb ;
    rdfs:comment "A temporal `ies:State` of an `ies:Event` representing a desired or intended future state of an element, which may or may not ever be realized." ;
    rdfs:subClassOf ies:State .

ies:RiskAssessment a rdfs:Class ;
    rdfs:label "Risk Assessment"@en ;
    rdfs:comment "An Assessment Event in which an Actor evaluates the likelihood and potential impact of possible future events or states. A Risk Assessment may consider scenarios that have not occurred, and may not occur in the future." ;
    rdfs:subClassOf ies:Assessment .

ies:RiskAssessmentResult a rdfs:Class ;
    rdfs:label "Risk Assessment Result"@en ;
    rdfs:comment "An `ies:EventParticipant` which is the result of a `ies:RiskAssessment`." ;
    rdfs:subClassOf ies:EventParticipant .

building:NormativeRule a rdfs:Class ;
    rdfs:label "Normative Rule"@en-gb ;
    rdfs:comment "Normative rules (aka Norms) are shared expectations or rules within a community realised through agreements, laws, or policies. Norms are modelled as an `ies:State` of actors bound to these agreements." ;
    skos:seeAlso <https://en.wikipedia.org/wiki/Normativity> ;
    rdfs:subClassOf ies:State .

building:Constraint a rdfs:Class ;
    rdfs:label "Constraint"@en-gb ;
    rdfs:comment "Legal constraints are `building:NormativeRule` and regulations established by law that govern the behavior of individuals and organizations." ;
    rdfs:subClassOf building:NormativeRule .

building:Obligation a rdfs:Class ;
    rdfs:label "Obligation"@en-gb ;
    rdfs:comment "An obligation is a legal bond by which one or more parties are bound to act or refrain from acting." ;
    skos:seeAlso <https://en.wikipedia.org/wiki/Law_of_obligations> ;
    rdfs:subClassOf building:NormativeRule .

building:hasRole a owl:ObjectProperty ;
    rdfs:label "has Role"@en-gb ;
    rdfs:domain ies:EventParticipant ;
    rdfs:range ies:State ;
    rdfs:comment "The role of an `ies:EventParticipant` is a temporal state that defines the function of that participant in an event." ;
    rdfs:subPropertyOf ies:isStateOf .
```

## Temp: stuff to describe

Some of these IRIs are instances of a meta-class and do not need to be individually commented. Check where the other elements fit in the above narrative.

```turtle
building:ExposureZone rdfs:subClassOf building:Space .
building:CombustionVentilationAcceptable rdfs:subClassOf building:AssessHeatingSystem .
building:DestructiveTestsConducted rdfs:subClassOf ies:Assessment .
building:RRN rdfs:subClassOf ies:Identifier .
building:MonitoringMethod rdfs:subClassOf ies:Event .

building:Appliance
building:Assessment
building:Boiler
building:BuildingServices
building:CavityWallInsulation
building:CentralHeating
building:CentralisedMechanicalExtractVentilation
building:ContinuousMechanicalExtractVentilation
building:DistrictHeatingSystem
building:DoorsAndWindows
building:ESH
building:HeatRecovery
building:HotWater
building:Improvement
building:Insulation
building:IntermittentExtractVentilation
building:isDefectOf
building:Lighting
building:Maintenance
building:MechanicalExtractVentillation
building:MechanicalVentilationHeatRecovery
building:Micro-Generation
building:Other
building:OtherHeating
building:OtherInsulation
building:ParkHome
building:ParkHomeInsulation
building:PassiveStackVentillation
building:PestControl
building:PositiveInputVentilation
building:RdSAPTransaction
building:Repair
building:Retrofit
building:SolidWallInsulation
building:Storage
```



## Data Examples

RDF serialisation based on the sanitised JSON data from [TrustMark-Retrofit-Integration](https://github.com/trustmark-2005-ltd/TrustMark-Retrofit-Integration). The file `project-hil.json` is based on `ReadmeIntegration-example-hil-standalonelodgement.md` (a standalone Home Improvement Lodgement work), with made-up data replacing the sanitised fields.

Each field in the JSON data is part of the assessment, e.g. `address`, `propertyInformation`, `tenure`, etc.

The sample data comprises two dwellings identified with the IRIs `ex:PROTO_f48d60dd` and `ex:PROTO_931507ab`, located within the same postcode but having different UPRN numbers and constructed in age bands B and D, respectively. For the first dwelling, two TrustMark assessments are recorded, with two different handover dates. For dwelling 2, only one assessment is recorded with a handover date older than the most recent handover date of dwelling 1, but newer that its oldest one. This sample allows to compare assessment dates and identify the most recent assessed properties, or which dwelling is in need of new retrofit works because it has the oldest assessment entry.

## Competency Questions
### CQ6
Identify the kind of tenure of all the properties within a given postal code, e.g. "BA13 3CD".

### CQ7
Identify all the properties that are "OwnerOccupied" in a given postal code, e.g. "BA13 3CD".

### CQ8
Identify all the properties that were built in a particular period of time, e.g. in 1910.

### CQ9
For a particular UPRN, when was the last energy improvement (or retrofit) project performed?
**Variant 1**
List the property with the oldest TrustMark assessment in a certain area.
**Variant 2**
List the properties within a given postal code with no record of energy improvement (or retrofit) project performed.

### CQ10
List the kind of work (workConducted) that was performed in all the properties within a given postal code.



