# Fuels and Construction Materials: Overcoming the Taxonomy-Meronomy Duality

The solutions that have been used until now in the ontology of buildings for modelling the fuelling of heating systems and the construction materials of walling and roofing are excessively complex. In particular, the adoption of the stuff pattern (`ies:Stuff`) has led to the co-existence of parallel hierarchies of two types, namely taxonomies and meronomies; this dual hierarchy has significantly complicated the overall structure of the ontology. In this document, we will propose a solution for simplifying the patterns in question. 

## 1. Classification-based Approach

In this section, we will explore a pattern that simply relies on the classification of heating systems and walling and roofing respectively. In the following two sub-sections, we will discuss it in the context of these two use cases. 

### 1.1 Classifying Heating Systems by Fuelling

The minimal requirement for an ontological model of fuels is enabling IES and its domain extensions – particularly the ontology of buildings – to organise information about the energy sources used by the heating systems that service dwellings across the United Kingdom. For meeting such a requirement, we don’t need to define things (`ies:Thing`) that are identified with fuels or fuel types. Instead, the easiest way of meeting the requirement is to define classes that group heating systems - or maybe heat producton systems - according to the energy source with which they can operate. 

For example, we might have classes like `building:HeatingSystemOperableWithMineralFuel`; this will have subclasses like `building:HeatingSystemOperableWithNaturalGas` and `building:HeatingSystemOperableWithCoal`. In addition to classes for specific types fuelling, we can also define broader classes like `building:HeatingSystemOperableWithRenewable`, which will encompass all heating systems that can operate with some renewable energy source.

All classes like the ones above would be instances of the meta-class `building:HeatingSystemByEnergySource`, which will be the class of all the classes that group heat production systems according to the energy source with which they can operate; as such, it will be a subclass of the powertype `building:ClassOfHeatingSystem`. This meta-class would be useful for writing queries that retrieve all the information about the fuelling of one or more heat production systems, as in the select query below: 

'''
prefix building: <http://ies.data.gov.uk/ontology/ies-building1#> 
prefix ies: <http://ies.data.gov.uk/ontology/ies4#> 
prefix ndt: <http://nationaldigitaltwin.gov.uk/ontology/ndt#> 
prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> 
prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> 
 
SELECT ?fuelling_type 
WHERE { 
    ?dwelling building:isHeatedBy ?heating_system . 
    ?dwelling rdf:type building:Dwelling . 
    ?dwelling ies:inLocation ndt:Saffron_Walden . 
    ndt:Saffron_Walden rdf:type building:CivilParish . 
    ?heating_system rdf:type building:HeatingSystem . 
    ?heating_system rdf:type ?fuelling_type . 
    ?fuelling_type rdf:type building:HeatingSystemByEnergySource . 
} 
'''

A query like the one above would return the type of fuelling of all the heating systems used in the dwellings located in Saffron Walden. 

### 1.2 Walling and Roofing Classification

Similarly, the minimal requirement for an ontology model of construction materials is enabling IES and its domain extension to specify the material of instances walling and roofing. As in the case of heating systems and fuels, for meeting such a requirement we don’t need to define things that are identified with construction materials *per se*. Instead, we might simply define classes that groups walling or roofing according to material constitution. For example, we would be adding classes like `building:BrickWalling`, `building:ConcreteWalling`, and `building:ClayRoofing`; these classes will be instances of the meta-classes `building:WallingByMaterial` and `building:RoofingByMaterial`. As in the case of heating systems and fuels, the material of an individual walling of roofing would be specified by stating that it is an instance of a certain class. Here again, these meta-classes would be useful for running select queries like the following: 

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
    ?walling rdf:type ?composition_type . 
    ?composition_type rdf:type building:WallingByMaterial . 
} 
'''

The query above returns the material composition of the walling(s) of the property at 158 Constable Avenue. 

### 1.3 Virtues and Downsides of the Classification-based Approach

The main virtue of the classification-based approach is its simplicity: the ontology itself, the modelling patterns, and the specification of queries are all vastly simplified. That said, this approach also has a few major downsides. First, it can easily lead to very cumbersome, gerrymandered classes. For example, suppose that we want to be able to say that a heating system can operates on multiple energy sources, some of which are renewable: to model such information with the current pattern, we would need a class like `building:HeatingSystemAlsoOperableWithRenewable`. Similarly, consider a heating system that can operate on both electricity and natural gas, but whose main energy source is natural gas: for saying that its main energy source is natural gas, we will need a class like `building:HeatingSystemMainlyOperableWithNaturalGas` – which will be a subclass of `building:HeatingSystemOperableWithNaturalGas`. As one can easily see, these classes and their names can get increasingly cumbersome. 

On a similar note, we face the risk of a combinatorial explosion, since various combinations of energy sources can be employed by heating systems. At some point, we might need classes like `building:HeatingSystemOperableWithElectricityAndNaturalGas`. Overall, the more information needs to be encoded in one class, the more convoluted class names and class definitions get; as a result, triples become increasingly difficult to handle for the ontology users. 

Finally, this approach does not enable us to model certain types of events. For example, it is desirable for us to be able to organise information about emissions, fuel consumption, and energy waste. For such purposes, the approach explored in this section would not be sufficient, because we lack relations for linking heating systems, operations, amounts of fuel, and emissions; therefore, we would need to develop a more expressive ontology that directly refers to energy sources and fuels. 

These limitations are apparent especially for modelling heating systems and their fuelling, whereas a classification-based approach might still be sufficient for modelling the construction materials of walling and roofing. With this in mind, we will now consider an alternative pattern for modelling fuels.

## 2. Modelling Fuels: A Countable Units Approach

An alternative approach consists in modelling fuels as things (`ies:Thing`) on their own right, but adopting an ontological apparatus that is simpler than the one currently in use. As we have seen, the current ontology of fuels is complicated by the co-existence of two hierarchies: (i) a taxonomy of fuel types and (ii) a meronomy of fuels – construed as instances of the IES Common class `ies:Stuff`. In the following sub-sections, we are going to explore this duality more in-depth and then to propose a way of overcoming it.

### 2.1 Mass Terms and the Stuff Pattern

When it comes to modelling fuels, the ontological problems originate from the fact we have to deal with concepts that in ordinary English are expressed with uncountable nouns, such as “coal”, "natural gas", and “wood”. How to interpret these terms – also known as *mass terms* – is an unsolved, controversial problem in philosophical ontology and formal semantics (Steen 2022; Nicolas 2024). IES tries to tackle it using the class `ies:Stuff`, but unfortunately both the class itself and the pattern based on it are currently ill-defined.  

Currently, the ontology of buildings interprets instances of `ies:Stuff` as individual elements, rather than classes: generally, an instance of `ies:Stuff` is the totality of the matter in the universe that has a certain origin or composition. As an example, let’s consider `:Water`. According to the approach currently adopted in the ontology of buildings, (i) `:Water` is an instance of the class `ies:Stuff`, and (ii) is the mereological sum of all the water that exists; in other words, it is not a class, but rather a very large, comprehensive element consisting of all the water in the universe. Given this definition, the water in the Atlantic Ocean or the water contained in a glass will both be parts of `:Water`. 

### 2.2 Stuff Instances and Portions

Since instances of `ies:Stuff` are individual elements rather than classes, their hierarchical organisation is be based on parthood, rather than subclasshood. For example, `:PureWater` will be that part of `:Water` that consists of all the water that occurs free from impurities – or at least has a relatively low density of impurities. Similarly, `building:Anthracite` will be the part of `building:Coal` that consists of carbon by at least 86%. 

However, for various purposes we need to be able to refer to circumscribed, countable portions of, say, coal, natural gas, and wood - for example, for representing the mass of the amount of coal consumed in a given operation. To be able to do that, we would need classes like `building:CoalPortion`, which will have as instances all the portions of coal in the universe; for example, the coal that is burning in my stove and the coal contained in a mine will both be instances of `building:Coal`. Similarly, `building:Wood` will have as instances this wood table, that wood log, or any arbitrarily drawn portion of a tree’s nutrient-conducting tissues. For now, we will provisionally use this portion-talk for referring to countable units of matter that can serve as fuels.

Since these are classes, they are related to each other by subclasshood (`rdfs:subClassOf`), and the resulting hierarchy will be a regular taxonomy, rather than a meronomy. Consequently, more specific classes can be easily accommodated as subclasses of these portion-classes: for example, `building:WoodLog` and `building:WoodChip` will both be subclasses of `building:Wood`; likewise, `building:CoalLump` will be a subclass of `building:CoalPortion`. In both cases, we are grouping portions – of wood and coal respectively – that have a certain shape and/or size. 

At this stage, it should be clear that we have two parallel hierarchies: one based on subclasshood and one based on parthood – that is, a taxonomy and a meronomy.  The taxonomy has as nodes classes of portions, whereas the meronomy has as nodes individual elements – though large-scale, comprehensive ones. Even if the taxonomy and the meronomy are two distinct hierarchies, there is an apparent conceptual connection between the two: intuitively, wood portions are parts of `building:wood`, the total aggregate of wood in the universe; likewise, coal portions are parts of `building:coal`, the total aggregate of coal in the universe. More formally, the instances of the class `building:WoodPortion` are parts of the stuff `building:wood` – which is an individual element, rather than a class. To make these connections explicit in the ontology, we need to use our so-called *ersatz* restrictions, which allows us to replicate the logical expressivity of OWL restrictions. The result will be triples like the following: 

'''
building:WoodPortion ies:eachMemberIsPartOf building:Wood . 

building:ConcretePortion ies:eachMemberIsPartOf building:Concrete . 
'''

In the next few sub-sections, we will see how this apparatus can be simplified.

### 2.3 Getting Rid of Stuff

Until now, the ontology of buildings has employed a dual apparatus consisting of both a taxonomy and a meronomy. However, one wonders whether there is any added value in having a meronomy of stuff instances too. Overall, it seems that everything that can be said by reference to stuff instances can be said – often in a logically simpler form – by reference to portions and classes of portions. For example, any assertion about a local part of wood (`building:Wood`) can be formalised as an assertion about a certain instance of the class `building:WoodPortion`.  

When it comes to heating systems and fuels, our key requirement is to be able to say that a given heating system – or heat production system – is operable with a given type of fuel. This information can be represented using a dedicated relation `building:isOperableWith`, having `ies:TechnicalSystem` as domain and a meta-class like `building:ClassOfFuel` as range; as such, this relation will be using for relating an individual device to a type (i.e. a class) of fuels, like in the following example:  

'''
ex:heating_system_1 building:isOperableWith building:NaturalGasPortion . 
'''

Since in the ontology we normally use classes and taxonomies for organising concepts hierarchically, and since even in this case we can fulfill all our modelling needs with a taxonomy, there is no need to maintain the duality of taxonomy and meronomy. Therefore, a significant simplification of the ontology can be made by just removing the meronomy revolving around the concept of stuff (`ies:Stuff`). A further argument in favour of this simplification is that IES’s stuff pattern is currently ill-defined, so we don’t know whether the way in which we have been using it is the one originally intended by the developers of IES Common. 

### 2.4 From Portions in General to Flows

We have seen that positing circumscribed, countable units of fuels has various advantages over introducing classes that group heating systems according to their fuelling, and we have temporarily called those units "portions"; in fact, authoritative works on ontology design methodology recommend using countable concepts and expressions whenever possible (Arp, Smith & Spear 2015). That being said, for meeting our current requirements there is no need for modelling portions or amounts of fuels in general: instead, we only need to focus on the countable units that are involved in the operations of heating systems. With this in mind, the countable units of fuels that we are concerned with can be viewed as *flows*. The concept of a flow has already been regimented with the class `ies:Flow`, which has been target of dedicated ontology work in the past. With this in mind, a model of fuels revolving around the concept of a flow is already on solid foundations. Flows are currently defined in the following way:

```
ies:Flow rdfs:comment "A state that is the matter, energy or signal that crosses a surface or passes along a path" .
```
Given this definition, the extent of, say, coal or natural gas that is fed into a heating system also qualifies as a flow, since it consists of matter that travels along a certain path. With this in mind, we can introduce the class `building:EnergyCarrierFlow`, which will be a subclass of `ies:Flow`. The concept of a flow also makes it easy to deal with electricity: while constructing a general ontology of electricity is very problematic, it is much easier to define what an electricity flow is in particular; electricity flows will simply consist of electrons that travel along a certain path, and thus they fit our pre-existing definition of a flow.

For saying that a heating system can operate with a given source, we propose to use a specialised relation `building:isOperableWith`. It is worth stressing that this relation does not specify the energy source on which a heating system is actually operating at any given time, but only one of the sources on which it *can* operate. Since the concept of operability has a broad scope, we propose to identify its domain with `building:TechnicalSystem`, rather than `building:HeatingSystem` in particular; its range will be the powertype class `building:ClassOfEnergyCarrierFlow`, since a heating system is not operable with any individual flow, but rather with a certain type of flows.

Overall, we propose to construct a taxonomy of energy carrier flows. Some obvious classes in the taxonomy will be `building:NaturalGasFlow`, `building:CoalFlow`, `building:BiofuelFlow`, and `building:ElectricityFlow`, as well as more specific subclasses like `building:AnthraciteFlow` and `building:Biodiesel`. Besides these classes, it is also useful to have the broad, overarching class `building:MineralFuelFlow`, which is needed when the information that we have to model is under-specified. All of these will be direct or indirect subclasses of `building:EnergyCarrierFlow`.

Sources like solar energy and wind energy are to be handle differently, since they are not directly involved in heating systems operations. Instead, they are primary energy sources that are used for generating electricity - which is then used for powering heating systems. With this in mind, we propose to define various subclasses of `building:ElectricityFlow`, which will differ depending on the primary source that is used for the generation of the electricity flow: as a result, we will have classes like `building:SolarElectricityFlow`, `building:HydroElectricityFlow`, and `building:FossilElectricityFlow`. 

### 2.5 Main Fuels and Secondary Fuels

In our data, it is often detailed which among multiple energy sources is the main one, and which are secondary or supplementary. With this in mind, it is useful to have two specialised sub-relations of `building:isOperableWith`, namely `building:isMainlyOperableWith` and `building:isSecondarilyOperableWith`: the former will be used to say that a certain source is the main one, whereas the latter will be used for saying that a certain source is a secondary one.

Suppose that we want to say that a heating runs mainly on natural gas while being supplemented by electricity:

```
ex:heating_system_1 a building:HeatingSystem ;
    building:isMainlyOperableWith building:NaturalGasFlow ;
    building:isSecondarilyOperableWith building:ElectricityFlow .
```

### 2.6 Renewables

A key requirement for our use case is to be able to represent whether an energy source is renewable or not. To meet ths requirement, we propose to introduce the classes `building:RenewableEnergyCarrier` and `building:NonRenewableEnergyCarrier`; in addition to these two, it is also useful to have `building:PartlyRenewableEnergyCarrier`, for those fuels that consists of a mixture of substances of which some are renewable and some non-renewable, like B30K. These three will be direct subclasses of `building:EnergyCarrierFlow`.

Consequently, a source being renewable or not will be represented in terms of subclasshood, with axioms like the following:

```
building:NaturalGasFlow rdfs:subClassOf building:NonRenewableEnergyCarrierFlow .

building:BiodieselFlow rdfs:subClassOf building:RenewableEnergyCarrierFlow .
```
In the case of electricity, things are more nuanced: electricity per se is neither renewable or non-renewable, but it can be renewable or not depending on the primary source that is used for its generation. With this in mind, we won't have any axiom stating that `building:ElectricityFlow` is a subclass of `building:RenewableEnergyCarrier` or `building:NonRenewableEnergyCarrier`; instead, we will have axioms about of its specific subclasses:

```
building:SolarElectricityFlow rdfs:subClassOf building:RenewableEnergyCarrierFlow .

building:FossilElectricityFlow rdfs:subClassOf building:NonRenewableEnergyCarrierFlow .
```

### 2.7 Heating Operations and Their Emissions

As we have seen in the previous section, one of the main reasons for positing countable units of fuels is that it facilitates the modelling of a type of events that we are interested in, namely heating operations. With this in mind, we propose to add a dedicated class `building:HeatingSystemOperation`: a heating system operation is an event that consists in a heating system functioning.

Since its definition presupposes a more general concept of an operation, we also propose to add the super-class `building:TechnicalSystemOperation`, which will encompass all events that consist in a heating system functioning. `building:TechnicalSystemOperation` will be a direct subclass of `ies:Event`, whereas `building:HeatingSystemOperation` will be a subclass of `building:TechnicalSystemOperation`.

Once we have an ontological model of technical system operations, we can easily accommodate emissions among the participants in an operation. Since they consist of matter travelling in given direction - out of a technical system, into the atmosphere - emissions can be viewed as flows: therefore, we propose to treat `building:Emission` as a subclass of `ies:Flow`.

Among emissions, we are particularly interested in greenhouse gases emissions and in carbon emissions, since those are the ones that contribute the most to climate change. With this in mind, we propose to add the classes `building:GreenhouseGasEmission` and `building:CarbonEmission`. These two classes have a significant overlap, but none of the two is a subclass of the other: for example, carbon monoxide (CO) is a carbon-based gas but not a greenhouse gas, whereas water vapour is a greenhouse gas yet contains no carbon; with this in mind, we propose to model both `building:GreenhouseGasEmission` and `building:CarbonEmission` as direct subclasses of `building:Emission`. Finally, we will have specific subclasses for the two most concerning types of gases: `building:CO2Emission` and `building:MethaneEmission`.

Suppose that we need to say that a heating operation has emitted 6,000 kilograms of CO2 over 2024: we will say that (i) there is a heating operation that occurs over 2024, (ii) there is a CO2 emission that is a participant in that operation, and (iii) that emission has a mass of 6,000 kilograms; more formally:

```
ex:heating_system_1 a building:HeatingSystem ;
    ies:isParticipantIn ex:heating_operation_1 .

ex:heating_operation_1 a building:HeatingOperation ;
    ies:inPeriod ex:year_2024 .

ex:emission_1 a building:CO2Emission ;
    ies:isParticipantIn ex:heating_system_1 .

ex:Emission a ex:Mass_6000_kgs .

ex:Mass_6000_kgs a ies:Mass ;
    qudt:hasUnit unit:KiloGM ;
    qudt:value "6000"^^xsd:double .
```

## 3. Classifying Walling and Roofing by Material

In the case of heating systems and their fuelling, we have decided to model countable units of energy sources because it facilitates the modelling of events like operations and emissions. By contrast, in the case of construction materials there is currently no type of events that we need to model. Consequently, a classification-based approach is still preferable because of its simplicity: for specifying the material constitution of walling(s) and roofing(s), we will simply define classes like `building:BrickWalling`, `building:ConcreteWalling`, `building:TimberFrameWalling`, `building:ClayRoofing`, and `building:ConcreteRoofing`. These classes group instances of walling and roofing according to their material, so they are instances of the meta-classes `building:WallingByMaterial` and `building:RoofingByMaterial` respectively. For representing the fact that a wall has a certain material composition, we will simply use instantiation statements:

```
ex:walling_1 a building:BrickWalling ;
    ies:isPartOf ex:building_1 .

ex:roofing_1 a building:ClayRoofing ;
    ies:isPartOf ex:building_1 .
```

It is important to keep in mind that walling often consists of multiple layers made of different materials. Until now, we have seen classes that group instances of walling depending on the material used for their core substratum, like `building:BrickWalling` and `building:TimberFrameWalling`. That being said, it is also good to have classes that group instances of walling according to the material used for their exterior cladding, like `building:TimberCladdedWalling` and `building:BrickCladdedWalling`; these will also be instances of the meta-class `building:WallingByMaterial`. These classes are not mutually dijoint, so if we need to specify, for example, that a walling consists of a steel frame cladded with timber, we can just use multiple instantiation statements:

```
ex:walling_1 a building:SteelFrameWalling, building:TimberCladdedWalling .
```
In principle we could add specialised meta-classes like `building:WallingByCoreMaterial` and `building:WallingByCladdingMaterial`, which would both be subclasses of `building:WallingByMaterial`; However, for our current use case we probably don't need such a level of granularity. 

Together with specific classes like the ones that we have seen until now, it is also useful to have disjunctive classes like `building:BrickOrConcreteOrStoneWalling` and `building:ClayOrStoneRoofing`, which are intended to map values that are recurrent in our data. More generally, such classes will be useful whenever the information that needs to be modelled is under-specified.


## References 

Arp, R., B. Smith, and A. D. Spear (2015). Building Ontologies with Basic Formal Ontology, MIT Press. 

Nicolas, D. (2024). “The Logic of Mass Expressions”, E. N. Zalta and U. Nodelman (eds.), Stanford Encyclopedia of Philosophy, URL = <https://plato.stanford.edu/entries/logic-massexpress/> 

Steen, M. (2022). “The Metaphysics of Mass Expressions”, E. N. Zalta and U. Nodelman (eds.), Stanford Encyclopedia of Philosophy, URL = <https://plato.stanford.edu/entries/metaphysics-massexpress/> 

 