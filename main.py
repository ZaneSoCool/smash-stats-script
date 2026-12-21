import json

with open("frame_data.json", "r", encoding="utf-8") as file:
    data = json.load(file)

def get_characters():
    return data.keys()

def get_move_list(character: str):
    return data[character].keys()

def get_move(character: str, move: str):
    return data[character]["moves"][move].keys()

def get_move_data(character: str, move: str):
    return data[character]["moves"][move].values()

def search_moves(character: str):
    pass

#print(get_move_data("bayonetta", "ftilt2"))