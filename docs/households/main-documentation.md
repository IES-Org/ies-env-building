# Households, Couples, and Residents

The Energy Company Obligation (ECO4) scheme is an initiative back by the UK government that requires large energy suppliers to fund energy-saving upgrades to dwellings, with the goal of reducing energy bills as well as emissions. ECO4 Flexibility (ECO4 Flex) is a household referral system that enables local authorities, devolved administrations, and energy suppliers to target households who are living in fuel poverty or are especially vulnerable to the effects of living in a cold home - even in those cases in which the household is otherwise unlikely to meet the eligibility standards for the ECO4 scheme. As we have already assessed in a dedicated requirement specification document, various classes and relations will have to be added to IES and its domain extensions for enabling the modelling of the criteria used for allocating these grants. The present ontology development activity is specifically aimed at modelling the social concepts that pertains to the ECO4 use case.

Besides individual persons, the other social unit of interest when it comes to grants and benefits is the *household*. In particular, there are two reasons why we need to regiment the concept of a household: first, some grants and benefits – such as those for improving a dwelling’s energy efficiency – are allocated to households, rather than to individual persons. Second, even in those cases in which a benefit is granted to a person, the means and conditions of the whole household are typically tested. Besides households, a cognate social category that it is desirable to regiment is that of a *couple*: in fact, ECO4 Flex divides claimants into couples and single claimants, so the distinctions needs to be addressed. In addition to modelling these types of social units and their members, we also need to devise a pattern for linking them to their dwelling of residency.


## 1. Introduction

In this section, we will outline an ontological analysis of the concept of a household. As we will show, the concept of a household cuts across the IES top classes `ies:Person` and `ies:Organisation`, so it is best treated as a direct subclass of `ies:ResponsibleActor`.

## 2. What is a Household?

In the UK, a household is defined - for legal, demographic, and administrative purposes - as any person who lives at a dwelling or any group of persons who live at the same dwelling sharing common areas as well as kitchen facilities. Ontologically, we could say that the concept of a household is cross-categorial, in the sense that it cuts across distinct top-level categories. Indeed, in IES a household consisting of one lonely dweller is best viewed as a person state (`ies:PersonState`); by contrast, a household that consists of two or more persons can be conceptualised, for our purposes, as an organisation - that is, as an instance of the IES class `ies:Organisation`. In IES Common, an organisation is defined as "... a group of people that is formed for one or more purposes". In the case of many-people households, the purpose can be broadly characterised as cohabitation or building a life together. While this solution is serviceable enough for our use case, in the appendix to this document we will see that it is problematic in various respects.

As we have seen, the peculiarity of the concept of a household is that it cuts across IES's top-level division between individual persons (`ies:Person`) and person states (`ies:PersonState`) on one side and organisations (`ies:Organisation`) and organisation states (`ies:OrganisationState`) on the other side. This needs to be taken into account when locating households within IES's conceptual framework: in IES Common, `ies:Person` and `ies:Organisation` are distinct, non-overlapping subclasses of `ies:ResponsibleActor`. Since a household can be either a person or a group of persons, we can treat it neither as a subclass of `ies:Person` nor as a subclass of `ies:Organisation`. Instead, we have to treat it as a direct subclass of `ies:ResponsibleActor`: in fact, every household will be a responsible actor, irrespective of whether it is a person or a group of persons. Then, one-person households will also be instances of `ies:PersonState`, whereas many-person households will be instances of `ies:Organisation`.

### 2.1 Types of Households

We have already seen that one basic division is that between households that consist of only one person state and households that consists of two or more persons or person states. One might be tempted to create a class like `building:OnePersonHousehold` for grouping together those households that consist of only one person states. However, on closer inspection such a class would be superfluous; whenever a person or person state lives on their own, we can represent the fact just by saying that a certain entity is a person as well as a household:

```
ex:Bob_Bob_2020_2023 a ies:PersonState, building:Household .
```

A more interesting kind of households to model is that of those households whose members all belong to the same family. However, it is important to stress the distinction between a family proper and a familial household. Consider a household consisting of a married couple and their children: such a household will not costitute the entirety of a family, because the family - both in the ordinary and in the legal sense - will also include the parents of the couple, their siblings, their cousins, and so on. For the sake of systematicity, it is useful to introduce `ies-ext:Family` as a separate class: a family is any organisation of person or person states that are related to each other by marriage, civil partnership, or blood kinship, irrespective of whether they cohabit or not; therefore, `ies-ext:Family` will be a direct subclass of `ies:Organisation`. Given its generality, we propose to add it under the `ies-ext` namespace.

Once we have defined the concept of a family, we can define the related but distinct concept of a *family household*, that is, a household whose members all belong to the same family: for example, a couple and their children residing together will constitute a family unit, even though there are family members - say, the parents of the couple - who live elsewhere; `building:FamilyHousehold` will be a direct subclass of `building:Household`. As a complementary class, we propose to define `building:NonFamilyHousehold`, which will encompass all of those households that are not family households.

A further complication of our ontology is needed to account for *lodging*: as a consequence of lodging, a household can consist mostly but not entirely of members of a given family. For example, consider a household consisting of a married couple, their children, and one lodger who is not member of the same family. In such a household, some but not all the members belong to the same family. To be able to represent this level of detail, we propose to introduce the concept of a *family unit*, that is, a group of people who are from the same family and also reside at the same dwelling. In those cases in which there is no external members, the family unit will be the whole household; in those cases in which there is also some lodger, the family unit will only be a proper part of a household; therefore, `building:FamilyUnit` will be a direct subclass of `ies:Organisation`. Since a family household is thereby a family unit, `building:FamilyHousehold` will also be a subclass of `building:FamilyUnit`.

To facilitate information retrieval, we propose to define a meta-class `building:ClassOfHousehold`, which will be the powertype of `building:Household`; `building:FamilyHousehold` and `building:NonFamilyHousehold` will be instances of `building:ClassOfHousehold`. If we want to retrieve the type of a given household, we will use a query like the following:

```
SELECT ?household_type
WHERE {
   ?household ies:residesAt ?dwelling .
   ?dwelling ies:isStateOf ex:158_Constable_Avenue .
   ?dwelling ies:inPeriod ex:2020_2024 .
   ?household a ?household_type .
   ?household_type a building:ClassOfHousehold .
}
```
The diagram below illustrates the position of `building:Household`, `ies-ext:Family`, `building:FamilyUnit`, and their respective powertypes within IES's hierarchy:

![alt text](household_and_its_cognates.png)

### 2.2 Identity and Persistence Conditions of Households

Now that we have located the category of households within IES's taxonomy of persons and organisations, we need to analyse their ontology more in-depth, by addressing a number of difficult questions: how do we individuate distinct households? When does a given household start and end? What type of events bring a new household into existence? What type of change can make a household pass away? 

We have seen that a household is either an individual person state living on their own or a group of person states who live at a dwelling sharing common areas and kitchen facilities. Therefore, it seems intuitively plausible that there is a household whenever these conditions are satisfied: whenever a person lives on their own for a given period, there is a household consisting of a state of that person; likewise, whenever two or more people live together for a given period, the respective person states consistute one household. Now we need to assess the identity and persistence conditions of households in greater detail. For example, let's suppose that a couple of parents and their children live at a given dwelling for four years, then they move and live at another address for six years: is that the same household or a new household altogether - despite having as members states of the same persons? And what if one of the persons in question leaves the household? Does that mark the end of one household and the creation of another one? Or does the household remain in existence, with its members changing over time?

The answer to these questions is at least in part a matter of stipulations: since the ordinary, informal discourse about households is not precise enough for entailing determined answers, we need to adjust and specify the concept of a household in a semi-stipulative manner. However, not all stipulations here are going to be the same: the most reasonable stipulation will be the one that is best suited for our purposes. For the ECO4 use case, we are interested in the allocation of grants for the energy upgrade of dwellings, so it is reasonable to posit a link between a household to a dwelling. Therefore, we propose to stipulate that changes of residency mark the end of a household and the coming into existence of a new household, irrespective of the identity of the household's members. For example, suppose that the Smiths and their two children are residing at 158 Constable Avenue for four years: in such a scenario, six person states constitute a household that lasts for those four years. Then, once the Smiths and their children move from 158 Constable Avenue to 134 Russell Way, the household goes out of existence, and a new one - linked to 134 Russell Way - comes into existence.

That being said, it is important to stress that relocation is not the only event that can make a household go out of existence. For example, it seems that a dramatic change in the identity of the members can also make a household go out of existence: if at some point all the children left the dwelling permanently, it would be counter-intuitive to maintain that the same household remains in existence with only the two parents as members. Similarly, if the couple divorces and one of the two formers spouses resides at the property with a new partner, that also seems to mark the creation of a new household. On the other hand, the couple having a new child does not seem to undermine the household's continuity. Similarly, the household might temporarily include a lodger.

Until now we have mostly relied on intuititions about what changes are substantial enough to mark the end of a household and, in case, the coming into existence of a new household. However, it can be useful to try to systematise these intuitions about particular cases by postulating an underlying principle of continuity. Our proposal is to rely on the continuation of a residency plan: a household exists as long as one continuative plan for living at a given dwelling is undertaken. All the cases that we have discussed above and the respective solutions can be somewhat reduced to this principle. A group of people moving from one dwelling to another one marks the end of a household and the coming into existence of a new household because the plan for living at the first dwelling is abandoned altogether, and a new residency plan is undertaken. For similar reasons, a group of people moving into a newly bought or newly rented dwelling constitute a distinct household from the previous occupants, because there is no life plan continuity between the two. The birth of a child within a family unit does not mark the beginning of a new household because the child birth is constitutive of a given family plan. By contrast, all the children of a family unit leaving marks the end of a household because it makes the familial cohabitation plan terminate. Finally, a lodger being hosted by a family unit for a given period does not undermine the persistence of the household because their presence is integrated into the life plan of the household - typically, as a solution for getting a secondary income from the property.

The application of this principle becomes shakier once we consider multiple occupancy houses. If the tenants are renting with one group tenancy agreement, the existence of a common tenancy agreement reveals an underlying residency plan. The cases of housemates renting through individual tenancy agreements are more difficult to deal with, because it becomes stretchy to point to a shared cohabitation plan. In those cases, the identity of the household members seems to be the only remaining criterion: as a result, we are tempted to conclude that in those cases every membership change marks the end of a household and the coming into existence of a new household.

Overall, the principle of residency plan continuity seems to provide reasonable individuation and persistence criteria for family households. However, in the case of multiple occupancy households the principle can be difficult to apply, and in some cases the identity of household members might be the only criterion left for assessing the identity of the household over time. Given the vagueness of the concept of a household and the lack of precise legal constraints, we have to live with those hard cases, accepting that ontology users will sometimes have to resort to a judgment call.

## 3. Households and Couples

Another crucial concept for the ECO4 use case is that of a couple. Here, by "couple" we don't mean any group of two people who are in a romantic or sexual relationship; instead, we need more narrowly a group of two people who have a legal or informal commitment in one of the following three forms: (i) marriage, (ii) civil partnership, and (iii) cohabitation. Like many-person households, couples can be viewed as organisations, so `building:Couple` will be a direct subclass of `ies:Organisation`. As a result, we will have `building:Couple` as the overarching class with three direct subclasses: `building:MarriedCouple`, `building:CivilPartnership`, and `building:CohabitingCouple`.

Here we are going to find again distinctions and nuances similar to those seen in the previous sections. If a couple resides at a dwelling without any other person, that couple will be household as well. By contrast, if a couple lives at a dwelling with their children, the couple will be part of a family household. If a couple resides at a dwelling with their children as well as a lodger, then the couple will be part of a family unit, which will be part of a non-family household.

To facilitate information retrieval, we propose to define the meta-class `building:ClassOfCouple`, which will the powertype of `building:Couple`; `building:MarriedCouple`, `building:CivilPartnership`, and `building:CohabitingCouple` will be instances of `building:ClassOfCouple`. If we want to retrieve the type of a given couple, we will use a query like the following:

```
SELECT ?couple_type
WHERE {
   ?spouse_1 ies:isStateOf ex:Jack_Smith .
   ?spouse_2 ies:isStateOf ex:Jill_Smith .
   ?spouse_1 ies:isPartOf ?couple .
   ?spouse_2 ies:isPartOf ?couple .
   ?couple a ?couple_type .
   ?couple_type a building:ClassOfCouple .
}
```
The diagram below illustrates our taxonomies of couples and couple partners:

![alt text](couple_in_its_hierarchy.png)

## 4. Organisations and Their Members

In the previous sections, have been talking of groups like households and couples as organisations (`ies:Organisation`). For referring to the people who participate or fill some role in those groups, we have been talking informally of "members". In this section, we are going to analyse and regiment the concept of an organisation's member more rigorously.

We propose to define a specialised class `ies-ext:Member`, which given its generality is best added under the `ies-ext:` namespace. Since organisations typically have persons - in IES's terms, person states - as members, one might think of modelling `ies-ext:Member` as a direct subclass of `ies:PersonState`. However, it is worth considering that there are also organisations that have as members other organisations: for example, international organisations like the United Nations or the European Union have as members governments or states, which are themselves organisations. Since `ies-ext:Member` is going to be a top-level concept, we propose to stay as broad and future-proof as possible, treating it as a direct subclass of `ies:ResponsibleActor`: this leaves open the possibility that an organisation or organisation state is member of another organisation. 

In addition to these core concepts, we also propose to define a few subclasses of `ies-ext:Member`, like `building:CoupleMember`; this will have further subclasses, such as `building:Spouse`, `building:CivilPartner`, and `building:CohabitingPartner`, which group couple members depending on the type of commitment that they have entered. Another subclass that is useful to add is `building:Lodger`, which is going to encompass those person states who reside at a dwelling sharing common areas and kitchen facilities with the dwelling's owner(s).

### 4.1 Members and Other Parts 

Ontologically, the main gain brought by the addition of the class `building:Member` is that it enables us to represent the structure of an organisation making up the shortcomings of parthood. In IES, the constitution of compound elements (`ies:Element`) is analysed using the relation `ies:isPartOf`: consequently, an organisation will have persons or person states as parts. Since parthood is a transitive relation, if a person is part of an organisation then the parts of that person - for example, their bodily organs - are also parts of the organisation in question. However, even if John Doe is member of an organisation, it does not follow that his liver and his heart are members of that organisation. The class `ies-ext:Member` comes to our aid, preventing us from putting on the same level organisation members and their parts. Suppose that Jack Smith is part of a household: since parthood is transitive, his liver and his heart will also be parts of the household; the difference is that Jack will also be an instance of `ies-ext:Member`, whereas his liver and his heart will not. This formalism allows us to regiment the platitude that persons are members of organisations, but their bodily parts are not.

```
ex:Jack_Smith a ies:Person .

ex:year_2020_2024 a ies:PeriodOfTime .

ex:Jack_2020_2024 a ies-ext:Member ;
    ies:isStateOf ex:Jack_Smith ;
    ies:inPeriod ex:2020_2024 ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .
```

In addition to `ies-ext:Member` and its subclasses, we also propose to introduce the cognate class `building:Tenant`: a tenant will be a person state who resides at a dwelling without owning it and while paying a rent to the owners - without the owner living on-site. Since there are also lonely tenants, who are not member of a many-person household, `building:Tenant` will not be a subclass of `ies-ext:Member`; instead, it will be a direct subclass of `ies:PersonState`.

The diagram below illustrates the position of different types of members within IES's hierarchy:

![alt text](types_of_members.png)

### 4.2 Changing Members

It is worth stressing that while some organisations - like couples - cannot change their members over the course of their existence, other organisations - like households - can change their members: with this in mind, we have to admit the possibility that a person state is member not of an organisation *per se*, but rather of an organisation state. For example, suppose that Bob Wells joins temporarily a household as a lodger:

```
ex:Bob_Wells a ies:Person .

ex:134_Russell_Way_Household a building:Household .

ex:2010-2012 a ies:Period .

ex:134_Russell_Way_Household_2010-2012 a ies:OrganisationState ;
    ies:isPartOf 134_Russell_Way_2010-2012 ;
    ies:inPeriod ex:2010-2012 .

ex:Bob_Wells_2010-2012 a building:Lodger ;
    ies:isPartOf 134_Russell_Way_2010-2012 ;
    ies:inPeriod ex:2010-2012 .
```


### 4.1 Children and Adults

The criteria for the allocation of ECO4 grants take into account, among the other things, the age of the household's members - in particular, whether there are underage members. In this context, underage household or family members are generally called *children*, encompassing teenagers as well. With this in mind, we need to model the distinction between children - in this broad sense - and adults.

From IES's standpoint, both children and adults are person states: a child is the state of a person that last up to the end of the 18th year from the birth; the adult is the state that is successor to that (`ies:successorTo`). Therefore, both `ies-ext:Child` and `ies-ext:Adult` will both be subclasses of `ies:PersonState`; given their generality, we propose to add them under the `ies-ext` namespace.

It is important to keep in mind that often the member of a household will not be, strictly speaking, a child or an adult, but rather a narrower state of a child or adult. For example, let's suppose that Emma and his family lived at 158 Constable Avenue for four years, from the time Emma was 3 to the time he was 7; in such a scenario, the child is a state of Emma that exists for 18 years, whereas the member of the household is a state of that child that only exists for four years. Similar considerations apply to adults. 

```
ex:Emma_Smith a ies:Person .

ex:2020_2024 a ies:PeriodOfTime .

ex:child_Emma a building:Child ;
    ies:isStateOf ex:Emma_Smith ;
    ies:inPeriod ex:2020_2024 .

ex:Emma_2020_2024 a ies-ext:Member ;
    ies:isStateOf ex:child_Emma ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .
```

To facilitate information retrieval, we propose to define a meta-class `building:AgeCategory`, which will have as instances all the classes that group person states according to their age; in particular, it will have `ies-ext:Adult` and `ies-ext:Child` as instances. For subsuming `building:AgeCategory` under IES Common, we propose to define a broader meta-class `ies-ext:ClassOfPersonState`, which will be the powertype of `ies:PersonState`; therefore, `building:AgeCategory` will be a subclass of `ies-ext:ClassOfPersonState`.

The diagram below illustrates the relationships between `ies-ext:Adult`, `ies-ext:Child`, and the relevant meta-classes:

![alt text](age_category.png)

It is important to stress that these solutions do not constitute yet a comprehensive pattern for representing people's age, which will be the scope of a dedicated ontology development activity.

### 4.3 Counting Members

There are various purposes for which users might need to say how many members an organisation has; furthemore, they might need to say how many members of a certain category an organisation has. For counting or representing cardinalities, it is not enough to list individual members; consider the following triples:

```
ex:Jack_2020_2024 a ies-ext:Member ;
    ies:isStateOf ex:Jack ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .

ex:Jill_2020_2024 a ies-ext:Member ;
    ies:isStateOf ex:Jill ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .

ex:Emma_2020_2024 ies-ext:Member ;
    ies:isStateOf ex:Emma ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .

ex:David_2020_2024 ies-ext:Member ;
    ies:isStateOf ex:David ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .
```

The triples above don't entail that the 158 Constable Avenue household has four members, because it does not rule out the possibility that there are some unmentioned further members; in other words, they say that the household has as members Jack, Jill, Emma, and David, but they don't say that the household has no other member. Consequently, this set of triples only entails that the household has *at least* four members: what we need is a pattern for specifying the *exact* number of the members of a household - or any organisation. An antecedent is offered by a pattern that has been developed in `ies-building` for representing the number of occupants of a building unit; this pattern relies on the class `building:NumberOfOccupants` and the relation `building:hasNumberOfOccupants`:

```
building:hasNumberOfOccupants a owl:ObjectProperty ;
    rdfs:label "has number of Occupants"@en-gb ;
    rdfs:comment "An `ies:relationship` connecting a `building:BuildingUnit` to its `building:NumberOfOccupants`."@en-gb ;
    rdfs:domain building:BuildingUnit ;
    rdfs:range building:NumberOfOccupants ;
    rdfs:subPropertyOf ies:relationship .

building:NumberOfOccupants a rdfs:Class ;
    rdfs:label "Number of Occupants"@en-gb ;
    rdfs:comment "An `ies:MeasureValue` that is the number of occupants in a `building:BuildingUnit`."@en-gb ;
    rdfs:subClassOf ies:MeasureValue .  
```

Based on this antecedent, we propose to define a relation `ies-ext:hasNumberOfMembers`, which will have `ies:OrganisationState` as domain and the specialised class `ies-ext:NumberOfMembers` as range: this will constitute a very general apparatus for saying how many members an organisation state has; we are picking `ies:OrganisationState` as domain instead of `ies:Organisation` because many types of organisations can change the number of their members over time. In the context of the 'qualify the resident' use case, this pattern will be used for saying how many members a household or a family unit have.

For allocating grants and benefits to households, it is common to take into account the number of children - that is, underage people. With this in mind, we also propose the relations `ies-ext:hasNumberOfAdultMembers` and `ies-ext:NumberOfChildMembers`, which will have as range respectively the class `ies-ext:NumberOfAdultMembers` and the class `ies-ext:NumberOfChildMembers`; both the relations will have `ies:OrganisationState` as domain. It is important to stress that, despite the conceptual connection, these will *not* be sub-relations of `ies-ext:hasNumberOfMembers`: for example, the fact that a household has 3 as number of children members does not entail that it also has 3 has total number of members.

The diagram below illustrates the relationships between `ies-ext:hasNumberOfMembers`, `ies-ext:hasNumberOfAdultMembers`, `ies-ext:hasNumberOfChildMembers`, and their domains and ranges:

![alt text](number_of_members.png)


## 5. Residency and Ownership

Once we have modelled the main types of entities that reside at dwelling, we need some relations for stating that a person or group of persons resides at a given dwelling or own a given dwelling. 

### 5.1 Residency

IES already contains a relation for representing residency, namely `ies:residesIn`, which has `ies:ResponsibleActorState` as domain and `ies:Location`. Since individual person states, households, and couples are all responsible actor states, we have flexibility in picking the entities or entity states to which we want to ascribe residency.

Given this flexibility, there are at least two patterns that we can use for saying that certain people reside at a dwelling over a certain period of time. One pattern consists in saying of each person or person state that they reside at the dwelling:

```
ex:Jack_2020_2024 a ies:PersonState ;
    ies:isStateOf ex:Jack ;
    ies:residesIn ex:158_Constable_Avenue_2020_2024 .

ex:Jill_2020_2024 a ies:PersonState ;
    ies:isStateOf ex:Jill ;
    ies:residesIn ex:158_Constable_Avenue_2020_2024 .

ex:Emma_2020_2024 a ies:PersonState ;
    ies:isStateOf ex:Emma ;
    ies:residesIn ex:158_Constable_Avenue_2020_2024 .

ex:David_2020_2024 a ies:PersonState ;
    ies:isStateOf ex:David ;
    ies:residesIn ex:158_Constable_Avenue_20204 .
```

Another pattern consists in first representing the overall composition of a household - using parthood and the concept of a member - and then saying of the whole household that it resides at the dwelling in question:

```
ex:Jack_2020_2024 a ies-ext:Member ;
    ies:isStateOf ex:Jack ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .

ex:Jill_2020_2024 a ies-ext:Member ;
    ies:isStateOf ex:Jill ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .

ex:Emma_2020_2024 ies-ext:Member ;
    ies:isStateOf ex:Emma ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .

ex:David_2020_2024 ies-ext:Member ;
    ies:isStateOf ex:David ;
    ies:isPartOf ex:158_Constable_Avenue_Smith_Household .

ex:158_Constable_Avenue_Smith_Household ies:residesIn ex:158_Constable_Avenue_2020_2024 .
```

This second pattern is more complex, but also conveys additional information, since it says that Jack, Jill, Emma, and David have been living at 158 Constable Avenue as members of the same household; by contrast, the previous pattern only says that they have been living at the same dwelling over the same period. 

As a stipulation, one might even decide to restrict the domain of `ies:residesIn`, or alternatively to introduce a sub-relation with as narrower domain; however, we propose to stay flexible by using `ies:residesIn` with `ies:ResponsibleActorState` as domain. As a result, ontology users will be left free to model residency in the way that they find most convenient, depending on the available data; this flexibility is true to the general tenets of IES.

### 5.3 Property Ownership

IES also contains a relation for representing ownership, namely `ies:inPossessionOf`, which has `ies:ResponsibleActorState` as domain and `ies:Asset` as range. As it is currently defined, the relation is broad enough for representing real estate ownership too. To say that a person or an organisation owns a dwelling, we will first say that the dwelling is an instance of `ies:Asset` and then we will apply the relation `ies:inPossessionOf`:

```
ex:158_Constable_Avenue_2020_2024 a building:Dwelling, ies:Asset .

ex:John_Doe a ies:Person .

ex:John_Doe_2020_2024 a ies:PersonState ;
    ies:isStateOf ex:John_Doe ;
    ies:inPeriod ex:2020_2024 ;
    ies:inPossessionOf ex:158_Constable_Avenue_2020_2024 .
```

## Appendix

In this document, we have devised ontology solutions for modelling households, couples, and individual dwellers; the requirements have been based on the ECO4 use case. Despite being serviceable, the proposed solutions also raise certain issues, which we are going to discuss in this appendix: the first issue pertains to the modelling of organisations and groups; the second issue pertains to the modelling of children and adults. These two issues will have to be addressed in the future work on IES and its domain extensions.

### 1. Organisations and Groups

We have proposed to model couples and households of more than one person as organisations: this solution has enabled us to easily link this ontology extension to IES, which already contains the class `ies:Organisation`. However, in this section we will see that treating households and couples as organisations stretchs the boundaries of both the ordinary concept of an organisation and the class `ies:Organisation` as it is currently defined in IES.

As we have already seen, according to IES an organisation is a "... group of people that is formed for one or more purposes": according to this definition, being unified by one or more purposes is a necessary condition for a group of people to qualify as an organisation. However, it's not obvious that this prerogative is currently satisfied by the households who live in western countries, like the United Kingdom. It is not clear what the purpose of a household is, besides some generic goal of living together. Similar considerations apply to couples more narrowly: it is increasingly common for couples to have no children, so reproduction and family growth are less and less common as a couple's purposes. The households that are found in multiple occupancy dwellings are the ones that are the hardest to characterise as organisations. In fact, those households can even result from multiple people residing at the same dwelling based on individual tenancy agreements; in those cases, there is no agreement or shared purpose at all among the members of the household. Finally, a family at large hardly has any unified purpose, since it often includes members who have limited interactions with each other and don't share any life plan.

Besides that of IES's definition of `ies:Organisation`, another prerogative of organisation as we ordinarily think of them is that they have an internal structure or hierarchy. Even this prerogative seems absent from many of the households and couples that currently exist in western countries: given the gradual decline of traditional gender roles and the growing equality between couple members, it is becoming increasingly difficult to point to an underlying hierarchy. The lack of structure is even more apparent in a family at large.

Overall, it seems that households, families, and couples don't qualify as proper organisations - either according to the common understanding of the concept or according to IES's own definition. With this in mind, it would be desirable to revise IES's ontology of responsible actors, introducing categories that are better suited for subsuming `builing:Household`, `building:Family`, and `building:Couple`. One solution is to add a class `ies:Group`, which would be a direct subclass of `ies:Actor`; a group can be defined as an entity consisting of two or more persons or person states that interact together for a prolonged period, irrespective of whether those persons are pursuing a shared goal or constitute a hierarchy. It follows from this definition that every organisation is a group; on the other hand, not all groups are organisations. Specifically, only groups that are unified by one or more shared purposes are organisations. As a result of this specific feature, an organisation is always a *responsible* actor, so `ies:Organisation` will be a subclass of `ies:ResponsibleActor` - differently from `ies:Group`, which is a direct subclass of `ies:Actor`.

Once we have the general concept of a group, couples, families, and households of more than one person will both be groups. Since `ies:Group` is not a subclass of `ies:ResponsibleActor`, `building:Household` would be a direct subclass of `ies:Actor`; by contrast, `building:Couple` and `building:Family` would both be a direct subclass of `ies:Group`.


### 2. Children as Responsible Actors

In this document, we have identified children with states of persons (`ies:Person`). Currently, `ies:Person` is a subclass of `ies:ResponsibleActor`, and `ies:PersonState` is a subclass of `ies:ResponsibleActorState`; consequently, our ontological analysis of children entails that they are responsible actor states.

Responsibility can be addressed from either a moral or a legal perspective; the two types of responsibility are related, but not coincident. However, from both perspectives it is very problematic to assume that children are responsible actors *tout court*. Morally, philosophers tend to agree that there is a fundamental connection between responsibility and the appropriateness of praise and blame: an actor is responsible if and only if they can be appropriately praised or blamed for their actions. Legally, an actor is responsible in so far as they are legally accountable for their actions; whether they are legally accountable simply depends on the laws of the relevant country or jurisdiction. 

In the case of children, both the ascription of legal responsibility and the ascription of moral responsibility are problematic. In the UK, underage persons have fewer legal responsibilities than adults, and those who are less than 10 years old cannot be legally prosecuted at all. Philosophically, children are not responsible for their actions to same degree as adults, because their typically lower level of cognitive and emotional development limits the autonomy and awareness of their decisions; in the case of little children, one might even argue that they have no responsibilities at all for their actions.

For solving this issue, we would need to revise IES in such a way that a state of a responsible actor is not a responsible actor themself. In the case of persons, the revision would enable us to say that a child is not a responsible actor, despite being a temporal state of a responsible actor. Another option is to reject the concept of a responsible actor altogether. Instead, we might endorse the view that only a state of an actor can be responsible, whereas the actor themself - as a whole-life entity - is never responsible *per se*. For example, we won't say that Immanuel Kant *per se* is a responsible actor; instead, we will say that some of his states are responsible, whereas others are not.

### 3. Unstable Counting Patterns

In section 4.3, we have proposed a pattern for representing the number of members of households - and organisations more generally - based on a pre-existent pattern from the ontology of buildings. However, problems with the current IES ontology of measure (`ies:Measure`) and measure values (`ies:MeasureValue`) has been raised, with special regard to their integration with the QUDT standard. As a result, that pattern - which relies on the class `ies:MeasureValue` - is likely to be unstable and might be revised or replaced soon. If it is, the pattern that we have proposed here will need to be revised or replaced accordingly. 

To summarise, the pattern that we have proposed for representing the number of the members of a household is serviceable and aligned with pre-existing IES patterns, but it might have to be changed in case the pre-existing patterns are also changed.

### Conclusion

Overall, in this appendix we have not proposed any definitive solution to the limitations of the proposed patterns. Instead, we have touched upon a few candidate solutions that might be used for improving IES's overall model of responsible actors. Addressing these issues will be essential for developing a more accurate and comprehensive ontology of persons and organisations.