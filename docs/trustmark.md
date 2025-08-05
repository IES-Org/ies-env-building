# TrustMark retrofit data

## 1. Introduction

TrustMark (2005) Limited is a not-for-profit organisation, operating under a Master Licence Agreement, issued by the Government's Department for Business & Trade. It is the only UK Government-Endorsed Quality Scheme for work carried out in and around the home.

Businesses that are issued a TradeMark licence collect data relating to the property and send them to a Data Warehouse and Retrofit Portal where they are collected for long-term storage and retrieval.

While the TrustMark scheme covers a wide range of renovation works, this conceptualisation focuses on energy efficiency (also known as Retrofit) works to homes and their corresponding measurements. The conceptual model is based on the design patterns specified in the IES top-level ontology, and is integrated to the existing concepts already present in the `ies-building` ontology at the time of writing.

## 2. Personal Data

The TrustMark privacy notice (v1.4) makes the distinction between personal data, which are the data regarding the legal occupier of a house, and data related to the property own and/or occupied when the renovation work was carried out. The name of a person or organisation that has residence in a given `building:Structure` is modelled with the class `building:ResidentName`, while its subclass `building:ResidentPersonName` is used specifically when the resident is a person. Both classes are classified under `ies:Name`, which is a generic representation limited to a given context. These representations can be linked to a `building:Resident`, i.e. the temporal state of a Resposible Actor characterised by having legal domicile in a given `building:Structure`, using the existing property `ies:hasName`. A generic property, `building:isLocatedIn`, relates the `building:Resident` to a `building:StructureUnitState`, while a more specific `building:residesIn` sub-property is used to state that a physical person (`ies:PersonState`)  has legal domicile in a `building:ResidentialDwelling`.

The personal data section also includes fields identifying the contractor who carried out the retrofit work, which is modelled with the generic class `building:Installer`, defined as an `ies:EventParticipant`, which is a State where a `ies:ResponsibleActor` installs e.g. a `building:TechnicalSystem`. The more specific subclass `building:TMInstaller` is reserved to TrustMark installers only, which have been certified under the TrustMark quality scheme and are identified by a corresponding `building:TMLicence`. The property `building:hasTMLicense` is specifically designed to connect a `building:TMInstaller` to its `building:TMLicence`, while the standard `ies:isIdentifiedBy` connects it to its corresponding `building:TMLicenceNumber`.

## 3. Taxonomy of Retrofit Works

The TrustMark data model lists various instances of retrofit works, ventilation systems, etc. that form the basis for a compact taxonomy. The s

Due to the difficulty of (or lack of top-level modelling concepts for) expressing norms and laws in IES, the concept of `building:Tenure` has been expressed as a subclass of `building:StructureUnitOrSpaceState` to reflect the temporal state during which a property is occupied for a particular purpose.



## N. Data Examples

RDF serialisation based on the sanitised JSON data from [TrustMark-Retrofit-Integration](https://github.com/trustmark-2005-ltd/TrustMark-Retrofit-Integration).
