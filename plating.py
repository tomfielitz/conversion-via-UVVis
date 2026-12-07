from opentrons import protocol_api
import csv

metadata = {
    'protocolName': 'Polymer plating, 96 wells',
    'author': 'Tom Fielitz',
    'description': 'Distribution of single stock solution to all plate wells.',
    'apiLevel': '2.20'
}

def add_parameters(parameters:protocol_api.ParameterContext):
    parameters.add_bool(
        variable_name="randomization",
        display_name="Randomize plating order",
        description="Plates polymer stock solution in random order",
        default=False
    )
    parameters.add_float(
        variable_name="well_vol",
        display_name="Well Volume (uL)",
        description="Volume plated into every well of assay plate.",
        minimum=20,
        maximum=200,
        default=200
    )
    parameters.add_csv_file(
        variable_name="rand_layout",
        display_name="Randomized Transfer Map",
        description="Csv containg order of plating for destination wells."
    )

def run(protocol:protocol_api.ProtocolContext):
    # -------------------------------------------------------------------------
    # LABWARE & MODULE INITIALIZATION
    # -------------------------------------------------------------------------
    # Deck Slot 11: Tiprack
    tiprack = protocol.load_labware('opentrons_96_tiprack_300ul', '11') #TODO: Change to tiprack with 200 uL capacity!! 

    # Deck Slot 6: Polymer Plate
    polymer_plate = protocol.load_labware('corning_96_wellplate_330ul', '6')

    # Deck Slot 9: ONE Single Tube Rack Stand used for all reagents
    tube_rack = protocol.load_labware('opentrons_10_tuberack_falcon_4x50ml_6x15ml_conical', '9')

    # Pipette Initialization
    p300 = protocol.load_instrument('p300_single_gen2', 'left', tip_racks=[tiprack])

    # -------------------------------------------------------------------------
    # SAFETY PARAMETERS & REAGENT MAPPING
    # -------------------------------------------------------------------------
    TUBE_50ML_OFFSET = 10.0  
    TUBE_15ML_OFFSET = 12.0  
    PLATE_OFFSET = 2.0       
    AIR_GAP_VOL = 20.0       

    # Consolidated polymer stock solution
    pNIPAM_stock = tube_rack['A3']      

    # Parameter loading 
    random_layout = protocol.params.randomization
    WELL_VOL = protocol.params.well_vol
    parsed_csv = protocol.params.parse_as_csv()
    destination_wells_names = parsed_csv[0]

    # Create destination list
    destination_wells = []
    if random_layout: 
        destination_wells.append(polymer_plate.wells_by_name()[well_name] for well_name in destination_wells_names)
    else:
        for letter in ["A","B","C","D","E","F","G","H"]:
            for idx in range(1,13):
                destination_wells.append(polymer_plate.wells_by_name()[letter+str(idx)])


    # -------------------------------------------------------------------------
    # EXECUTION OF PLATING
    # -------------------------------------------------------------------------

    p300.transfer(
        source=pNIPAM_stock.bottom(TUBE_50ML_OFFSET),
        dest=destination_wells,
        volume=WELL_VOL,
        air_gap=AIR_GAP_VOL,
        blow_out=True,
        blowout_location="destination well"
    )