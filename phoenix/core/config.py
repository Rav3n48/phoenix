import json
from pathlib import Path

from .i18n import normalize_language_code
from .paths import CONFIG_PATH

DEFAULT_CONFIG = {
    "TABLE_COUNT": 3,
    "LANGUAGE": "en",
    "THEME": "dark",
    "HIDE_BTN": True,
    "DEFAULT_PRICE_BTN": False,
    "DEFAULT_PRICES": {
        "ONE_PLAYER": "0",
        "TWO_PLAYERS": "0",
        "THREE_PLAYERS": "0",
        "FOUR_PLAYERS": "0"
    },
    "BUFFET_DEFAULT_ITEMS": []
}


class ConfigManager:
    def __init__(self, path=CONFIG_PATH):
        self.path = Path(path)
        self.config_data = self.load_config()

    def load_config(self):
        if self.path.exists():
            try:
                with open(self.path, "r", encoding="utf-8") as config_file:
                    config = json.load(config_file)
                config["LANGUAGE"] = normalize_language_code(
                    config.get("LANGUAGE", DEFAULT_CONFIG["LANGUAGE"]))
                return config
            except Exception:
                return dict(DEFAULT_CONFIG)
        return dict(DEFAULT_CONFIG)

    def save_config(self):
        with open(self.path, "w", encoding="utf-8") as config_file:
            json.dump(self.config_data, config_file,
                      indent=4, ensure_ascii=False)

    def get(self, key, default=None):
        return self.config_data.get(key, default)

    def set(self, key, value):
        if key == "LANGUAGE":
            value = normalize_language_code(value)
        self.config_data[key] = value
        self.save_config()


config_manager = ConfigManager()
