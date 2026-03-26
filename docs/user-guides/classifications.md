# Classifications

## Table of Contents


- [building:BiofuelFlow](#buildingbiofuelflow)


  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)


- [building:CoalFlow](#buildingcoalflow)


  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)


- [building:ElectricityFlow](#buildingelectricityflow)


  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)


- [building:EnergyCarrierFlow](#buildingenergycarrierflow)


  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)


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


- [building:WoodFlow](#buildingwoodflow)


  - [building:ClassOfEnergyCarrierFlow](#buildingclassofenergycarrierflow)


- [ies:Organisation](#iesorganisation)


  - [ies:ClassOfOrganisation](#iesclassoforganisation)


- [ies:PersonState](#iespersonstate)


  - [env:ClassOfPersonStateByAge](#envclassofpersonstatebyage)


- [ies:ResponsibleActorState](#iesresponsibleactorstate)


  - [ies:ClassOfResponsibleActorState](#iesclassofresponsibleactorstate)


- [None](#none)


  - [building:SAPRatingValue](#buildingsapratingvalue)


  - [building:UkDomesticEnergyPerformanceBand](#buildingukdomesticenergyperformanceband)



## Introduction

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

We further, place all of these classification instances into their own file `ies-env-building-classification.ttl`.  This allows teams to replace the built-in classifiers with their own values.

## Built In Classifiers

We have included a number of useful classifiers.  These classifiers were built from two major sources: Ordnance Survey National Geographic Data (NGD - buildings theme) and the UK Reduced Data SAP for Energy Performance Certificates and extended where appropriate by PAS 2023 which mandates full SAP in retrofit projects.

The NGD classifiers generally applies at the level of `building:Site` and `building:Building` as they are usually sourced from satellite imaging and analysis, while the balance are applicable to `building:BuildingUnit`, `building:Envelope`, or envelope components like `building:Walling`, `building:Roofing`, etc.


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


- building:WindGeneratedElectricityFlow

- building:HydroElectricityFlow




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

- building:NuclearElectricityFlow

- building:FossilElectricityFlow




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

- building:GeothermalElectricityFlow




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




## building:WoodFlow



**label:** Wood Flow

**comment:** A `building:RenewableEnergyCarrierFlow` that consists of wood, that is, the strengthening and nutrient-conducting tissues of trees, lianas, and shrubs



### building:ClassOfEnergyCarrierFlow


**label:** Class Of Energy Carrier Flow

**comment:** The powertype of `building:EnergyCarrierFlow`


We provide the following built-in values:


- building:WoodLogsFlow

- building:WoodChipsFlow

- building:WoodPelletsFlow




## ies:Organisation



**label:** Organisation

**comment:** A ResponsibleActor that is a group of people formed for one or more of purposes – e.g. government organisations, educational organisations, terrorists organisations, religious organisations, etc.



### ies:ClassOfOrganisation


**label:** Class Of Organisation

**comment:** The set of all subclasses of `ies:Organisation`.


We provide the following built-in values:


- env:Family




## ies:PersonState



**label:** Person State

**comment:** A temporal state of a Person



### env:ClassOfPersonStateByAge


**label:** Class Of Person State By Age

**comment:** A class of person states that groups person states according to their age


We provide the following built-in values:


- env:Adult

- env:Child




## ies:ResponsibleActorState



**label:** Responsible Actor State

**comment:** A temporal state of a ResponsibleActor

Note:  this is the superclass of ResponsibleActor (the whole life person or organisation) because the whole-life state is just a special case of a ResponsibleActorState. This pattern is true for all states. 



### ies:ClassOfResponsibleActorState


**label:** Class Of Responsible Actor State

**comment:** A ClassOfState that is the powertype of ResponsibleActorState 


We provide the following built-in values:


- env:Member




## None



**label:** None

**comment:** None



### building:SAPRatingValue


**label:** SAP Rating Value

**comment:** A `env:QuantityValue` that is the result of the SAP Rating Calculation


We provide the following built-in values:


- _:na132992bd81a44a9975e66ab41e97d88b2

- _:na132992bd81a44a9975e66ab41e97d88b3

- _:na132992bd81a44a9975e66ab41e97d88b5

- _:na132992bd81a44a9975e66ab41e97d88b6

- _:na132992bd81a44a9975e66ab41e97d88b8

- _:na132992bd81a44a9975e66ab41e97d88b9

- _:na132992bd81a44a9975e66ab41e97d88b11

- _:na132992bd81a44a9975e66ab41e97d88b12

- _:na132992bd81a44a9975e66ab41e97d88b14

- _:na132992bd81a44a9975e66ab41e97d88b15

- _:na132992bd81a44a9975e66ab41e97d88b17

- _:na132992bd81a44a9975e66ab41e97d88b18

- _:na132992bd81a44a9975e66ab41e97d88b20

- _:na132992bd81a44a9975e66ab41e97d88b21



### building:UkDomesticEnergyPerformanceBand


**label:** A `building:EnergyPerformanceBand

**comment:** A `building:EnergyPerformanceBand` according to UK Domestic SAP.  Note that values tested are rounded before being tested against the band.


We provide the following built-in values:


- building:UKDomesticEPC_G

- building:UKDomesticEPC_F

- building:UKDomesticEPC_E

- building:UKDomesticEPC_A

- building:UKDomesticEPC_B

- building:UKDomesticEPC_C

- building:UKDomesticEPC_D



