import json

from .paths import CHECK_MARK_PATH, STYLES_QSS_PATH, THEMES_DIR


class ThemeManager:
    def __init__(self):
        self.current_theme_data = None

    def load_theme(self, app, theme_name):
        path = THEMES_DIR / f"{theme_name}.json"

        if path.exists():
            try:
                with open(path, "r", encoding="utf-8") as theme_file:
                    self.current_theme_data = json.load(theme_file)
            except Exception:
                self.current_theme_data = None
        else:
            self.current_theme_data = None

        self.apply_theme(app)

    def apply_theme(self, app):
        if not self.current_theme_data:
            return
        if not STYLES_QSS_PATH.exists():
            return
        try:
            with open(STYLES_QSS_PATH, "r", encoding="utf-8") as styles_file:
                qss_content = styles_file.read()

            colors = self.current_theme_data["colors"]
            for key, value in colors.items():
                placeholder = "{" + key + "}"
                qss_content = qss_content.replace(placeholder, value)

            qss_content = qss_content.replace(
                "./assets/check-mark.png", CHECK_MARK_PATH.as_posix())

            app.setStyleSheet(qss_content)
        except Exception:
            return


theme_manager = ThemeManager()
