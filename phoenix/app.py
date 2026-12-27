from PyQt5.QtCore import QCoreApplication
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication

from .core import config_manager, theme_manager
from .core.i18n import load_translator
from .core.paths import ICON_PATH
from .ui.main_window import MainWindow


def main():
    app = QApplication([])

    translator = load_translator(app, config_manager.get("LANGUAGE"))

    app.setWindowIcon(QIcon(str(ICON_PATH)))
    app_name = QCoreApplication.translate("Phoenix", "Phoenix")
    app.setApplicationName(app_name)
    app.setApplicationDisplayName(app_name)

    window = MainWindow(app)
    theme_manager.load_theme(app, config_manager.get("THEME"))
    window.show()

    return app.exec_()
