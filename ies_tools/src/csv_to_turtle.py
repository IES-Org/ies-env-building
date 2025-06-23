#!/usr/bin/env python3
"""
CSV to Turtle RDF Converter for Building Energy Performance Data

This script converts CSV data about building energy performance into Turtle RDF format
that conforms to the IES building ontology.

Usage:
    python csv_to_turtle.py [input.csv] [output.ttl]

    - If input.csv is not provided, reads from stdin or uses example data
    - If output.ttl is not provided, writes to stdout
"""

import csv
import re
import uuid
from datetime import datetime
from dateutil.relativedelta import relativedelta
import io
import sys


def generate_uid():
    """Generate a unique identifier for RDF entities."""
    return str(uuid.uuid4())[:8]


def clean_field(value):
    """Clean and normalize field values from CSV."""
    if value is None or value == '':
        return None
    # Remove parentheses and their contents from values like "FuelBills(£/yr)"
    value = re.sub(r'\([^)]*\)', '', value)
    return value.strip()


def format_turtle_value(value, data_type=None):
    """Format values for Turtle syntax with appropriate data types."""
    if value is None or value == '':
        return None

    # Handle different data types
    if data_type == 'string':
        return f'"{value}"'
    elif data_type == 'float':
        try:
            # Try to convert to float
            float_value = float(value)
            return f'{float_value}'
        except (ValueError, TypeError):
            return f'"{value}"'
    elif data_type == 'integer':
        try:
            # Try to convert to integer
            int_value = int(value)
            return f'{int_value}'
        except (ValueError, TypeError):
            return f'"{value}"'
    elif data_type == 'date':
        # Format date as ISO 8601
        return f'iso8601:{value}'
    else:
        # Default string formatting
        return f'"{value}"'


def generate_address_entity(address, postcode, id_prefix):
    """Generate Turtle triples for address information."""
    address_parts = address.split(',')
    first_line = address_parts[0].strip() if address_parts else ""

    triples = f"""
ex:{id_prefix}_Address a ies:FirstLineOfAddress ;
    rdfs:label "{first_line}" ;
    ies:representationValue "{first_line}" .

ex:PCODE_{postcode.replace(' ', '_')} a ies:PostalCode ;
    rdfs:label "{postcode}" ;
    ies:representationValue "{postcode}" .
"""
    return triples


def generate_location_entity(address, id_prefix):
    """Generate Turtle triples for location information."""
    address_parts = address.split(',')
    location_name = ""

    # Try to extract location from address (after first part)
    if len(address_parts) > 2:
        location_name = ", ".join([part.strip() for part in address_parts[1:-1]])
    elif len(address_parts) > 1:
        location_name = address_parts[1].strip()
    else:
        location_name = "Unknown Location"

    triples = f"""
ex:LOC_{id_prefix} a building:AddressableLocation ;
    rdfs:label "{location_name}" .
"""
    return triples


def get_constructed_period(age_band):
    """Convert construction age band to period start and end years."""
    if age_band == "1900-1929":
        return ("1900-01-01", "1929-12-31")
    elif age_band == "1983-1990":
        return ("1983-01-01", "1990-12-31")
    elif age_band == "2003-2007":
        return ("2003-01-01", "2007-12-31")
    else:
        # Default for unknown periods
        return ("1900-01-01", "2000-12-31")


def get_epc_validity(lodgement_date):
    """Calculate EPC validity period (10 years from lodgement date)."""
    try:
        start_date = datetime.strptime(lodgement_date, "%Y-%m-%d")
        end_date = start_date + relativedelta(years=10, days=-1)
        return (lodgement_date, end_date.strftime("%Y-%m-%d"))
    except (ValueError, TypeError):
        # Default validity period if date parsing fails
        return (lodgement_date, "2030-01-01")


def get_epc_rating_band(sap_rating):
    """Convert SAP rating to EPC band letter."""
    try:
        rating = float(sap_rating)
        if rating >= 92:
            return "A"
        elif rating >= 81:
            return "B"
        elif rating >= 69:
            return "C"
        elif rating >= 55:
            return "D"
        elif rating >= 39:
            return "E"
        elif rating >= 21:
            return "F"
        else:
            return "G"
    except (ValueError, TypeError):
        return "Unknown"


def get_insulation_thickness(thickness):
    """Map insulation thickness to ontology classes."""
    if thickness == "100mm":
        return "100mm_Insulation"
    elif thickness == "200mm":
        return "200mm_Insulation"
    elif thickness == "0mm":
        return "0mm_Insulation"
    else:
        return "NoInsulationInRoof"


def map_property_type(property_type):
    """Map property type to ontology classes."""
    if property_type == "House":
        return "House"
    elif property_type == "Flat":
        return "Flat"
    elif property_type == "Bungalow":
        return "Bungalow"
    elif property_type == "Maisonette":
        return "Maisonette"
    else:
        return "Other"


def map_built_form(built_form):
    """Map built form to ontology classes."""
    if built_form == "Detached":
        return "Detached"
    elif built_form == "Semi-Detached":
        return "SemiDetached"
    elif built_form == "Mid-Terrace":
        return "MidTerrace"
    elif built_form == "End-Terrace":
        return "EndOfTerrace"
    else:
        return "Detached"  # Default


def map_wall_construction(construction):
    """Map wall construction to ontology classes."""
    if construction == "Cavity" or construction == "CavityWall":
        return "CavityWall"
    elif construction == "Solid Brick":
        return "SolidBrick"
    elif construction == "Timber Frame":
        return "TimberFrame"
    elif construction == "System Built":
        return "SystemBuilt"
    else:
        return "CavityWall"  # Default


def map_roof_construction(construction):
    """Map roof construction to ontology classes."""
    if construction == "Pitched":
        return "PitchedRoof"
    elif construction == "Flat":
        return "FlatRoof"
    elif construction == "Thatched":
        return "ThatchedRoof"
    else:
        return "PitchedRoof"  # Default


def map_glazing_type(glazing):
    """Map glazing type to ontology classes."""
    if glazing == "DoubleGlazingAfter2002":
        return "DoubleGlazingAfter2002"
    elif glazing == "DoubleGlazingBefore2002":
        return "DoubleGlazingBefore2002"
    elif glazing == "DoubleGlazing":
        return "DoubleGlazing"
    elif glazing == "SingleGlazing":
        return "SingleGlazing"
    elif glazing == "SecondaryGlazing":
        return "SecondaryGlazing"
    elif glazing == "TripleGlazing":
        return "TripleGlazing"
    else:
        return "DoubleGlazing"  # Default


def map_floor_construction(construction):
    """Map floor construction to ontology classes."""
    if construction == "Suspended":
        return "Suspended"
    elif construction == "Solid":
        return "Solid"
    else:
        return "Suspended"  # Default


def map_ventilation(ventilation):
    """Map ventilation to ontology classes."""
    if ventilation == "Natural":
        return "NaturalVentilation"
    elif ventilation == "Mechanical Extract":
        return "MechanicalExtractOnly"
    elif ventilation == "Mechanical Supply and Extract":
        return "MechanicalSupplyAndExtract"
    else:
        return "NaturalVentilation"  # Default


def map_heating_system(main_heating_category, main_fuel_type):
    """Map heating system to ontology classes."""
    if main_heating_category == "BoilerRadiatorsMainsGas":
        return ("CentralHeatingSystem", "BoilerHeatProductionSystem", "NaturalFuelGas",
                "RadiatorHydronicHeatDistributionSystem")
    elif main_heating_category == "ElectricHeaters":
        return ("HeatingSystem", "ElectricHeatProductionSystem", "Electricity", None)
    else:
        return ("HeatingSystem", "HeatProductionSystem", "EnergySource", None)


def generate_common_resources():
    """Generate common resources needed across all properties."""
    return """
# Common resources
ex:GBP a ies:Currency ;
    rdfs:label "British Pound Sterling" .

ex:TypicalYear a building:NormalCalendarYear ;
    rdfs:label "Typical Year" .
"""


def generate_turtle_for_property(row, row_index):
    """Generate Turtle RDF for a single property from CSV row."""
    # Clean up row data and prepare identifiers
    property_id = f"PROPERTY_{row_index}"
    id_prefix = f"{row_index}_{generate_uid()}"

    # Extract key property data
    lmk_key = clean_field(row.get('LMK_KEY', ''))
    uprn = clean_field(row.get('UPRN', ''))
    udprn = clean_field(row.get('UDPRN', ''))
    address = clean_field(row.get('Address', ''))
    postcode = clean_field(row.get('Postcode', ''))
    property_type = clean_field(row.get('PropertyType', ''))
    construction_age = clean_field(row.get('ConstructionAgeBand', ''))
    built_form = clean_field(row.get('BuiltForm', ''))
    floor_area = clean_field(row.get('TotalFloorArea', ''))
    env_impact_rating = clean_field(row.get('EnvironmentalImpactRating', ''))
    sap_rating = clean_field(row.get('SAPRating', ''))
    sap_band = clean_field(row.get('SAPBand', ''))
    lodgement_date = clean_field(row.get('LodgementDate', ''))

    # Building elements
    wall_construction = map_wall_construction(clean_field(row.get('WallConstruction', '')))
    wall_insulation = "InsulatedWall" if clean_field(
        row.get('WallInsulationType', '')) == "Insulated" else "NoInsulationInWall"

    roof_construction = map_roof_construction(clean_field(row.get('RoofConstruction', '')))
    roof_insulation_location = "LoftInsulation" if clean_field(
        row.get('RoofInsulationLocation', '')) == "LoftInsulation" else "NoInsulationInRoof"
    roof_insulation_thickness = get_insulation_thickness(clean_field(row.get('RoofInsulationThickness', '')))

    floor_construction = map_floor_construction(clean_field(row.get('FloorConstruction', '')))
    floor_insulation = "InsulatedFloor" if clean_field(
        row.get('FloorInsulation', '')) == "Insulated" else "NoInsulationInFloor"

    glazing_type = map_glazing_type(clean_field(row.get('MultipleGlazingType', '')))
    open_fireplaces = clean_field(row.get('OpenFireplacesCount', '0'))
    ventilation = map_ventilation(clean_field(row.get('Ventilation', '')))

    # Energy and heating
    co2_emissions = clean_field(row.get('tCO2', ''))
    heating_cost = clean_field(row.get('HeatingCost(£/yr)', ''))
    water_heating_cost = clean_field(row.get('WaterHeatingCost(£/yr)', ''))
    lighting_cost = clean_field(row.get('LightingCost(£/yr)', ''))

    # Heating system
    main_heating_category = clean_field(row.get('MainHeatingCategory', ''))
    main_fuel_type = clean_field(row.get('MainFuelType', ''))
    heating_system_info = map_heating_system(main_heating_category, main_fuel_type)

    # Certificate type
    certificate_type = clean_field(row.get('CertificateType', 'domestic'))

    # Generate validity period
    validity_period = get_epc_validity(lodgement_date)

    # Determine EPC band
    epc_band = get_epc_rating_band(sap_rating)

    # Start building the Turtle RDF
    turtle_content = f"""# === Property: {address} ===\n"""

    # Identifier section
    if uprn:
        turtle_content += f"""
ex:UPRN_{uprn} a building:UPRN ;
    rdfs:label "{uprn}" ;
    ies:representationValue "{uprn}" .
"""
    elif udprn:
        turtle_content += f"""
ex:UDPRN_{udprn} a building:UDPRN ;
    rdfs:label "{udprn}" ;
    ies:representationValue "{udprn}" .
"""

    # Property entity
    short_address = address.split(',')[0].strip() if address else f"Property_{row_index}"
    turtle_content += f"""
ex:{property_id} a building:StructureUnit ;
    rdfs:label "{address}" ;
    ies:inLocation ex:LOC_{id_prefix} ;
"""
    if uprn:
        turtle_content += f"""    ies:isIdentifiedBy ex:UPRN_{uprn},
        ex:PCODE_{postcode.replace(' ', '_')},
        ex:{id_prefix}_Address .\n"""
    elif udprn:
        turtle_content += f"""    ies:isIdentifiedBy ex:UDPRN_{udprn},
        ex:PCODE_{postcode.replace(' ', '_')},
        ex:{id_prefix}_Address .\n"""
    else:
        turtle_content += f"""    ies:isIdentifiedBy ex:PCODE_{postcode.replace(' ', '_')},
        ex:{id_prefix}_Address .\n"""

    # Add address and location information
    turtle_content += generate_address_entity(address, postcode, id_prefix)
    turtle_content += generate_location_entity(address, id_prefix)

    # Skip remaining detailed mapping for non-domestic properties
    if certificate_type.lower() != 'domestic':
        turtle_content += f"""
# EPC Assessment and Results for non-domestic property
ex:EPC_Assessment_{id_prefix} a building:EPCAssessment ;
    rdfs:label "Energy performance assessment of {short_address}" ;
    building:assessedStateForEnergyPerformance ex:{property_id}_STATE_{lodgement_date[:4]} .

ex:EPC_Result_{id_prefix} a building:EnergyPerformanceAssessmentResult ;
    rdfs:label "Result of the assessment of {short_address}" ;
    building:lodgementDate iso8601:{lodgement_date} ;
    ies:isParticipantIn ex:EPC_Assessment_{id_prefix} .

ex:EPC_{id_prefix} a building:UKNonDomesticEPC ;
    rdfs:label "EPC certificate for {short_address}" ;
    ies:isIdentifiedBy [
        a building:UK_EPC_Identifier ;
        ies:representationValue "{lmk_key}"
    ] .

ex:EPC_Validity_{id_prefix} a building:EPCValidity ;
    building:isValidPeriodOf ex:EPC_{id_prefix} ;
    ies:isStartOf iso8601:{validity_period[0]} ;
    ies:isEndOf iso8601:{validity_period[1]} .

iso8601:{validity_period[0]} a ies:ParticularPeriod ;
    rdfs:label "{validity_period[0]}" .

iso8601:{validity_period[1]} a ies:ParticularPeriod ;
    rdfs:label "{validity_period[1]}" .

# Property state at assessment time
ex:{property_id}_STATE_{lodgement_date[:4]} a building:StructureUnitState ;
    rdfs:label "State of {short_address} at time of EPC assessment" ;
    ies:isStateOf ex:{property_id} .

# Property type assessment
ex:EV_PropertyType_{id_prefix} a building:DetermineStructureUnitType ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance [
        a building:Other ;
        ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
        ies:isStateOf ex:{property_id}
    ] .

ex:EV_MainPurposeOfUse_{id_prefix} a building:DetermineMainPurposeOfUse ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance [
        a building:Commercial ;
        ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
        ies:isStateOf ex:{property_id}
    ] .
"""
        return turtle_content

    # For domestic properties, generate detailed mapping
    turtle_content += f"""
# EPC Assessment and Results
ex:EPC_Assessment_{id_prefix} a building:EPCAssessment ;
    rdfs:label "Energy performance assessment of {short_address}" ;
    building:assessedStateForEnergyPerformance ex:{property_id}_STATE_{lodgement_date[:4]} .

ex:EPC_Result_{id_prefix} a building:EnergyPerformanceAssessmentResult ;
    rdfs:label "Result of the assessment of {short_address}" ;
    building:lodgementDate iso8601:{lodgement_date} ;
    ies:isParticipantIn ex:EPC_Assessment_{id_prefix} .

ex:EPC_{id_prefix} a building:UK_DOM_EPC_{epc_band} ;
    rdfs:label "EPC certificate for {short_address}" ;
    ies:isIdentifiedBy [
        a building:UK_EPC_Identifier ;
        ies:representationValue "{lmk_key}"
    ] .

ex:EPC_Validity_{id_prefix} a building:EPCValidity ;
    building:isValidPeriodOf ex:EPC_{id_prefix} ;
    ies:isStartOf iso8601:{validity_period[0]} ;
    ies:isEndOf iso8601:{validity_period[1]} .

iso8601:{validity_period[0]} a ies:ParticularPeriod ;
    rdfs:label "{validity_period[0]}" .

iso8601:{validity_period[1]} a ies:ParticularPeriod ;
    rdfs:label "{validity_period[1]}" .

# Property state at assessment time
ex:{property_id}_STATE_{lodgement_date[:4]} a building:StructureUnitState ;
    rdfs:label "State of {short_address} at time of EPC assessment" ;
    ies:isStateOf ex:{property_id} .

# Property type, construction age and built form assessments
ex:EV_PropertyType_{id_prefix} a building:DetermineStructureUnitType ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance [
        a building:{map_property_type(property_type)} ;
        ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
        ies:isStateOf ex:{property_id}
    ] .
"""

    # Construction Age Band
    if construction_age:
        period_dates = get_constructed_period(construction_age)
        turtle_content += f"""
ex:P_{construction_age.replace('-', '_')} a building:ConstructedInPeriod ;
    rdfs:label "{construction_age}" ;
    ies:startsIn iso8601:{period_dates[0]} ;
    ies:endsIn iso8601:{period_dates[1]} .

iso8601:{period_dates[0]} a ies:ParticularPeriod .
iso8601:{period_dates[1]} a ies:ParticularPeriod .

ex:EV_ConstructionAge_{id_prefix} a building:DetermineConstructionAgeBand ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance [
        a building:ConstructedState ;
        ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
        ies:inPeriod ex:P_{construction_age.replace('-', '_')}
    ] .
"""

    # Built Form
    if built_form:
        turtle_content += f"""
ex:EV_BuiltForm_{id_prefix} a building:DetermineBuiltForm ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance [
        a building:{map_built_form(built_form)} ;
        ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
        ies:isStateOf ex:{property_id}
    ] .
"""

    # Floor Area
    if floor_area:
        turtle_content += f"""
# Floor area assessment
ex:EV_FloorArea_{id_prefix} a building:DetermineTotalFloorArea ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance [
        a building:FloorState ;
        ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
        ies:hasCharacteristic [ 
            a building:FloorArea ;
            ies:hasQuantity [ 
                a qudt:Quantity ;
                qudt:hasQuantityKind quantitykind:Area ;
                qudt:unit unit:M2 ;
                qudt:value {floor_area}
            ] 
        ]
    ] .
"""

    # Ventilation
    turtle_content += f"""
# Ventilation assessment
ex:EV_Ventilation_{id_prefix} a building:DetermineTypeOfVentilation ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance [
        a building:{ventilation} ;
        ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
        ies:isStateOf ex:{property_id}
    ] .
"""

    # Wall Construction and Insulation
    turtle_content += f"""
# Wall construction and insulation assessments
ex:EV_WallConstruction_{id_prefix} a building:AssessWallConstruction ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance ex:AllWallsAt{id_prefix}_{wall_construction} .

ex:AllWalls_{id_prefix} a building:AllAssessedWall ;
    ies:isPartOf ex:{property_id} .

ex:AllWallsAt{id_prefix}_{wall_construction} a building:AllAssessedWall, building:{wall_construction} ;
    ies:isStateOf ex:AllWalls_{id_prefix} ;
    ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} .

ex:EV_WallInsulation_{id_prefix} a building:AssessWallInsulation ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance ex:AllWallsAt{id_prefix}_{wall_insulation} .

ex:AllWallsAt{id_prefix}_{wall_insulation} a building:AllAssessedWall, building:{wall_insulation} ;
    ies:isStateOf ex:AllWalls_{id_prefix} ;
    ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} .
"""

    # Floor Construction and Insulation
    turtle_content += f"""
# Floor construction and insulation assessments
ex:EV_FloorConstruction_{id_prefix} a building:AssessFloorConstruction ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance ex:AllFloorsAt{id_prefix}_{floor_construction} .

ex:AllFloors_{id_prefix} a building:AllAssessedFloor ;
    ies:isPartOf ex:{property_id} .

ex:AllFloorsAt{id_prefix}_{floor_construction} a building:AllAssessedFloor, building:{floor_construction} ;
    ies:isStateOf ex:AllFloors_{id_prefix} ;
    ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} .

ex:EV_FloorInsulation_{id_prefix} a building:AssessFloorInsulation ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance ex:AllFloorsAt{id_prefix}_{floor_insulation} .

ex:AllFloorsAt{id_prefix}_{floor_insulation} a building:AllAssessedFloor, building:{floor_insulation} ;
    ies:isStateOf ex:AllFloors_{id_prefix} ;
    ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} .
"""

    # Roof Construction and Insulation
    turtle_content += f"""
# Roof construction and insulation assessments
ex:EV_RoofConstruction_{id_prefix} a building:AssessRoofConstruction ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance ex:AllRoofsAt{id_prefix}_{roof_construction} .

ex:AllRoofs_{id_prefix} a building:AllAssessedRoof ;
    ies:isPartOf ex:{property_id} .

ex:AllRoofsAt{id_prefix}_{roof_construction} a building:AllAssessedRoof, building:{roof_construction} ;
    ies:isStateOf ex:AllRoofs_{id_prefix} ;
    ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} .

ex:EV_RoofInsulationLocation_{id_prefix} a building:DetermineRoofInsulationLocation ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance ex:AllRoofsAt{id_prefix}_{roof_insulation_location} .

ex:AllRoofsAt{id_prefix}_{roof_insulation_location} a building:AllAssessedRoof, building:{roof_insulation_location} ;
    ies:isStateOf ex:AllRoofs_{id_prefix} ;
    ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} .

ex:EV_RoofInsulationThickness_{id_prefix} a building:AssessRoofInsulationThickness ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance ex:AllRoofsAt{id_prefix}_{roof_insulation_thickness} .

ex:AllRoofsAt{id_prefix}_{roof_insulation_thickness} a building:AllAssessedRoof, building:{roof_insulation_thickness} ;
    ies:isStateOf ex:AllRoofs_{id_prefix} ;
    ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} .
"""

    # Windows
    turtle_content += f"""
# Windows
ex:EV_WindowInsulation_{id_prefix} a building:AssessWindowInsulation ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance ex:AllWindowsAt{id_prefix}_{glazing_type} .

ex:AllWindows_{id_prefix} a building:AllAssessedWindows ;
    ies:isPartOf ex:{property_id} .

ex:AllWindowsAt{id_prefix}_{glazing_type} a building:AllAssessedWindows, building:{glazing_type} ;
    ies:isStateOf ex:AllWindows_{id_prefix} ;
    ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} .
"""

    # Fireplaces
    turtle_content += f"""
# Fireplaces
ex:EV_OpenFireplaces_{id_prefix} a building:CountNumberOfOpenFireplaces ;
    ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
    building:assessedStateForEnergyPerformance ex:{"NoOpenFireplaces" if float(open_fireplaces or 0) == 0 else "OpenFireplaces"}_{id_prefix} .

ex:AllOpenFireplaces_{id_prefix} a building:AllOpenFireplacesInAStructureUnit ;
    ies:isPartOf ex:{property_id} .

ex:{"NoOpenFireplaces" if float(open_fireplaces or 0) == 0 else "OpenFireplaces"}_{id_prefix} a building:AllOpenFireplacesInAStructureUnit ;
    ies:isStateOf ex:AllOpenFireplaces_{id_prefix} ;
    ies:finiteMembershipCount {open_fireplaces or 0} .
"""

    # Heating System
    heating_system_class, heat_production_class, fuel_class, distribution_class = heating_system_info
    turtle_content += f"""
    # Heating system
    ex:EV_HeatingSystem_{id_prefix} a building:DescribeHeatingSystem ;
        ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
        building:assessedStateForEnergyPerformance [
            a building:StructureUnitState ;
            ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
            building:isHeatedBy ex:HS_{id_prefix}
        ] .

    ex:HS_{id_prefix} a building:{heating_system_class} ;
        building:isEquipmentOfStructureUnitOrSpace ex:{property_id} .
    """

    if heat_production_class:
        turtle_content += f"""
    ex:HeatProduction_{id_prefix} a building:{heat_production_class} ;
        building:isOperableWithFuel building:{fuel_class} ;
        ies:isPartOf ex:HS_{id_prefix} .
    """

    if distribution_class:
        turtle_content += f"""
    ex:Distribution_{id_prefix} a building:{distribution_class} ;
        ies:isPartOf ex:HS_{id_prefix} .
    """

    # Main heating control
    main_heating_control = clean_field(row.get('MainHeatingControl', ''))
    if main_heating_control:
        # Use the default control code 2106 if available
        turtle_content += f"""
    ex:CtrlCode_{main_heating_control}_{id_prefix} a building:UKCtrl_2106 ;
        ies:isPartOf ex:HS_{id_prefix} .
    """

    # Environmental Impact and SAP ratings
    if env_impact_rating:
        turtle_content += f"""
    # Environmental impact and SAP ratings
    ex:EV_EnvironmentalImpact_{id_prefix} a building:EnvironmentalImpactRatingCalculation ;
        ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
        building:assessedStateForEnergyPerformance [
            a building:EnvironmentalImpactRating ;
            ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
            ies:isStateOf ex:{property_id} ;
            ies:allHaveCharacteristic [
                a building:EnvironmentalImpactRatingValue ;
                ies:hasValue [
                    a ies:MeasureValue ;
                    ies:representationValue {env_impact_rating}
                ]
            ]
        ] .
    """

    if sap_rating:
        turtle_content += f"""
    ex:EV_SAPRating_{id_prefix} a building:SAPRatingCalculation ;
        ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
        building:assessedStateForEnergyPerformance [
            a building:SAPRating ;
            ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
            ies:isStateOf ex:{property_id} ;
            ies:allHaveCharacteristic [
                a building:SAPRatingValue ;
                ies:hasValue [
                    a ies:MeasureValue ;
                    ies:representationValue {sap_rating}
                ]
            ]
        ] .
    """

    # CO2 Emissions
    if co2_emissions:
        turtle_content += f"""
    # CO2 emissions
    ex:EV_CO2Emissions_{id_prefix} a building:CO2EmissionEstimate ;
        ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
        building:assessedStateForEnergyPerformance [
            a building:CO2Released ;
            ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
            building:emitsChemical [
                a building:ChemicalCompoundPortion ;
                ies:isPartOf building:CO2 ;
                ies:hasQuantity [
                    a qudt:Quantity ;
                    qudt:unit unit:TONNE ;
                    qudt:value {co2_emissions}
                ]
            ]
        ] .
    """

    # Energy Costs
    if heating_cost:
        turtle_content += f"""
    # Energy costs
    ex:EV_HeatingCost_{id_prefix} a building:DomesticHeatingCostEstimate ;
        ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
        building:assessedStateForEnergyPerformance [
            a building:StructureUnitState ;
            ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
            ies:isStateOf ex:{property_id} ;
            building:estimateOfEnergyCost [
                a ies:AmountOfMoney ;
                ies:currencyAmount {heating_cost} ;
                ies:currencyDenomination ex:GBP ;
                ies:hasCharacteristic ex:TypicalYear
            ]
        ] .
    """

    if water_heating_cost:
        turtle_content += f"""
    ex:EV_WaterHeatingCost_{id_prefix} a building:DomesticWaterHeatingCostEstimate ;
        ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
        building:assessedStateForEnergyPerformance [
            a building:StructureUnitState ;
            ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
            ies:isStateOf ex:{property_id} ;
            building:estimateOfEnergyCost [
                a ies:AmountOfMoney ;
                ies:currencyAmount {water_heating_cost} ;
                ies:currencyDenomination ex:GBP ;
                ies:hasCharacteristic ex:TypicalYear
            ]
        ] .
    """

    if lighting_cost:
        turtle_content += f"""
    ex:EV_LightingCost_{id_prefix} a building:DomesticLightingCostEstimate ;
        ies:isPartOf ex:EPC_Assessment_{id_prefix} ;
        building:assessedStateForEnergyPerformance [
            a building:StructureUnitState ;
            ies:isPartOf ex:{property_id}_STATE_{lodgement_date[:4]} ;
            ies:isStateOf ex:{property_id} ;
            building:estimateOfEnergyCost [
                a ies:AmountOfMoney ;
                ies:currencyAmount {lighting_cost} ;
                ies:currencyDenomination ex:GBP ;
                ies:hasCharacteristic ex:TypicalYear
            ]
        ] .
    """

    return turtle_content


def csv_to_turtle(csv_data):
    """
    Convert CSV data to Turtle RDF format that aligns with the IES building ontology.

    Args:
        csv_data (str): CSV data as a string

    Returns:
        str: Turtle RDF representation
    """
    # Parse CSV data
    csv_reader = csv.DictReader(io.StringIO(csv_data))
    rows = list(csv_reader)

    # Start with prefix definitions
    turtle_output = """@prefix : <file:///Users/simonshapiro/ies-building/src/data/data.ttl#> .
    @prefix building: <http://ies.data.gov.uk/ontology/ies-building1#> .
    @prefix ex: <http://example.com/> .
    @prefix ies: <http://ies.data.gov.uk/ontology/ies4#> .
    @prefix iso8601: <http://iso8601.iso.org/> .
    @prefix quantitykind: <http://qudt.org/vocab/quantitykind/> .
    @prefix qudt: <http://qudt.org/schema/qudt/> .
    @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
    @prefix skos: <http://www.w3.org/2004/02/skos/core#> .
    @prefix unit: <http://qudt.org/vocab/unit/> .
    @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
    """

    # Generate triples for each property
    for i, row in enumerate(rows):
        turtle_output += generate_turtle_for_property(row, i + 1)

    # Add common resources
    turtle_output += generate_common_resources()

    return turtle_output


def main():
    """
    Main function to handle CLI interface and execute conversion.
    """
    # Check if input is provided as a file or from stdin
    if len(sys.argv) > 1:
        # Read from file
        print(f"Reading CSV data from {sys.argv[1]}...", file=sys.stderr)
        with open(sys.argv[1], 'r') as f:
            csv_data = f.read()
    else:
        # Read from stdin or use the example data
        if not sys.stdin.isatty():  # Check if stdin has data
            print("Reading CSV data from standard input...", file=sys.stderr)
            csv_data = sys.stdin.read()
        else:
            # Use example data if no input is provided
            print("No input provided, using example data...", file=sys.stderr)
            csv_data = """LMK_KEY,UPRN,UDPRN,ParityAddressId,Address,Postcode,EnvironmentalImpactRating,EnvironmentalImpactRatingBand,FuelBills(£/yr),RealisticFuelBill(Regional),tCO2,HeatingCost(£/yr),SAPRating,SAPBand,LodgementDate,SAPVersion,PropertyType,ConstructionAgeBand,BuiltForm,StoreysCount,FlatLocation,FlatLevel,LowestFloorArea,MainHeatingCategory,MainFuelType,MainHeatingControl,DerivedSAPMainHeatingCode,HeatEmitterType,WaterHeatingFuel,RoofConstruction,RoofInsulationLocation,RoofInsulationThickness,WallConstruction,WallInsulationType,WallInsulationThickness,FloorConstruction,FloorInsulation,FloorInsulationThickness,MultipleGlazingType,OpenFireplacesCount,Renewables,Ventilation,WaterHeatingCost(£/yr),LightingCost(£/yr),TotalFloorArea,FuzzyMatched,CertificateType
    247346046652009031615381301910150,100032149483,,,"76, High Street, Wootton Bridge, Ryde, PO33 4PR",PO33 4PR,18.0,,,,14.0,1359.0,28.0,F,2009-03-16,,House,1900-1929,Detached,,,,,ElectricHeaters,Electricity,2401,,,,Pitched,LoftInsulation,100mm,CavityWall,NoInsulation,,Suspended,NoInsulation,,SecondaryGlazing,0.0,0.0,Natural,201.0,117.0,129.44,0,domestic
    175042800902008102813010755382098,100032149511,,,"59, High Street, Wootton Bridge, Ryde, PO33 4LU",PO33 4LU,63.0,,,,7.1,790.0,67.0,D,2008-10-28,,House,1900-1929,Detached,,,,,BoilerRadiatorsMainsGas,MainsGas,2106,,,,Pitched,LoftInsulation,200mm,CavityWall,,,Suspended,NoInsulation,,DoubleGlazingAfter2002,0.0,0.0,Natural,157.0,138.0,210.66,0,domestic
    424929629032010012210130678268105,100032149512,,,"61, High Street, Wootton Bridge, Ryde, PO33 4LU",PO33 4LU,51.0,,,,5.9,787.0,58.0,D,2010-01-22,,House,1983-1990,Detached,,,,,BoilerRadiatorsMainsGas,MainsGas,2107,,,,Pitched,LoftInsulation,100mm,CavityWall,Insulated,,Suspended,NoInsulation,,DoubleGlazingBefore2002,0.0,0.0,Natural,221.0,94.0,115.14,0,domestic
    13374251932009032014510921000708,10003339173,,,"West Bay Club Ltd, Norton, Yarmouth, PO41 0RJ",PO41 0RJ,,,,,,,,,2009-03-20,,Other,,,,,,,,,,,,,,,,Other,,,,,,,,,,,,,1,non_domestic
    1505199034152016121515563790969744,100032149513,,,"65, High Street, Wootton Bridge, Ryde, PO33 4LU",PO33 4LU,57.0,,,,5.8,1012.0,65.0,D,2016-12-15,,House,1900-1929,Detached,,,,,BoilerRadiatorsMainsGas,MainsGas,2106,,,,Pitched,LoftInsulation,100mm,CavityWall,NoInsulation,,Suspended,NoInsulation,,DoubleGlazing,1.0,0.0,Natural,116.0,172.0,168.0,0,domestic"""

    print("Converting CSV to Turtle RDF...", file=sys.stderr)
    # Convert CSV to Turtle
    turtle_output = csv_to_turtle(csv_data)

    # Output to file or stdout
    if len(sys.argv) > 2:
        print(f"Writing Turtle output to {sys.argv[2]}...", file=sys.stderr)
        with open(sys.argv[2], 'w') as f:
            f.write(turtle_output)
        print(f"Conversion complete! Output written to {sys.argv[2]}", file=sys.stderr)
    else:
        print(turtle_output)
        print("Conversion complete! Output written to standard output.", file=sys.stderr)


if __name__ == "__main__":
    main()
