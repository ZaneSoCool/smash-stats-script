import json, operator, re

with open("frame_data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

def get_characters():
    return data.keys()

def get_move_list(character: str):
    return data[character]["moves"].keys()

def get_all_char_data(character: str):
    return data[character]["moves"]

def get_move_field(character: str, move: str):
    return data[character]["moves"][move].keys()

def get_move_data(character: str, move: str):
    return data[character]["moves"][move].values()

def search_moves(character: str, field: str, operator: operator, value: str): ##finds char. moves that are </=/> value
    validMoves = []
    moves = get_move_list(character)

    for move in moves:
        field_value = data[character]["moves"][move][field]

        if field_value == None: continue #move has to have value or skip it

        field_float = float( re.split(r"[-/]", field_value, maxsplit=1)[0] ) #if move has multiple values try smaller value

        if operator(field_float, value) == True:
            validMoves.append(move)

        elif "/" in field_value or "-" in field_value:
            #try the larger number
            field_float = float( re.split(r"[-/]", field_value)[-1] )

            #try again
            if operator(field_float, value) == True:
                validMoves.append(move)

    return validMoves

print(search_moves("bayonetta", "base_dmg", operator.eq, 16.0))