import json
import os

SETTINGS_FILE = "settings.json"

DEFAULT_SETTINGS = {
    "snake_color": [0, 200, 220],
    "grid_overlay": True,
    "sound": True,
}


def load_settings():
    # JSON файлдан баптауларды оқиды
    if os.path.exists(SETTINGS_FILE):
        try:
            with open(SETTINGS_FILE, encoding="utf-8") as f:
                data = json.load(f)
            return {**DEFAULT_SETTINGS, **data}
        except Exception:
            pass

    return dict(DEFAULT_SETTINGS)


def save_settings(settings):
    # Баптауларды JSON файлға сақтайды
    try:
        with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2)
    except Exception as e:
        print(f"[settings] save error: {e}")