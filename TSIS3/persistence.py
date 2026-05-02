import json
import os

LEADERBOARD_FILE = "leaderboard.json"
SETTINGS_FILE    = "settings.json"

DEFAULT_SETTINGS = {
    "sound":      True,
    "car_color":  [50, 180, 255],
    "difficulty": "normal",
}


def load_settings() -> dict:
    # Баптауларды файлдан оқиды
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, encoding="utf-8") as f:
                data = json.load(f)

            return {**DEFAULT_SETTINGS, **data}

        except Exception:
            pass

    return dict(DEFAULT_SETTINGS)


def save_settings(settings: dict):
    # Баптауларды файлға сақтайды
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2)

    except Exception as e:
        print(f"[persistence] баптауды сақтау қатесі: {e}")


def load_leaderboard() -> list:
    # Рекордтар тізімін оқиды
    if os.path.exists(LEADERBOARD_FILE):
        try:
            with open(LEADERBOARD_FILE, encoding="utf-8") as f:
                data = json.load(f)

            if isinstance(data, list):
                return data

        except Exception:
            pass

    return []


def save_score(username: str, score: int, distance: int):
    # Жаңа ұпайды қосып, үздік 10 нәтижені сақтайды
    board = load_leaderboard()

    board.append({"name": username, "score": score, "distance": distance})

    board.sort(key=lambda x: x["score"], reverse=True)

    board = board[:10]

    try:
        with open(LEADERBOARD_FILE, "w", encoding="utf-8") as f:
            json.dump(board, f, indent=2)

    except Exception as e:
        print(f"[persistence] рекордты сақтау қатесі: {e}")

    return board