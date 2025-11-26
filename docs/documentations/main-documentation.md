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

### 1.5 Heating Systems or Heat Production Systems?

Until now, we have only considered the overall strategy underlying the classification-based approach. However, for applying to fuels we need to decide exactly what devices we are going to classify based on their fuelling. In particular, we can decide to treat those as subclasses of building:HeatProductionSystem or rather of `building:HeatingSystem`. The former solution is more granular, because strictly speaking it is not the whole heating system that operates with a given energy source; instead, it is particularly its heat production subsystem, whereas the heat distribution subsystem does not typically rely on an energy source. 

The latter solution is less granular, because it neglects the distinction between a heating system and its subsystem. On the other hand, it has two practical advantages: 

1. Fewer triples are needed to model a particular heating system and its fuelling, because there is no need for modelling the heat production subsystem. 

2. We can elude from the start those cases in which no clear distinction between the broader system and the heat production subsystem is possible. For example, radiant heating systems directly radiate the heat into the serviced space, so they don’t obviously divide into a heat production subsystem and a heat distribution subsystem. Similar considerations apply to portable heaters. 

3. The very distinction between heat production systems and heat distribution systems might be removed from the ontology, hence leaving only a taxonomy of heating systems – that is, an overarching building:HeatingSystem class with various subclasses. This would lead to a further simplification of the heating systems and fuels ontology. 

Ultimately, which of the two variants is the best one is going to depend on the specificities of our use case. If we have no need to model data about heat distribution systems, then the second approach will do. 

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

### 2.4 From an Ontology of Stuff to an Ontology of Portions?

A concern that has been raised about this approach is that the concept of a portion seems ill-defined, or that it does not belong in IES; in other words, it seems like we are avoiding an ill-defined IES pattern – the stuff pattern – for adopting a pattern that in IES is not contemplated in the first place.  

The response to this worry is that portions are not a distinctive type of elements; instead, “portion” is a word that we simply use for referring to individual elements. In particular, the portion-talk is a wording device that we use for constructing a countable class name in those cases in which English only offers an uncountable noun. For example, “wood” is uncountable, so for encompassing individuals wood longs and individual wood chips we use the expression “wood portion”2. Similarly, “water” is uncountable, so for encompassing all amounts of water we use the expression “water portion”. Therefore, what we are proposing here is not an ontology or data modelling pattern in its own right, but merely a nomenclature pattern. 

It is worth stressing that “portion” is not the only word that can be used for forming countable phrases out of uncountable nouns; however, it is overall the most convenient for our use case, because of its high level of abstraction. For example, we talk of wood logs and wood chips, but the words “log” and “chip” only refer to portions with a certain shape and/or size, so they are too specific for many purposes. Similarly, we talk of lumps and heaps only for portions of certain materials, like clay or sand. The word “piece” is also very broad, but is typically used for solid materials: we talk of pieces of wood and pieces of metal, whereas talking of pieces of water and pieces of gas would sound odd. By contrast, “portion” seems maximally general and neutral, since it can be applied to any type of matter and irrespective of the shape. Another similarly general term is “amount”: we can meaningfully talk of amounts of water, amounts of wood, and amounts of natural gas; however, IES already contains the specialised classes ies:AmountOfMoney and ies:AmountOfSubstance, whose names use the term “amount” with different meanings. For this reason, we propose to base this pattern on the word “portion”, rather than “amount”. 

### 2.5 Portion-talk as a Nomenclature Pattern

In conclusion, the portion-talk does not carry any distinctive ontological commitment; instead, it is a phraseology that can help avoid confusions, but is ontologically dispensable. 

If we decide to use the portion-talk systematically, the resulting nomenclature pattern is easy to define. We can formulate the following guideline: 

*Whenever you need to create a class and the corresponding English noun is uncountable, construct the class name by concatenating the word “portion” to the noun – as in the schema :[Noun]Portion*

Since “water”, “wood”, and “natural gas” are uncountable, the corresponding classes will be named `:WaterPortion`, `building:WoodPortion`, and `building:NaturalGasPortion`, in conformance to the guideline above. As we have already seen, we can use more specific terms whenever we need to create a subclass of the portions that have a certain shape and/or size: for this purpose, we simply propose to reuse as much as possible pre-existent countable English words, many of which are of common usage. For example, “log” and “chip” are commonly used for referring to certain portions of wood. Similarly, the word “lump” is often used for referring to large, spatially contiguous portions of coal. 

As an alternative solution, we might decide to stretch ordinary English’s grammar, using terms like “wood” and “water” as countable. For example, we might agree to define a class like `building:Wood`, which will have as instances all the portions or pieces of wood in the universe. Similarly, we might agree to define a class `:Water`, which will have as instances all the individuals amounts or portions of water in the universe. The resulting triples will look along the following lines: 

'''
building:WoodLog rdfs:subClassOf building:Wood . 

ex:wood_1 a building:WoodLog . 

ex:wood_1 a building:Wood . 

ex:heating_system_1 building:isOperableWith building:Wood . 
'''

In fact, sometimes similar wordings are used in relaxed conversations: for example, we might colloquially use the phrase “one butter” for referring to a block or stick of butter3. The main concern with this solution is that ontology users might find this phraseology confusing, because expressions like “two woods” or “three waters” can sound odd or puzzling. Another risk is that these expressions are interpreted as referring to types, hence inferring that “three waters” refers to three different types of water, rather than three individual portions of water. By contrast, expressions like “wood portion” and “water portions” are unequivocally countable. For these reasons, keeping all class names countable is a policy also recommended by influential ontologists (Arp, Smith and Spear 2015). 

### 2.6 Virtues of the Portion-based Approach

The main advantages of this approach over the classification-based approach are the following: 

1. Whenever a heating system is operable with multiple fuels, we can simply link it to multiple fuel types, using the relation `building:isOperableWith`. The same applies if we agree that a built element is made – some intuitive sense – of more than one material. 

2. It is a requirement to specify whether a heating system operates with a renewable or non-renewable energy source. However, some system operates with multiple energy sources, of which some are renewable while others are not. With the portion pattern, we can simply link those to multiple fuels and then specify which of those are renewable or not using dedicated classes like `building:RenewableEnergySource` and `buildin:NonRenewableEnergySource`. 

3. If we a system can operate on multiple fuels and we want to specify the main one, we can simply introduce specialised sub-relations of `building:isOperableWith`, like `building:isOperableMainlyWith` and `building:isOperableSecondarilyWith`. Similar solutions can be adopted if we need to specify to which extent a material makes up a built element: for example, we might decide to have sub-relations like `building:isMadePrimarilyOf` or `building:isMadeMostlyOf`. 

4.This pattern is future-proof, since it can be easily scaled up adding other classes and more specialised relations. 

On the other hand, we have already seen that the greater granularity comes with non-trivial conceptual problems: the relation `building:isMadeOf` is difficult to analyse rigorously, and electricity does not fit easily the model using for fuels. Overall, this approach is significantly more powerful than the classification-based one, but it also brings more conceptual and structural complexity. 

## 3. Patterns Comparison

In this section, we are going to make a summary of the two patterns explored in this document and their respective pros and cons. 

### 3.1 Classification-based Pattern 

Overall strategy: create classes that group heating systems according to their fuelling and built elements according to their material composition; create meta-classes that have those classes as instances. 

Examples of classes: `building:HeatingSystemOperableWithCoal`, `building:HeatingSystemOperableWithNaturalGas`, `building:DualSourceHeatingSystem`, `building:BrickWall`, `building:ConcreteWall`. 

Examples of meta-classes: `building:HeatingSystemByEnergySource`, `building:WallByMaterial`. 

Pros: 

1. Simplicity 

2. Tricky concepts and definitions avoided from the start 

Cons: 

1. Scalability issues 

2. Instability 

3. Likely need for cumbersome, overloaded classes 

4. Risk of combinatorial explosion 

NB an important decision to make is to choose whether to group heating systems or heat production subsystems according to their energy source. 

### 3.2 Portion-based Pattern 

Overall strategy: create classes for different types of fuels and construction materials; use the word “portion” for constructing countable class names; define specialised relations for linking heating systems to their fuel type and built elements to their construction material. 

Examples of classes: `building:CoalPortion`, `building:NaturalGasPortion`, `building:Brick`, `building:ConcretePortion`. 

Examples of relations: `building:isOperableWith`, `building:isMadeOf`. 

Pros: 

1. Greater granularity 

2. Scalability 

3. Expressive power; functional even with multiple fuels and renewables 

Cons: 

1. Greater complexity 

2. A few tricky concepts to address 

 
NB the classes can also be name as in `building:Coal`, `building:NaturalGas`, and `building:Concrete` – provided that we agree to intend them as countable. The class nomenclature gains in elegance, but can sound counter-intuitive. 


## References 

Arp, R., B. Smith, and A. D. Spear (2015). Building Ontologies with Basic Formal Ontology, MIT Press. 

Nicolas, D. (2024). “The Logic of Mass Expressions”, E. N. Zalta and U. Nodelman (eds.), Stanford Encyclopedia of Philosophy, URL = <https://plato.stanford.edu/entries/logic-massexpress/> 

Steen, M. (2022). “The Metaphysics of Mass Expressions”, E. N. Zalta and U. Nodelman (eds.), Stanford Encyclopedia of Philosophy, URL = <https://plato.stanford.edu/entries/metaphysics-massexpress/> 

 