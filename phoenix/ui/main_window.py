from PyQt5.QtCore import Qt, QTimer, QTime
from PyQt5.QtGui import QIntValidator, QKeySequence
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTabWidget, QShortcut,
    QLineEdit, QMenuBar, QAction, QComboBox
)

from ..core import config_manager, theme_manager
from ..core.pricing import (
    calc_price, clean_price, format_price, format_price_input,
)
from .buffet_dialog import BuffetDialog
from .message import show_message
from .settings_dialog import SettingsDialog


class MainWindow(QWidget):
    def __init__(self, app):
        super().__init__()

        self.app = app

        self.init_ui()

    def init_ui(self):
        self.menu_bar = QMenuBar()

        self.action_settings = QAction(self.tr("Settings"), self)
        self.action_settings.triggered.connect(self.open_settings)

        self.menu_bar.addAction(self.action_settings)

        tabs = QTabWidget()

        layout = QVBoxLayout(self)
        layout.addWidget(self.menu_bar)
        layout.addWidget(tabs)

        for i in range(config_manager.get("TABLE_COUNT")):
            self.table_name = self.tr("Table") + f" {i+1}"
            tab = QWidget()
            content = TableWidget(self)
            content_layout = QVBoxLayout(tab)
            content_layout.addWidget(content)
            tabs.addTab(tab, self.table_name)

    def open_settings(self):
        window = SettingsDialog(self.app, self)
        window.exec_()


class TableWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.buffet_items = list()

        self.default_prices = config_manager.get("DEFAULT_PRICES")

        self.time = QTime(0, 0, 0)

        self.init_ui()

    def init_ui(self):
        self.lbl_timer = QLabel(self.time.toString("hh:mm:ss"))
        self.lbl_timer.setStyleSheet(
            "font-size: 80px; padding: 20px; margin: 25px")

        self.input_price_per_hour = QLineEdit()
        self.input_price_per_hour.setPlaceholderText(
            self.tr("Enter Price Per Hour"))
        self.input_price_per_hour.setValidator(QIntValidator())
        self.input_price_per_hour.textEdited.connect(self.fix_price_input)
        self.input_price_per_hour.setAlignment(Qt.AlignCenter)
        self.input_price_per_hour.setStyleSheet(
            "margin: 10px 160px; padding: 10px; font-size: 16pt")

        defaults = list(self.default_prices.keys())
        price_labels = {
            "ONE_PLAYER": self.tr("One Player"),
            "TWO_PLAYERS": self.tr("Two Players"),
            "THREE_PLAYERS": self.tr("Three Players"),
            "FOUR_PLAYERS": self.tr("Four Players"),
        }
        self.combo_default_prices = QComboBox()
        self.combo_default_prices.addItem(self.tr("Default"), "")
        for choice in defaults:
            self.combo_default_prices.addItem(
                price_labels.get(choice, choice), choice)
        self.combo_default_prices.setCurrentIndex(0)
        self.combo_default_prices.setObjectName("combo_default_prices")
        self.combo_default_prices.currentTextChanged.connect(
            self.default_price)

        self.btn_hide_price_input = QPushButton(self.tr("Hide"))
        self.btn_hide_price_input.clicked.connect(self.hide_price)
        self.btn_hide_price_input.setFlat(True)
        shortcut_hide = QShortcut(QKeySequence(Qt.Key_H), self)
        shortcut_hide.activated.connect(self.btn_hide_price_input.click)
        self.btn_hide_price_input.setStyleSheet(
            "margin: 30px 5px; padding: 5px; border: none; background: transparent; font-size: 10pt")

        self.btn_start_stop = QPushButton(self.tr("Start"))
        shortcut_start_stop = QShortcut(QKeySequence(Qt.Key_Space), self)
        shortcut_start_stop.activated.connect(self.btn_start_stop.click)
        self.btn_start_stop.clicked.connect(self.start_stop)

        self.btn_price = QPushButton(self.tr("Price"))
        shortcut_price = QShortcut(QKeySequence(Qt.Key_Tab), self)
        shortcut_price.activated.connect(self.btn_price.click)
        self.btn_price.clicked.connect(self.price_display)

        self.btn_reset = QPushButton(self.tr("Reset"))
        shortcut_reset = QShortcut(QKeySequence(Qt.Key_R), self)
        shortcut_reset.activated.connect(self.btn_reset.click)
        self.btn_reset.clicked.connect(self.reset)

        self.btn_buffet = QPushButton(self.tr("Buffet"))
        shortcut_buffet = QShortcut(QKeySequence(Qt.Key_B), self)
        shortcut_buffet.activated.connect(self.btn_buffet.click)
        self.btn_buffet.clicked.connect(self.buffet)

        row1 = QHBoxLayout()
        row1.addWidget(self.input_price_per_hour)
        if config_manager.get("HIDE_BTN"):
            row1.addWidget(self.btn_hide_price_input, alignment=Qt.AlignRight)

        row2 = QHBoxLayout()
        if config_manager.get("DEFAULT_PRICE_BTN"):
            row2.addWidget(self.combo_default_prices)

        row3 = QHBoxLayout()
        row3.addWidget(self.btn_reset)
        row3.addWidget(self.btn_buffet)
        row3.addWidget(self.btn_price)
        row3.addWidget(self.btn_start_stop)

        main_layout = QVBoxLayout(self)
        main_layout.addWidget(self.lbl_timer, alignment=Qt.AlignCenter)
        main_layout.addLayout(row1)
        main_layout.addLayout(row2)
        main_layout.addLayout(row3)

        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.update_timer)

    def start_stop(self):
        if self.timer.isActive():
            self.timer.stop()
            self.update_btn_text()
        else:
            self.timer.start()
            self.update_btn_text()

    def update_btn_text(self):
        if self.timer.isActive():
            self.btn_start_stop.setText(self.tr("Stop"))
        else:
            self.btn_start_stop.setText(self.tr("Start"))

    def reset(self):
        self.timer.stop()
        self.time = QTime(0, 0, 0)
        self.input_price_per_hour.clear()
        self.combo_default_prices.setCurrentIndex(0)
        self.buffet_items = list()
        self.update_timer()
        self.update_btn_text()

    def update_timer(self):
        if self.timer.isActive():
            self.time = self.time.addSecs(1)
        txt = self.time.toString("hh:mm:ss")
        self.lbl_timer.setText(txt)

    def hide_price(self):
        if self.input_price_per_hour.isVisible():
            self.btn_hide_price_input.setText(self.tr("Show"))
            self.input_price_per_hour.setVisible(False)
        else:
            self.btn_hide_price_input.setText(self.tr("Hide"))
            self.input_price_per_hour.setVisible(True)

    def price_display(self):
        price_text = self.input_price_per_hour.text()
        if price_text == "" or self.time.toString() == "00:00:00":
            show_message(self.tr(
                "Price per hour is not entered or there's no time for calculate."))
        else:
            total_price = calc_price(self.time, price_text, self.buffet_items)
            buffet_text = "\n"
            game_price = str()
            if self.buffet_items:
                game_price = int(clean_price(total_price))
                buffet_text = str()
                for item in self.buffet_items:
                    buffet_text += (f"{item.name}: {item.quantity} "
                                    + self.tr("In Price Of")
                                    + f" {item.price} "
                                    + self.tr("Tomans") + " \n")
                    game_price -= (int(clean_price(item.price))
                                   * int(item.quantity))

                show_message(
                    self.tr("Total Price")
                    + f": {total_price} "
                    + self.tr("Tomans")
                    + f" \n{"-"*60}\n "
                    + self.tr("Game Price")
                    + f": {format_price(game_price)} "
                    + self.tr("Tomans")
                    + f" \n {buffet_text}")
            else:
                show_message(
                    self.tr("Price") + f": {total_price} " + self.tr("Tomans") + " \n")

    def default_price(self):
        choice = self.combo_default_prices.currentData()
        if choice:
            price = self.default_prices[choice]
            self.input_price_per_hour.setText(price)
            self.input_price_per_hour.setHidden(True)
            self.btn_hide_price_input.setText(self.tr("Show"))
        else:
            # self.input_price_per_hour.setText("")
            self.input_price_per_hour.setHidden(False)
            self.btn_hide_price_input.setText(self.tr("Hide"))

    def fix_price_input(self):
        self.input_price_per_hour.setText(
            format_price_input(
                self.input_price_per_hour.text()))
        self.combo_default_prices.setCurrentIndex(0)

    def buffet(self):
        window = BuffetDialog(self, self.buffet_items)
        window.exec_()
