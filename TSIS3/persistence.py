import json

def load_settings():
    with open("settings.json", "r") as file:
        return json.load(file)

def load_high_score():
    with open("leaderboard.json", "r") as file:
        data = json.load(file)
        return data["high_score"]

def save_high_score(score):
    data = {"high_score": score}
    with open("leaderboard.json", "w") as file:
        json.dump(data, file, indent=4)