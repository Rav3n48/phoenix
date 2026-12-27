from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QSpinBox, QDialog,
    QPushButton, QLabel, QSpacerItem, QComboBox,
    QCheckBox
)

from ..core import config_manager, theme_manager
from ..core.i18n import is_right_to_left, normalize_language_code
from .buffet_dialog import BuffetDefaultItemsList
from .default_prices_dialog import DefaultPricesDialog
from .message import show_message


LANGUAGES = (
    ("en", "English"),
    ("fa", "Farsi"),
)

THEMES = (
    ("light", "Light"),
    ("dark", "Dark"),
    ("barcelona", "Barcelona"),
    ("tractor", "Tractor"),
    ("cyberpunk", "Cyberpunk"),
    ("minecraft", "Minecraft"),
)


class SettingsDialog(QDialog):
    def __init__(self, app, parent=None):
        super().__init__(parent)
        self.setWindowTitle(self.tr("Settings"))

        self.app = app

        self.init_ui()

    def init_ui(self):
        self.lbl_language = QLabel(self.tr("Language") + ":")

        self.combo_language = QComboBox()
        self.combo_language.addItem(self.tr("English"), "en")
        self.combo_language.addItem(self.tr("Farsi"), "fa")
        self.combo_language.setCurrentIndex(self.combo_language.findData(
            normalize_language_code(config_manager.get('LANGUAGE'))))

        self.lbl_theme = QLabel(self.tr("Theme") + ":")

        self.combo_theme = QComboBox()
        self.combo_theme.addItem(self.tr("Light"), "light")
        self.combo_theme.addItem(self.tr("Dark"), "dark")
        self.combo_theme.addItem(self.tr("Barcelona"), "barcelona")
        self.combo_theme.addItem(self.tr("Tractor"), "tractor")
        self.combo_theme.addItem(self.tr("Cyberpunk"), "cyberpunk")
        self.combo_theme.addItem(self.tr("Minecraft"), "minecraft")
        self.combo_theme.setCurrentIndex(self.combo_theme.findData(
            config_manager.get('THEME')))

        self.lbl_table_count = QLabel(self.tr("Table Count") + ":")

        self.spin_table_count = QSpinBox()
        self.spin_table_count.setRange(1, 50)
        self.spin_table_count.setValue(config_manager.get("TABLE_COUNT"))

        self.lbl_hide = QLabel(self.tr("Add hide button for price per hour") + ":")

        self.checkbox_hide = QCheckBox()
        self.checkbox_hide.setChecked(config_manager.get("HIDE_BTN"))

        self.lbl_price_default = QLabel(self.tr("Add default price button") + ":")

        self.checkbox_price_default = QCheckBox()
        self.checkbox_price_default.setChecked(config_manager.get("DEFAULT_PRICE_BTN"))

        self.btn_price_default = QPushButton(self.tr("Default Prices"))
        self.btn_price_default.clicked.connect(self.open_default_prices)

        self.btn_buffet_default = QPushButton(self.tr("Add Or Remove Buffet Default Item"))
        self.btn_buffet_default.clicked.connect(self.open_default_buffet)

        self.btn_apply = QPushButton(self.tr("Apply"))
        self.btn_apply.clicked.connect(self.apply_settings)

        self.btn_cancel = QPushButton(self.tr("Cancel"))
        self.btn_cancel.clicked.connect(lambda: self.close())

        settings_layout = QVBoxLayout()

        row1 = QHBoxLayout()
        row2 = QHBoxLayout()
        row3 = QHBoxLayout()

        settings_layout.addWidget(self.lbl_language)
        settings_layout.addWidget(self.combo_language)
        settings_layout.addSpacerItem(QSpacerItem(0, 15))

        settings_layout.addWidget(self.lbl_theme)
        settings_layout.addWidget(self.combo_theme)
        settings_layout.addSpacerItem(QSpacerItem(0, 15))

        settings_layout.addWidget(self.lbl_table_count)
        settings_layout.addWidget(self.spin_table_count)
        settings_layout.addSpacerItem(QSpacerItem(0, 15))

        if is_right_to_left(config_manager.get("LANGUAGE")):
            row1.addWidget(self.checkbox_hide, alignment=Qt.AlignLeft)
            row1.addWidget(self.lbl_hide, alignment=Qt.AlignRight)

            row2.addWidget(self.checkbox_price_default, alignment=Qt.AlignLeft)
            row2.addWidget(self.lbl_price_default, alignment=Qt.AlignRight)
        else:
            row1.addWidget(self.lbl_hide, alignment=Qt.AlignLeft)
            row1.addWidget(self.checkbox_hide, alignment=Qt.AlignRight)

            row2.addWidget(self.lbl_price_default, alignment=Qt.AlignRight)
            row2.addWidget(self.checkbox_price_default, alignment=Qt.AlignLeft)
        settings_layout.addSpacerItem(QSpacerItem(0, 15))

        row3.addWidget(self.btn_cancel)
        row3.addWidget(self.btn_apply)

        settings_layout.addLayout(row1)
        settings_layout.addLayout(row2)
        settings_layout.addWidget(self.btn_price_default)
        settings_layout.addWidget(self.btn_buffet_default)
        settings_layout.addLayout(row3)

        self.setLayout(settings_layout)

    def apply_settings(self):
        config_manager.set("LANGUAGE", self.combo_language.currentData())
        config_manager.set("THEME", self.combo_theme.currentData())
        config_manager.set("TABLE_COUNT", self.spin_table_count.value())
        config_manager.set("DEFAULT_PRICE_BTN", self.checkbox_price_default.isChecked())
        config_manager.set("HIDE_BTN", self.checkbox_hide.isChecked())

        theme_manager.load_theme(self.app, config_manager.get("THEME"))

        show_message(self.tr("Some settings will be applied on the next start."))
        self.close()

    def open_default_buffet(self):
        window = BuffetDefaultItemsList(self)
        window.exec_()

    def open_default_prices(self):
        window = DefaultPricesDialog(self)
        window.exec_()
