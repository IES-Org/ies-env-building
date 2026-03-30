# Health Conditions - ECO4 Use Case

ECO4 is a government-funded scheme for completing energy-efficiency upgrades to residential buildings. One of the criteria for the allocation of ECO4 grants to households is the presence of members with certain health conditions - specifically, health conditions that make them vulnerable to living in a cold home. In this ontology development activity, we are going to propose a serviceable ontology of the relevant health conditions, as well as a pattern for ascribing those conditions to residents. Our requirements will be based on the ECO4 Guidance document.

Since this extension is motivated by a use case pertaining to households and dwellings, the classes and relations proposed here will be initially put under the `building:` namespace. At some later stage, we might decide to move them to a domain ontology dealing specifically with persons and/or groups of persons.

## Modelling Health Conditions

In IES, the construct for modelling the general aspects of reality is provided by classes (`rdfs:Class`); indeed, even `ies:Characteristic` is a subclass of `ies:ClassOfElement`, so characteristics are classes too. A health condition - like, say, vasculitis - is general in the sense that multiple persons can have it; therefore, we propose to model health conditions as classes. As a first, crude approximation, vasculitis will simply be the class of persons who have vasculitis.

To refine this approach, we need to consider that many health conditions are *temporary*, that is, they don't affect a person for their entire life, but only for a sub-period of it. In IES terms, health conditions affect *person states*, not necessarily persons themselves. With this in mind, a health condition will be a class of person states; for example, vasculitis will be more the class of person states who have vasculitis. Consequently, every health condition will be a subclass of `ies:PersonState`, as well as an instance of the meta-class `ies:ClassOfPersonState`.

For the sake of clarity and intelligibility, we propose to name each health condition based on the nomenclature pattern `building:PersonStateWith-----`: in this way, ontology users will be immediately be reminded that they are dealing with a class of person states. To make a few examples - of no relevance to our present use case - we will have classes like `:PersonStateWithVasculitis`, `:PersonStateWithDiabetes`, `:PersonStateWithDementia`, and `:PersonStateWithHayFever`. Since we are dealing with classes, subsumption relationships between conditions can be simply regimented in terms of subclasshood: for example, `:PersonStateWithType1Diabetes` and `:PersonStateWithType2Diabetes` will both be subclasses of `:PersonStateWithDiabetes`; similarly, `:PersonStateWithAlzheimersDisease` will be a subclass of `:PersonStateWithDementia`. 


## A Meta-class for Health Conditions

Until now, we have outlined an approach to the modelling of health conditions, but we haven't introduced yet a way of saying that a certain class is a health condition. For this goal, we propose to create the meta-class `building:ClassOfPersonByHealthCondition`, which will be a subclass of `ies:ClassOfPersonState`. A class of person state by health conditions is a class of person statesthat groups them based on their health conditions: `:PersonStateWithVasculitis`, `:PersonStateWithDiabetes`, `:PersonStateWithHayFever`, and `:PersonStateWithDementia` are all classes like that; therefore, they would all be instances of `building:ClassOfPersonStateByHealthCondition`.

As usual in IES extensions, having a meta-class will be useful for constructing highly general queries. For example, for retrieving the health conditions of the members of a certain household we will write a select-query like the following:

```
SELECT ?resident ?health_condition
WHERE {
   ?resident a ies:Person .
   ?state ies:residesIn ?resident .
   ?state ies:isPartOf ?household_state .
   ?household_state ies:residesIn ?building_unit .
   ?building_unit ies:isStateOf ex:158_Constable_Avenue .
   ?building_unit ies:inPeriod ex:year_2025 .
   ?state a ?health_condition .
   ?health_condition a building:ClassOfPersonStateByHealthCondition .
}
```
The query above will return the members of the household at 158 Constable Avenue who have any recorded health condition - together with the respective health condition.

## What Is a Health Condition?

Now we need to outline an adequate definition of the concept of a health condition (`building:ClassOfPersonStateByHealthCondition`), which is the core concept of this extension. While diseases are the most obvious example of health conditions, it's important to stress that the category of health conditions is not restricted to diseases or illnesses. In fact, in medicine and healthcare the expression "health condition" is used much more broadly, as one can see from authoritative sources like the World Health Organization (WHO) or . Besides diseases, health conditions surely include *disorders*: strictly speaking, diseases and disorders are not the same nosological category; although there is no widely accepted definition, disorders tend to be disruptions or that are individuated more broadly, abstracting from specific causes. In addition to diseases and disorders, health conditions also includes all of those conditions that compromise or diminish the functioning and the capacities of a person, such as injuries, impairments, and traumas. 

Finally, the expression "health condition" is also used to encompass those conditions that, despite not having an immediate consequence for a person's health and functioning, expose them to a significant risk of illnesses: those are called *risk states*. For example, pregnancy qualifies as a risk state, because being pregnant increases the chance of developing certain complications. Risk states are to be distinguished from the broader category *risk factors*: risk factors also includes conditions that are only remotely linked to the risk of developing a certain disease or disorder. For example, having a parent with diabetes increases the chance of developing diabetes; however, it is not a risk state. While all risk states are health conditions, not all risk factors that are health conditions.

Overall, we propose the following, comprehensive definition:

```
building:ClassOfPersonByHealthCondition rdfs:comment "A class of person states that groups person states based on their health conditions, including physical or mental diseases, disorders, impairments, injuries, traumas, and risk states"
```
Particular health conditions will be instances of the meta-class `building:ClassOfPersonStateByHealthCondition`. The ECO4 Guidance document lists four conditions that are relevant to our use case, since they make a person (state) vulnerable to living in a cold home: (i) cardiovascular conditions, (ii) respiratory diseases, (iii) limited mobility, and (iv) immunosuppression. Therefore, we propose to define the following classes: `building:PersonStateWithCardiovascularCondition`, `building:PersonStateWithRespiratoryDisease`, `building:PersonStateWithLimitedMobility`, and `building:PersonStateWithImmunosuppression`.

Since all these are classes of person states, for describing the health conditions of a person (state) we will simply use instantiation statements, as in the following example:

```
ex:Jack_2025 a building:PersonStateWithRespiratoryDisease .
```

The triple above says that the state of Jack that exists in 2025 has a respiratory disease.

## Sensitivity to Living in a Cold Home

We have seen the main requirement for this ontology development is to enable us to represent residents who are sensitive to living in a cold home: therefore, this concept needs to be addressed directly. In the context of IES and its domain extensions, it's preferable to avoid talking of *homes*, since there is no such class as `building:Home` in the ontology of buildings. To rely as much as possible on pre-existing classes, we propose rather to talk of *spaces*: in the ontology of buildings, the class `building:Space` encompasses - among the others - all the interiors of dwellings. Like for other health conditions, we propose to use the a nomenclature that reminds users that it's a class of person states: with this in mind, we propose to define the class `building:PersonStateSensitiveToColdSpaces`; since it groups person states based on their health conditions, this class will also be an instance of the meta-class `building:ClassOfPersonStateByHealthCondition`. 

![alt text](health_conditions_taxonomy.png)

![alt text](health_conditions_with_metaclasses.png)

For the sake of phrasing an adequate definition, it's important to observe that a person (state) being sensitive to living in a cold home does not consist in them being actually affected by living in a cold home; in fact, if they are lucky, they will be spared from that. Sensitivity and vulnerability are not manifest qualities but rather *dispositions*: a person (state) being sensitive to live in cold spaces consists in them being disposed to be adversely affected by living in cold spaces.

The ECO4 Guidance lists four "umbrella conditions" that make people sensitive to living in a cold home, which are the conditions that we have modelled as classes in the previous section. Since *every* person state who has one of those four conditions is sensitive to living in cold spaces, we propose to treat each of those four classes as a subclass of `building:PersonStateSensitiveToColdSpaces`. It's important to notice that the guidance documents says that the health conditions making people sensitive to cold homes "may fall" under one of those four umbrella conditions; this phrasing suggests that the list is not meant to be exhaustive. To stay on the cautious side, we should (i) stay open to the addition of further subclasses of `building:PersonStateSensitiveToColdSpaces`, and (ii) acknowledging that we might be told that a person (state) is adversely affected by cold spaces without being given any more specific information about their conditions. 

With this in mind, our pattern will need to be flexible, allowing us to pick the level of specificity that is warranted by the available information: if we know of a specific condition - say, some respiratory disease - that makes a resident sensitive to living in cold spaces, we can represent the resident as an instance of `building:PersonStateWithRespiratoryDisease`; the ontology already subsumes that class under `building:PersonStateSensitiveToColdSpaces`. On the other hand, if all we know is that a resident has been diagnosed as vulnerable to living in a cold home, we can simply model them as an instance of `building:PersonStateSensitiveToColdSpaces`. 

As an example, constrast the two triples below with each other:

```
ex:Jack_2025 a building:PersonStateWithRespiratoryDisease .

ex:Helena_2025 a building:PersonStateSensitiveToColdSpaces .
```

The first triple say that the state of Jack that exists in 2025 has a respiratory disease; since `building:PersonStateWithRespiratoryDisease` is a subclass of `building:PersonStateSensitiveToColdSpaces`, the triple entails that the state of Jack is also sensitive to living in cold spaces. By contrast, the second triple only says the state of Helena that exists in 2025 is sensitive to living in cold spaces, without ascribing her any more specific health condition. Both patterns are legit and can be appropriate, depending on the information that we have on this or that particular case.

![alt text](jack_and_helena_health_conditions.png)