# Guidance: Modelling Households, Couples, and Residents (IES / ECO4)

This document explains **how to represent households, couples, members, residency, ownership, and member counts** in IES-based data.

---

## Table of Contents

- [1. Households](#1-households)
  - [1.1 Create a household](#11-create-a-household)
  - [1.2 One-person household](#12-one-person-household)
  - [1.3 Multi-person household](#13-multi-person-household)
- [2. Household types (family vs non-family)](#2-household-types-family-vs-non-family)
  - [2.1 Use these classes](#21-use-these-classes)
  - [2.2 Type the household directly](#22-type-the-household-directly)
  - [2.3 Query household type](#23-query-household-type)
- [3. Couples](#3-couples)
  - [3.1 What counts as a couple](#31-what-counts-as-a-couple)
  - [3.2 How to model couples](#32-how-to-model-couples)
- [4. Members](#4-members)
  - [4.1 Use `env:Member`](#41-use-envmember)
  - [4.2 Changing membership](#42-changing-membership)
- [5. Children and adults](#5-children-and-adults)
  - [5.1 Age categories](#51-age-categories)
- [6. Counting members](#6-counting-members)
  - [6.1 Total members](#61-total-members)
  - [6.2 Counting children](#62-counting-children)
- [7. Residency](#7-residency)
  - [7.1 Household-level residency](#71-household-level-residency)
- [8. Ownership](#8-ownership)

---

## 1. Households

### 1.1 Create a household

- Model every household as an instance of `building:Household`.
- `building:Household` is a subclass of `ies:ResponsibleActor`.

### 1.2 One-person household

Represent a one-person household by typing the **person state** as a household:

```turtle
ex:Bob_2020_2023 a ies:PersonState, building:Household .
```

An equivalent formulation which will lead to simpler queries across all households to retrieve members is to create one person household data as follows:

```
ex:Bob_2020_2023 a ies:PersonState, building:Household ;
    ies:isPartOf ex:Household_Bob_2020_2023 .

ex:Household_Bob_2020_2023 a building:Household .
```

### 1.3 Multi-person household

Create one household instance and link each member state to it via `ies:isPartOf`:

```turtle
ex:Smith_Household a building:Household .

ex:Jack_2020_2024 a env:Member ;
  ies:isStateOf ex:Jack ;
  ies:isPartOf ex:Smith_Household .
```

## 2. Household types (family vs non-family)

### 2.1 Use these classes

- `env:Family` — related people (marriage, civil partnership, kinship), regardless of residence
- `building:FamilyUnit` — family members who live together
- `building:FamilyHousehold` — a household whose members all belong to the same family
- `building:NonFamilyHousehold` — all other households

### 2.2 Type the household directly

```turtle
ex:Smith_Household a building:FamilyHousehold .
```

### 2.3 Query household type

Household type classes are instances of `building:ClassOfHousehold`. Retrieve a household’s type by selecting rdf:types that are `building:ClassOfHousehold`.

## 3. Couples

### 3.1 What counts as a couple

We only model these couple types:

- marriage
- civil partnership
- cohabitation

### 3.2 How to model couples

Create a `building:Couple` instance typed as one of:

- `building:MarriedCouple`
- `building:CivilPartnership`
- `building:CohabitingCouple`

```turtle
ex:JackJill_Couple a building:MarriedCouple .
```

Link partner states to the couple using `ies:isPartOf`.

## 4. Members

### 4.1 Use `env:Member`

Model participation in households, couples, and families using `env:Member`:

```turtle
ex:Jack_2020_2024 a env:Member ;
  ies:isStateOf ex:Jack ;
  ies:isPartOf ex:Smith_Household .
```

### 4.2 Changing membership

Changing membership can be modelled simply as follows:

```turtle
ex:Household_Before_Bob_Got_Married a building:Household .

ex:Household_After_Bob_Got_Married a building:Household ;
    ies:successorTo ex:Household_Before_Bob_Got_Married .

ex:Bob_At_Parents a ies:PersonState ;
    ies:isStateOf ex:Bob ;
    ies:isPartOf ex:Household_Before_Bob_Got_Married .

ex:Bob a ies:Person .
```

## 5. Children and adults

### 5.1 Age categories

Model age categories as person states:

- `env:Child`
- `env:Adult`

```turtle
ex:Emma_Child a env:Child ;
  ies:isStateOf ex:Emma .
```

## 6. Counting members

### 6.1 Total members

```turtle
ex:SmithHouseholdMembers a rdfs:Class, ies:FiniteClassOfElement ;
  ies:finiteMembershipCount "4"^^xsd:integer ;
  env:eachMemberIsPartOf ex:Smith_Household ;
  rdfs:subClassOf env:Member .
```

### 6.2 Counting children

```turtle
ex:SmithHouseholdChildren a rdfs:Class, ies:FiniteClassOfElement ;
  ies:finiteMembershipCount "2"^^xsd:integer ;
  env:eachMemberIsPartOf ex:Smith_Household ;
  rdfs:subClassOf env:Child, env:Member .
```

All other types of household members, like Old Age Pensioners, can be handled in a similar way.

## 7. Residency

### 7.1 Household-level residency

```turtle
ex:Smith_Household ies:residesIn ex:158_Constable_Avenue_2020_2024 .
```

## 8. Ownership

```turtle
ex:158_Constable_Avenue_2020_2024 a building:BuildingUnit, ies:Asset .

ex:John_2020_2024 a ies:PersonState ;
  ies:isStateOf ex:John ;
  ies:inPeriod ex:2020_2024 ;
  ies:owns ex:158_Constable_Avenue_2020_2024 .
```
