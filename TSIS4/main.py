import json
from db import create_table, get_or_create_user
from game import SnakeGame

with open("settings.json", "r") as file:
    settings = json.load(file)

create_table()

username = input("Enter username: ")

score, level = get_or_create_user(username)

game = SnakeGame(username, score, level, settings)
game.run()