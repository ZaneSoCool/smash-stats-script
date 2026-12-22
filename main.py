import json, operator, re

with open("frame_data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

def get_characters():
    return data.keys()

def get_move_list(character: str):
    return data[character]["moves"].keys()

def get_all_char_data(character: str):
    return data[character]["moves"]

def get_move_fields(character: str, move: str):
    return data[character]["moves"][move]

def get_move_data(character: str, move: str):
    return data[character]["moves"][move]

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

def get_safe_moves(character1: str, character2: str):

    char2_safest_move = 100

    #finds char2's fastest move out of shield
    for move2 in get_move_list(character2):
        if any(char in move2 for char in "2345678"): continue #skip move if its not intial hit
        if get_move_fields(character2, move2)["base_dmg"] == None: continue #skip move if do no damage

        startup = get_move_fields(character2, move2)["startup"] #get move startup
        startup = int( re.split(r"[-/(.]", startup, maxsplit=1)[0] ) #convert to int

        #add move out of shield startup
        if "air" in move2:
            startup += 3
        elif "grab" in move2:
            startup += 4
        elif "usmash" in move2 or "uspecial" in move2:
            startup += 0
        else:
            startup += 11

        if startup < char2_safest_move:
            char2_safest_move = startup

    for move in get_move_list(character1):
        move_data = get_move_data(character1, move)
        #print(move_data)

   # lag = total_frames - final active frame + shield_lag - shield_lag - on_shield
        
#'startup': '7', 'on_shield': '-15', 'active_on': '7-8', 'total_frames': '28', 'landing_lag': None, 'base_dmg': '5.0/6.0', 'shield_lag': '6/6', 'shield_stun': '6/6'}
get_safe_moves("bayonetta", "bowser")