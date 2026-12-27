from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parents[1]

CONFIG_PATH = PACKAGE_DIR / "config.json"

RESOURCES_DIR = PACKAGE_DIR / "resources"
STYLES_QSS_PATH = RESOURCES_DIR / "styles.qss"
THEMES_DIR = RESOURCES_DIR / "themes"
ICON_PATH = RESOURCES_DIR / "icons" / "phoenix.ico"
CHECK_MARK_PATH = RESOURCES_DIR / "icons" / "check-mark.png"

LOCALE_DIR = PACKAGE_DIR / "locale"
