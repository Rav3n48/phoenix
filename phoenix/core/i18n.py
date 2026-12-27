from PyQt5.QtCore import QLocale, QTranslator, Qt

from .paths import LOCALE_DIR

_LANGUAGE_CODES = {
    "english": "en",
    "farsi": "fa",
}


def normalize_language_code(code):
    code = str(code or "en").strip().lower().replace("-", "_").split("_")[0]
    return _LANGUAGE_CODES.get(code, code or "en")


def load_translator(app, language_code):
    code = normalize_language_code(language_code)
    translator = QTranslator(app)
    if translator.load(str(LOCALE_DIR / f"phoenix_{code}.qm")):
        app.installTranslator(translator)
        return translator
    return None


def is_right_to_left(language_code):
    locale = QLocale(normalize_language_code(language_code))
    return locale.textDirection() == Qt.RightToLeft
