# TrustMark retrofit data

## 1. Introduction

TrustMark (2005) Limited is a not-for-profit organisation, operating under a Master Licence Agreement, issued by the Government's Department for Business & Trade. It is the only UK Government-Endorsed Quality Scheme for work carried out in and around the home.

Businesses that are issued a TradeMark licence collect data relating to the property and send them to a Data Warehouse and Retrofit Portal where they are collected for long-term storage and retrieval.

While the TrustMark scheme covers a wide range of renovation works, this conceptualisation focuses on energy efficiency (also known as Retrofit) works to homes and their corresponding measurements. The conceptual model is based on the design patterns specified in the IES top-level ontology, and is integrated to the existing concepts already present in the `ies-building` ontology at the time of writing.

## 2. Personal Data

The TrustMark privacy notice (v1.4) makes the distinction between personal data, which are the data regarding the legal occupier of a house, and data related to the property own and/or occupied when the renovation work was carried out. The name of a person or organisation that has residence in a given `building:Structure` is modelled with the class `building:ResidentName`, while its subclass `building:ResidentPersonName` is used specifically when the resident is a person. Both classes are classified under `ies:Name`, which is a generic representation limited to a given context. These representations can be linked to a `building:Resident`, i.e. the temporal state of a Resposible Actor characterised by having legal domicile in a given `building:Structure`, using the existing property `ies:hasName`. A generic property, `building:isLocatedIn`, relates the `building:Resident` to a `building:StructureUnitState`, while a more specific `building:residesIn` sub-property is used to state that a physical person (`ies:PersonState`)  has legal domicile in a `building:ResidentialDwelling`.

The personal data section also includes fields identifying the contractor who carried out the retrofit work, which is modelled with the generic class `building:Installer`, which is an `ies:EventParticipant` where a `ies:ResponsibleActor` has a role in a `building:ConstructionProject`.  The more specific subclass `building:TMInstaller` is reserved to TrustMark installers only, which have been certified under the TrustMark quality scheme and own a corresponding `building:TMLicence`. The property `building:hasTMLicense` is specifically designed to connect a `building:TMInstaller` to its `building:TMLicence`, while the standard `ies:isIdentifiedBy` top-level property connects the licence to its corresponding `building:TMLicenceNumber`.

## 3. Project and Property details

Many of the fields contained in the TrustMark data model involve references to types of projects, assessments, tests, their stages and characteristics, along with various details about the dwelling. A generic class of `building:ConstructionProject` has been created as a subclass of `ies:Event` to accommodate a small taxonomy of the work types specified in the data model. The top-level class of Event appears to be too generic for general concepts such as *Assigment* and *Project*. It is recommended to create the corresponding sub-classes of `ies:Event` directly in IES-Common and to amend the definition of construction project in `ies:building`. Three sister sub-classes,  `building:Demolition`,  `building:NewBuild`,  and `building:RenovationProject`, are defined to further classify the type of construction project. Note that the demolition and construction of new buildings are not in the scope of TrustMark, but are here defined for completeness. The class of renovation projects uses the powertype `building:RdSAPWorkType` as a classifier, with the instances of the powertype class being sub-classes of  `building:RenovationProject`. The data dictionary specifies three instances of work type:  `building:EnergyEfficiencyProject`,  `building:RepairMaintenanceImprovement`,  and `building:OtherProject`. 

Due to the difficulty of (or lack of top-level modelling concepts for) expressing norms and laws in IES, the concept of `building:Tenure` has been expressed as a subclass of `building:StructureUnitOrSpaceState` to reflect the temporal state during which a property is occupied for a particular purpose.

> Shall we use a ClassOfTenure as the powertype? In this case the instances will be:
>
> * Owner Occupied
> * Private Rental Sector
> * Social Housing
> * Other

The commercial or residential dwellings are characterised by attributes such as:

* `building:EnergySupplier`, which is an event participant (`ies:isParticipantIn`) in a `building:EnergySupply`;
* `building:PlanningConstraints`. The data model requires this field only to be populated with a Yes/No value. In the ontology, this class is modelled as a sub-class of `ies:Rights`, which is a very general asset covering the legal rights to something. More specific classes covering Laws and Regulations should be specified in the IES-Commons top ontology.

The data dictionary has a *PropertyType* field to classify dwellings according to the RdSAP Appendix S, using one instance of `building:StructureUnitType` and one of `building:BuiltForm`. The new meta-class `building:StructureUnitByWall` is a classifier of `building:StructureUnit` by the type of wall. The five instances of this class provide the values for the *PropertyConstruction* type according to PAS 2023-19 Table B.1, criterion 5. The property construction types by wall are: `building:Conventional`, `building:Traditional `, `building:System-built`. `building:HighRise`, and `building:Protected`.

> Check the use of `crossingOf` in the instances.

## 4. Measure categories and types

Three new sub-classes of `building:EnergyPerformanceAssessment`  are created to identify the Standard Assessment Procedure, `building:SAP`, and the Reduced Data SAP, `building:RdSAP`, and assessments carried out following the TrustMark procedure,  `building:TrustMarkAssessment`. The instances of these classes are used when modelling the data and represent the record of a particular assessment. These instances can be linked to the measurement values and data recorded using the top-level `ies:documentedBy` property.

> Shall we use a specialised property (e.g. `hasWorkType`) instead of `ies:documentedBy`?

The Data Dictionary specifies a “Measure Category” and a “Measure Type” field, which are meant to record the *parts* or the *equipment* of the structure that are targeted by the work, with measure types being more specific than measure categories. For example, “Park home insulation” is a measure category value, whereas “Park home insulation - floor” is a measure type value.  The following table shows an example of instances of work type, measure category, and measure type for the "Assessment" category:

| Work Type                         | Measure Category | Measure Type                        |
| :-------------------------------- | :--------------- | :---------------------------------- |
| Energy Efficiency                 | Assessment       | Aerial & Satellite Installations    |
| Energy Efficiency                 | Assessment       | Retrofit                            |
| Repair, Maintenance & Improvement | Assessment       | Spray Foam Assessment               |
| Repair, Maintenance & Improvement | Assessment       | Damp and Timber Survey              |
| Repair, Maintenance & Improvement | Assessment       | Independent Surveillance Assessment |
| Repair, Maintenance & Improvement | Assessment       | Conservatory Roof Replacement       |

The *Measure Category* field in the data dictionary is expressed with instances of the dedicated class `building:ClassOfMeasureCategory`, which is a classifier (or powertype) of `building:RenovationProjectMeasure`, which covers measures taken during renovation projects, e.g. a TrustMark retrofit work. Conversely, the *Measure Type* field can refer to `building:BuiltEntity` (e.g. Bathroom), `building:TechnicalSystem` (e.g. Air Source Heat Pump), or `building:EnergyPerformanceAssessment` (e.g. Spray Foam Assessment). The data vocabulary lists 193 measure types, which are not included in the current version of the ontology.

The object properties `building:hasMeasureCategory` and `building:hasMeasureType` have the same domain `building:RdSAPWorkType` and they are used to model the data by connecting instances of work type with instances of `building:RenovationProjectMeasure`,  `building:BuiltEntity`, `building:TechnicalSystem`, or `building:EnergyPerformanceAssessment `.

The `building:ValueInSquareMetres` is a unit of measure specified in the data model and it is defined as a sub-class of `ies:StandardMeasureValue`.

## 5. Building services

The retrofit data model includes the concept of building services, which are modelled as a `building:TechnicalSystem` delivering a certain type of service to the dwelling. The model provides only one level of taxonomic differentiation between the services, as the data is a list of how many of these systems are present. The following new sub-classes of technical system cover the some of the services: `building:BuildingServicesGas`, `building:BuildingServicesElectricity`, `building:BuildingServicesVentilation`, and `building:BuildingServicesHotWater`. Two additional services are specified as `skos:altLabel` of existing classes. "Building Services Heating" is classified as an alternative label of `building:HeatingSystem`, while  "Building Services Heating Controls" is an alternative label of `building:HeatingControlSystem`.



## N. Data Examples

RDF serialisation based on the sanitised JSON data from [TrustMark-Retrofit-Integration](https://github.com/trustmark-2005-ltd/TrustMark-Retrofit-Integration).
