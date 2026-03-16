# Events

In IES events play an important role in bringing various participants together.  Here we list some of those that are pertinent to the building domain.

---

## Table of Contents

- [Construction Projects](#construction-projects)
- [Energy Performance Assessment](#energy-performance-assessment)
- [Operation of Heating Systems](#operation-of-heating-systems)

---

## Construction Projects

`ies-env-building` provides a number of construction and improvement projects [^1] which are based on `ies:Event`.  The taxonomy of these are shown below:

- building:ConstructionProject
  - building:NewBuild
  - building:Demolition
  - building:RenovationProject
    - building:EnergyEfficiencyProject
      - building:ImproveCavityWallInsulation
      - building:ImproveSolidWallInsulationInternal
      - building:ImproveSolidWallInsulationExternal
      - building:ImproveLoftInsulation
      - building:ImproveRoomInRoofInsulation
      - building:ImproveFloorInsulation
      - building:ImproveParkHomeInsulation
      - building:UpgradeWindowsDoubleOrTripleGlazing
      - building:UpgradeExternalDoors
      - building:ReplaceBoiler
      - building:InstallAirSourceHeatPump
      - building:InstallGroundSourceHeatPump
      - building:UpgradeHeatingControls
      - building:InstallOrUpgradeElectricStorageHeating
      - building:ConnectToOrUpgradeDistrictHeatingIncluding
      - building:UpgradeSecondaryHeating
      - building:InsulateHotWaterCylinder
      - building:UpgradeHotWaterSystemOrControls
      - building:InstallMechanicalExtractVentilation
      - building:InstallMechanicalVentilationWithHeatRecovery
      - building:EnhanceAirtightness
      - building:InstallSolarPhotovoltaics
      - building:InstallSolarThermalHotWater
      - building:InstallBatteryStorage
      - building:UpgradeLightingLowEnergy
      - building:ReplaceOrServiceAppliancesEfficientModels
    - building:RepairMaintenanceImprovement
    - building:OtherProject

Consider the example where we have a DIY project to replace a gas boiler with an electric boiler.  The turtle for that is set out below:

```turtle
{% include-markdown "../examples/illustration13.ttl" %}
```

Notice how MyNewBoiler is the successor to MyOldBoiler and the states of MyMaisonette are matched with that as shown in the diagram below:

![Illustration 13](../diagrams/rendered/illustration13_diagram.png)

## Energy Performance Assessment

IES provides `ies:Assessment` which is "An Event where an actor makes a subjective judgement against a thing.".  In `ies-env-building` we extend `ies:Assessment` with the following specialisations based on [UK Standard Assessment Procedure (SAP)](https://www.gov.uk/guidance/standard-assessment-procedure#:~:text=SAP%20was%20developed%20by%20the,The%20Home%20Energy%20Model):

- building:EnergyPerformanceAssessment
  - building:AssessConstructionMethod
    - building:AssessFloorConstruction
    - building:AssessRoofConstruction
    - building:AssessWallConstruction
  - building:AssessHeatingSystem
    - building:CombustionVentilationAcceptable
    - building:CountNumberOfOpenFireplaces
  - building:AssessPerformanceOfInsulation
    - building:AssessFloorInsulation
    - building:AssessRoofInsulationThickness
    - building:AssessWallInsulation
    - building:AssessWindowInsulation
    - building:DetermineRoofInsulationLocation
  - building:CO2EmissionEstimate
  - building:CostEstimate
    - building:DomesticEnergyRelatedCosts
      - building:DomesticHeatingCostEstimate
      - building:DomesticLightingCostEstimate
      - building:DomesticWaterHeatingCostEstimate
  - building:DescribeHeatingSystem
  - building:DetermineBuiltForm
  - building:DetermineConstructionAgeBand
  - building:DetermineMainPurposeOfUse
  - building:DetermineBuildingUnitType
  - building:DetermineTotalFloorArea
  - building:DetermineTypeOfVentilation
  - building:EPCAssessment
  - building:EnvironmentalImpactRatingCalculation
  - building:RdSAP
  - building:SAPRatingCalculation
  - building:StandardAssessmentProcedure
  - building:TrustMarkAssessment

Consider a reduced data standard assessment procedure performed on building unit known as 53 Woodbine Terrace.  The turtle below records that 53 Woodbine, during the assessment was a mid-terrace house with a pitched roof that had 200mm insulation in the loft.

```turtle
{% include-markdown "../examples/illustration14.ttl" %}
```

These assertions are set out in the diagram below:

![Illustration 14](../diagrams/rendered/illustration14_diagram.png)

## Operation of Heating Systems

When considering the energy performance of building units, the consumption of fuel to drive heating and lighting, and the subsequent emissions that result are important.

`ies-env-building` introduces the `building:HeatingSystemOperation` event.  It is defined as "A technical system operation that consists in a heating system ...; the core participants of a heating system operation are the heating system ... itself and the energy carrier flow powering it".

Illustration 12 shows the operation of a heating system over a period of a year.

```
{% include-markdown "../examples/illustration12.ttl" %}
```

[Link](../examples/illustration12.ttl)

![Illustration 12](../diagrams/rendered/illustration12_diagram.png)

[^1]: This section is based on the [Trustmark](https://www.trustmark.org.uk/about/who-is-trustmark) taxonomy; but selectively detailed for energy efficiency projects.
