from typing import List

import sqlite3
syn_conn = sqlite3.connect("databases\synonyms.db")
char_conn = sqlite3.connect("databases\characters.db")

from smashstats import moveset, database

move_data_types : List[str] = ["name", "title", "image", "startup", "on_shield", "active_on", "total_frames", "landing_lag", "base_dmg", "shield_lag", "shield_stun"]

def get_move(character: str, move: str):
    return moveset.get_move_data(character, move)

def get_move_list(character: str):
    return database.get_move_list("bayonetta", char_conn)

def get_characters():
    return database.get_all_chars(syn_conn)

# for type in move_data_types:
#     print(type + " = " + getattr(get_move("bayonetta", "bair1"),type))

