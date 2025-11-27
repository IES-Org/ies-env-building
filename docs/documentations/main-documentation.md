# Getting rid of Portions

The solutions currently used in the ontology of buildings for modelling heating systems fuelling and construction materials are excessively complex. In particular, the adoption of the stuff pattern (ies:Stuff) has led to the co-existence of two parallel sort of hierarchies – namely, taxonomies and meronomy – which has significantly complicated the overall structure of the ontology. In this document, we will consider two possible solutions for simplifying the patterns used for modelling heating systems fuelling and construction materials. 

## 1. Approach by Classification

In this section, we will explore a pattern that simply relies on the classification of heating systems and built elements respectively. In the following two sub-sections, we will discuss it in the context of the two use cases. 

### 1.1 Heating Systems Classification

The minimal requirement for an ontological model of fuels is enabling IES and its domain extensions – particularly the ontology of buildings – to organise information about the energy sources (fuels in particular) used by the heating systems that service dwellings across the United Kingdom. For meeting such a requirement, we don’t need to directly model fuels, that is, we don’t need to define things (`ies:Thing`) that directly correspond to fuels and fuel types. Instead, the easiest way of meeting this minimal requirement is to define classes that group heating systems (or maybe heat production systems) according to the energy source with which they operate. 

For example, we will have a class like `building:HeatingSystemOperableWithFuel`; this will have subclasses like `building:HeatingSystemOperableWithNaturalGas` and `building:HeatingSystemOperableWithWood`. In addition to classes for specific types fuelling, we can also define broader classes like `building:HeatingSystemOperableWithRenewable`, which will encompass all heating systems that can operate with some renewable energy source, and `building:DualSourceHeatingSystem`, which will encompass all heating systems that can operate with two energy sources. 

All classes like the ones above will be instances of the meta-class `building:HeatingSystemByEnergySource`, which will be the class of all the classes that group heat production systems according to the energy source with which they can operate. This meta-class would be useful for writing queries that retrieve all the information about the fuelling of one or more heat production systems, as in the select query below: 

'''
prefix building: <http://ies.data.gov.uk/ontology/ies-building1#> 
prefix ies: <http://ies.data.gov.uk/ontology/ies4#> 
prefix ndt: <http://nationaldigitaltwin.gov.uk/ontology/ndt#> 
prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> 
prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> 
 
SELECT ?fuelling_type 
WHERE { 
    ?dwelling building:servicedBy ?heating_system . 
    ?dwelling rdf:type building:Dwelling . 
    ?dwelling ies:inLocation ndt:Saffron_Walden . 
    ndt:Saffron_Walden rdf:type building:CivilParish . 
    ?heating_system rdf:type building:HeatingSystem . 
    ?heating_system rdf:type ?fuelling_type . 
    ?fuelling_type rdf:type building:HeatingSystemByEnergySource . 
} 
'''

A query like the one above would return the type of fuelling of all the heating systems used in the dwellings located in Saffron Walden. 

### 1.2 Built Elements Classification

Similarly, the minimal requirement for an ontology model of construction materials is enabling IES and its domain extension to specify the material of built elements like walls, roofs, and floors. As in the case of heating systems and fuels, for meeting such a requirement we don’t need to define things that directly correspond to construction materials. Instead, we can simply define classes that groups built elements according to their material constitution. For example, we would be adding classes like `building:BrickWall`, `building:ConcreteWall`, `building:TileRoof`, and `building:WoodFloor`. These classes will be subclasses of higher-level classes like `building:Wall`, `building:Roof`, and `building:Floor`. As in the case of heating systems and fuels, the material of an individual built element would be specified by stating that it is an instance of a certain class. 

Like, again, in the case of heating systems and fuels, those classes will be instances of meta-classes like `building:WallByMaterial`, which has as instances all of those classes that group walls according to their material. Here again, these meta-classes would be useful for running select queries like the following: 

'''
prefix building: <http://ies.data.gov.uk/ontology/ies-building1#> 
prefix ies: <http://ies.data.gov.uk/ontology/ies4#> 
prefix ndt: <http://nationaldigitaltwin.gov.uk/ontology/ndt#> 
prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> 
prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> 

SELECT ?composition_type 
WHERE { 
    ?wall rdf:type building:Wall . 
    ?wall ies:isPartOf ndt:158_Constable_Avenue . 
    ndt:158_Constable_Avenue rdf:type building:Building . 
    ?wall rdf:type ?composition_type . 
    ?composition_type rdf:type building:WallByMaterial . 
} 
'''

The query above returns the material composition of all the walls of the property at 158 Constable Avenue. 

### 1.3 Virtues of the Classification-based Approach

Compared to the approaches that directly address fuel types, this approach based on classification has various advantages: 

1. It eludes from the start the tension and the potentially intricate relationships between a taxonomy and a meronomy – that is, between a class hierarchy and a parthood-based hierarchy. We will see the taxonomy-meronomy duality in the next section. 

2. It avoids the tricky problems with the ontological analysis of electricity. Electricity is especially difficult to model, compared to fuels, because it is unclear whether it should be treated as an event or rather as an entity or entity state. Here we are not directly modelling energy sources, thus there is no thing (ies:Thing) that maps what we ordinarily call “electricity”. Instead, we will only have classes that group heat production systems that operate with electricity. 

3. There is no need for specialised relations for linking heating systems or heat production systems to the energy source with which they operate, or built elements to their construction material; in fact, the relation is built into the classes and their definitions. 

4. There is no need to define or explicate a relation like building:isMadeOf, which would otherwise be needed for linking built elements to their materials. Such a relation is very problematic to analyse, because it obtains even when the built element is actually made of a combination of different materials. For example, a brick wall is not made entirely of bricks. 

5. The logical structure of queries is reduced, since a heat production system operating with a certain energy source – or even multiple energy sources – is simply formalised in terms of class instantiation. 

### 1.4 Downsides with the Classification-based Approach

That said, this approach also has two major downsides. First, it can easily lead to very cumbersome, gerrymandered classes. For example, suppose that we want to be able to say that a heating system can operates on multiple energy sources, some of which are renewable: to model such information with the current pattern, we would need a class like `building:HeatingSystemAlsoOperableWithRenewable`. Similarly, consider a heating system that can operate on both electricity and natural gas, but whose main energy source is natural gas: for saying that its main energy source is natural gas, we will need a class like `building:HeatingSystemMainlyOperableWithNaturalGas` – which will be a subclass of `building:HeatingSystemOperableWithNaturalGas`. As one can, these classes and their names get increasingly cumbersome. 

On a similar note, we risk a combinatorial explosion, since various combinations of energy sources are employed by heating systems. At some point, we might need classes like `building:ElectricityAndNaturalGasOperableHeatingSystem`. Overall, the more information needs to be encoded in one class, the more convoluted class names and class definitions get; as a result, the resulting triples become increasingly difficult to understand for the ontology users. 

The second concern is that the classification-based approach is not future proof. Since it is specifically tailored for the present needs of our demonstrators, it wouldn’t be able to organise any further information about energy sources and fuels. For example, it is plausible that at some point IES and its domain extensions will be required to organise information about emissions, renewables, and energy waste. For such purposes, the approach explored in this section would not be sufficient, and thus we would need to develop a more expressive ontology that directly refers to energy sources and fuels. 

Likewise, a more granular ontology of construction materials might also become necessary. For example, we might need to be able to say that a built element consists of a certain amount – e.g. n kilograms – of a given material; to organise that information, we will need to first model construction materials as things in their own right, and then link them to built elements with some specialised relation. 

It is also worth mentioning that such ontologies might make the classification-based pattern redundant: once we have classes – or some other constructs – that directly refers to fuels and construction materials, we can link heating systems to fuel type using some specialised relation. With this in mind, we might even consider getting rid of the classification-based pattern altogether. 

In conclusion, this pattern would be not only ill-suited for future requirements, but also unstable, since any more powerful ontological models of energy sources and/or construction materials might make it redundant altogether. 

## 2. Fuel Portions Approach

The second approach consist in modelling fuels as well as construction marerials as things on their own right, but with an ontological apparatus that is simpler than the one currently in use. In particular, the current ontology of fuels is complicated by the co-existence of two hierarchies: (i) a taxonomy of fuel types and (ii) a meronomy of fuels – construed as instances of the IES Common class ies:Stuff. Similarly, the ontology of construction materials is complicated by the co-existence of a taxonomy of material types and a meronomy of materials – also construed as instances of ies:Stuff. 

### 2.1 Mass Terms and the Stuff Pattern

When it comes to modelling fuels and construction material, the main ontological problem is that we have to deal with concepts that in ordinary English are expressed with uncountable nouns, such as “water", “coal”, “wood”, and “concrete". How to interpret these terms – also known as mass terms – is an unsolved, controversial problem in philosophical ontology and formal semantics (Steen 2022; Nicolas 2024). IES promises to tackle it using the class `ies:Stuff`; unfortunately, both the class itself and the pattern based on it are currently ill-defined.  

Currently, the ontology of buildings interprets instances of ies:Stuff as individual elements, rather than classes: generally, an instance of ies:Stuff is the totality of the matter in the universe that has a certain origin or composition. As an example, let’s consider `:Water`. According to the approach currently adopted in the ontology of buildings, (i) `:Water` is an instance of the class `ies:Stuff`, and (ii) is the mereological sum of all the water that exists; in other words, it is not a class, but rather a very large, comprehensive element consisting of all the water in the universe. Given this definition, the water in the Atlantic Ocean or the water contained in a glass will both be parts of :Water. 

### 2.2 Stuff Instances and Portions

Since instances of ies:Stuff are individual elements rather than classes, their hierarchical organisation will be based on parthood, rather than subclasshood1. For example, `:PureWater` will be that part of `:Water` that consists of all the water that occurs free from impurities – or at least has a relatively low density of impurities. Similarly, `building:Anthracite` will be the part of `building:Coal` that consists of carbon by at least 86%. 

However, for various purposes we need to be able to refer to local portions of, say, coal, natural gas, wood, and concrete. Hence the introduction of classes like `building:CoalPortion`,  which will have as instances all the portions (duh!) of coal in the universe; for example, the coal in my barbeque or the coal contained in a mine will both be instances of `building:Coal`. Similarly, `building:Wood` will have as instances this wood table, that wood log, or any arbitrarily drawn portion of a tree’s nutrient-conducting tissues.  

Since these are classes, they are related to each other by subclasshood (`rdfs:subClassOf`), and the resulting hierarchy is a regular taxonomy. Consequently, more specific classes can be easily accommodated as subclasses of these portion-classes: for example, `building:WoodLog` and `building:WoodChip` will both be subclasses of `building:Wood`; likewise, `building:CoalLump` will be a subclass of `building:CoalPortion`. In both cases, we are grouping portions – of wood and respectively – that have a certain shape and/or size. 

At this stage, it should be clear that we have two parallel hierarchies: one based on sublasshood and one based on parthood – that is, a taxonomy and a meronomy.  The taxonomy has as nodes classes of portions, whereas the meronomy has as nodes individual elements – though very large-scale ones. Even if the taxonomy and the meronomy are two distinct hierarchies, there is an apparent conceptual connection between the two: intuitively, wood portions are parts of `building:wood`, the total aggregate of wood in the universe; likewise, coal portions are parts of `building:coal`, the total aggregate of coal in the universe. More formally, the instances of the class `building:WoodPortion` are parts of the stuff `building:wood` – which is an individual element, rather than a class. To make these connections explicit in the ontology, we need to use our so-called *ersatz* restrictions, which allows us to replicate the logical expressivity of OWL restrictions. The result will be triples like the following: 

'''
building:WoodPortion ies:eachMemberIsPartOf building:Wood . 

building:ConcretePortion ies:eachMemberIsPartOf building:Concrete . 
'''

### 2.3 Dispensing with Stuff

When it comes to modelling specific information about fuels, one wonders whether there is any added value in having a meronomy of stuff instances too. Overall, it seems that everything that can be said by reference to stuff instances can be said – often in a simpler form – by reference to portions and classes of portions. For example, any assertion about a local or circumscribed part of wood (`building:Wood`) can be formalised as an assertion about a certain instance of the class `building:WoodPortion`.  

When it comes to heating systems and fuels, our key requirement is to be able to say that a given heating system – or heat production system – is operable with a given type of fuel. This information can be represented using a dedicated relation `building:isOperableWith`, having `ies:Device` or maybe `ies:TechnicalSystem` as domain and the meta-class `building:ClassOfFuel` as range; as such, this relation will be using for relating an individual device to a type (i.e. a class) of fuels, like in the following example:  

'''
ex:heating_system_1 building:isOperableWith building:NaturalGasPortion . 
'''

Similarly, a built element being made of a certain type of material can be represented using a dedicated relation building:isMadeOf, which will have building:BuiltElement as domain and the meta-class building:ClassOfConstructionMaterial as range: 

'''
ex:wall_1 building:isMadeOf building:ConcretePortion . 
'''

Since in the ontology we normally use classes and taxonomy for organising concepts hierarchically, and since even in this case we can fulfil all our modelling needs with a taxonomy, there is no need to maintain a duality of taxonomy and meronomy. Therefore, a significant simplification of the ontology can be made by just removing the meronomy revolving around the concept of stuff (`ies:Stuff`). A further argument in favour of this simplification is that IES’s stuff pattern is currently ill-defined, and thus we don’t know whether the way in which we have been using it is the one originally intended by the developers of IES Common. 

### 2.4 From Portions in General to Flows

We have seen that positing countable units of fuels has various advantages over just introducing classes that group heating systems according to their fuelling. That being said, for meeting our current requirements there is no need for modelling portions or amounts of fuels in general. Instead, we only need to focus on the countable units that are involved in the operations of heating systems; with this in mind, the countable units of fuels that we are concerned with can be viewed as *flows*. The concept of a flow has already been regimented with the class `ies:Flow`, which has been target of dedicated ontology work in the past. With this in mind, a model of fuels revolving around the concept of a flow is already on solid foundations. Flows has been defined in the following way:

```
ies:Flow rdfs:comment "A state that is the matter, energy or signal that crosses a surface or passes along a path" .
```
Given this definition, the amount of, say, coal or natural gas that is fed into a heating system also qualifies as a flow, since it consists of matter that travels along a certain path. With this in mind, we can introduce the class `building:EnergyCarrierFlow`, which will be a subclass of `ies:Flow`. The concept of a flow also makes it easy to deal with electricity: while constructing a general ontology of electricity is very problematic, it is much easier to define electricity flows in particular. An electricity flow will simply consist of electrons that travel along a certain path, and thus it fits the pre-existing definition of a flow.

For saying that a heating system can operate with a given source, we propose to introduce a dedicated relation `building:isOperableWith`. It is worth stressing that this relation does not specify the energy source on which a heating system is actually operating at any given time, but only one of the sources on which it can operate. Since the concept of a operability has a broad scope, we propose to identify its domain with `building:TechnicalSystem`, rather than `building:HeatingSystem` in particular; its range will be the meta-class `building:ClassOfEnergyCarrierFlow`, since a heating system is not operable with any individual flow, but rather with a certain type of flows.

Overall, we propose to construct a taxonomy of energy carrier flows. Some obvious classes in the taxonomy will be `building:NaturalGasFlow`, `building:CoalFlow`, `building:BiofuelFlow`, and `building:ElectricityFlow`, as well as more specific subclasses like `building:AnthraciteFlow` and `building:Biodiesel`. Besides these classes, it is also useful to have the broad, overarching class `building:MineralFuelFlow`, which is needed when the information that we have to model is under-specified.

Sources like solar energy and wind energy are to be handle differently, since they are not directly involved in heating systems operations. Instead, they are primary energy sources that are used for generating electricity - which is then used for powering heating systems. With this in mind, we propose to define subclasses of `building:ElectricityFlow`, which will differ depending on the primary source that is used for the generation of the electricity flow: as a result, we will have classes like `building:SolarElectricityFlow` and `building:HydroElectricityFlow`. 

In our data, it is often detailed which among multiple energy sources is the main one, and which are secondary or supplementary. With this in mind, it is useful to have two specialised sub-relations of `building:isMainlyOperableWith`, namely `building:isOperablyMainlyWith` and `building:isSecondarilyOperableWith`: the former will be used to say that a certain source is the main one, whereas the latter will be used for saying that a certain source is a secondary one.

Suppose that we want to say that a heating runs mainly on natural gas while being supplemented by electricity:

```
ex:heating_system_1 a building:HeatingSystem ;
    building:isMainlyOperableWith building:NaturalGasFlow ;
    building:isSecondarilyOperableWith building:ElectricityFlow .
```
### 2.5 Energy Carrier Flows and Renewables

A renewable energy source or carrier is commonly defined as one that can be replenished at a faster rather than it is consumed. It is important to notice that renewability is not a property of an individual flow, but rather of a type of flows: once an individual flow of wood has been consumed, it has gone; instead, . Therefore, renewability seems to be a property of wood as a type, rather than a property of individual wood flows. With this in mind, we propose to regiment renewability using the meta-classes `building:RenewableClassOfEnergyCarrier` and `building:NonRenewableClassOfEnergyCarrier`. Both will be subclasses of `building:ClassOfEnergyCarrierFlow`, which is the powertype of `building:EnergyCarrierFlow`.

As a result, a source being renewable or not will be represented in terms of higher level instantiation, with axioms like the following:

```
building:NaturalGasFlow a building:NonRenewableClassOfEnergyCarrierFlow .

building:BiodieselFlow a building:RenewableClassOfEnergyCarrierFlow .
```
In the case of electricity, things are more nuanced: electricity per se is neither renewable or non-renewable, but it can be renewable or not depending on the primary source that is used for its generation. With this in mind, we won't have any axiom saying that `building:ElectricityFlow` is renewable or non-renewable, but we will have axioms about of its specific subclasses:

```
building:SolarElectricityFlow a building:RenewableClassOfEnergyCarrierFlow .

building:FossilElectricityFlow a building:NonRenewableClassOfEnergyCarrierFlow .
```

### 2.6 Heating Operations and Emissions

As we have seen in the previous section, one of the main reasons for positing countable units of fuels is that it facilitates the modelling of the events that we are interested in, namely heating operations. With this in mind, I propose to add a dedicated class `building:HeatingSystemOperation`: a heating system operation is an event that consists in a heating system functioning.

Since its definition presupposes a more general concept of an operation, I propose to add the super-class `building:TechnicalSystemOperation` as well:

```
building:TechnicalSystemOperation rdfs:comment "An event that consists in a technical system state functioning" .
```
`building:TechnicalSystemOperation` will be a direct subclass of `ies:Event`; `building:HeatingSystemOperation` will be a subclass of `building:TechnicalSystemOperation`.

Once we have an ontological model of technical system operations, we can easily accommodate emissions among the participants in an operation. Since they also consist of matter travelling in given direction - out of a technical system, into the atmosphere - emissions can also be viewed as flows: therefore, I propose to treat `building:Emission` as a subclass of `ies:Flow`.

Among emissions, we are particularly interested in carbon emissions, since those are the ones with the most negative impact on the environment, and climate change in particular. With this in mind, I propose to add a class `building:CarbonEmission`, which will be a subclass of `buiding:Emission`. Finally, I propose to add specific subclasses for the two most concerning types of carbon emissions: `building:CO2Emission` and `building:MethaneEmission`.

Suppose that we need to say that a heating operation has emitted 6,000 kilograms of CO2 over 2024: we will say that (i) there is a heating operation that occurs over 2024, (ii) there is a CO2 emission that is a participant in that operation, and (iii) that emission has a mass of 6,000 kilograms. More formally:

```
ex:heating_system_1 a building:HeatingSystem ;
    ies:isParticipantIn ex:heating_operation_1 .

ex:heating_operation_1 a building:HeatingOperation ;
    ies:inPeriod ex:year_2024 .

ex:emission_1 a building:CO2Emission ;
    ies:isParticipantIn ex:heating_system_1 .
```


### 2.6 Construction Materials by Classification


In the case of heating systems and their fuelling, we have decided to model countable units of energy sources because it facilitates the modelling of events like operations and emissions. By contrast, in the case of construction materials there is currently no type of event that we need to model. Consequently, a classification-based approach is still preferable because of its simplicity: for specifying the material constitution of walls and roofs, we will simply define classes like `building:BrickWall`, `building:ConcreteWall`, `building:TimberFrameWall`, `building:ClayRoof`, and `building:ConcreteRoof`. These classes group walls and roof according to their material, so they are instances of the meta-classes `building:WallByMaterial` and `building:RoofByMaterial` respectively. For representing the fact that a wall has a certain material composition, we will simply use instantiation statements:

```
ex:wall_1 a building:BrickWall ;
    ies:isPartOf ex:building_1 .

ex:roof_1 a building:ClayRoof ;
    ies:isPartOf ex:building_1 .
```

It is important to keep in mind that walls often consists of multiple layers made of different materials. Until now, we have seen classes that group walls depending on the material used for their core substratum, like `building:BrickWall` and `building:TimberFrameWall`. That being said, it is also good to have classes that groups roofs according to the material used for their exterior cladding, like `building:TimberCladdedWall` and `building:BrickCladdedWall`; these will also be instances of the meta-class `building:RoofByMaterial`. These classes are not mutually dijoint, so if we need to specify, for example, that a wall consists of a steel frame cladded with timber, we can just use multiple instantiation statements:

```
ex:wall_1 a building:SteelFrameWall, building:TimberCladdedWall .
```
In principle we could add specialised meta-classes like `building:RoofByCoreMaterial` and `building:RoofByCladdingMaterial`, which would both be subclasses of `building:RoofByMaterial`. However, it seems that for our current use case we don't need such a level of granularity. 

Together with specific classes like the ones that we have seen until now, it is also useful to have disjunctive classes like `building:BrickOrConcreteOrStoneWall` and `building:ClayOrStoneRoof`, which are intended to map values that are recurrent in our data. More generally, such classes will be useful whenever the information that needs to be modelled is under-specified.


## References 

Arp, R., B. Smith, and A. D. Spear (2015). Building Ontologies with Basic Formal Ontology, MIT Press. 

Nicolas, D. (2024). “The Logic of Mass Expressions”, E. N. Zalta and U. Nodelman (eds.), Stanford Encyclopedia of Philosophy, URL = <https://plato.stanford.edu/entries/logic-massexpress/> 

Steen, M. (2022). “The Metaphysics of Mass Expressions”, E. N. Zalta and U. Nodelman (eds.), Stanford Encyclopedia of Philosophy, URL = <https://plato.stanford.edu/entries/metaphysics-massexpress/> 

 