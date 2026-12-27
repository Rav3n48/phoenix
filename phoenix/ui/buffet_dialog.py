from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIntValidator
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QSpinBox,
    QPushButton, QLabel, QSpacerItem, QListWidgetItem,
    QLineEdit, QComboBox, QDialog, QListWidget
)

from ..core import config_manager
from ..core.i18n import is_right_to_left
from ..core.pricing import BuffetItem, format_price_input
from .message import show_message


class BuffetDialog(QDialog):
    def __init__(self, main_window, buffet_items):
        super().__init__(main_window)
        self.setWindowTitle(self.tr("Buffet"))

        self.buffet_items = buffet_items

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        row1 = QHBoxLayout()
        row2 = QHBoxLayout()
        row3 = QHBoxLayout()
        row4 = QHBoxLayout()
        row5 = QHBoxLayout()

        self.lbl_name = QLabel(self.tr("Item Name") + ":")

        self.lbl_price = QLabel(self.tr("Item Price") + ":")

        self.lbl_quantity = QLabel(self.tr("Item Quantity") + ":")

        self.input_name = QLineEdit()
        self.input_name.setPlaceholderText(self.tr("Item Name"))

        self.input_price = QLineEdit()
        self.input_price.setPlaceholderText(self.tr("Item Price"))
        self.input_price.setValidator(QIntValidator())
        self.input_price.textEdited.connect(lambda: self.input_price.setText(
            format_price_input(self.input_price.text())))

        self.spin_quantity = QSpinBox()
        self.spin_quantity.setRange(1, 100)

        self.combo_default = QComboBox()
        self.combo_default.addItem(self.tr("Default Item"), None)
        for item in config_manager.get("BUFFET_DEFAULT_ITEMS") or []:
            self.combo_default.addItem(f"{item['name']}: {item['price']}", item)
        self.combo_default.setCurrentIndex(0)
        self.combo_default.currentIndexChanged.connect(self.set_default_item)

        self.btn_add_item = QPushButton(self.tr("Add"))
        self.btn_add_item.clicked.connect(self.add_buffet_item)

        self.btn_cancel = QPushButton(self.tr("Cancel"))
        self.btn_cancel.clicked.connect(lambda: self.close())

        if is_right_to_left(config_manager.get("LANGUAGE")):
            row1.addWidget(self.input_name, alignment=Qt.AlignLeft)
            row1.addWidget(self.lbl_name, alignment=Qt.AlignRight)

            row2.addWidget(self.input_price, alignment=Qt.AlignLeft)
            row2.addWidget(self.lbl_price, alignment=Qt.AlignRight)

            row3.addWidget(self.spin_quantity, alignment=Qt.AlignLeft)
            row3.addWidget(self.lbl_quantity, alignment=Qt.AlignRight)

        else:
            row1.addWidget(self.lbl_name, alignment=Qt.AlignLeft)
            row1.addWidget(self.input_name, alignment=Qt.AlignRight)

            row2.addWidget(self.lbl_price, alignment=Qt.AlignLeft)
            row2.addWidget(self.input_price, alignment=Qt.AlignRight)

            row3.addWidget(self.lbl_quantity, alignment=Qt.AlignLeft)
            row3.addWidget(self.spin_quantity, alignment=Qt.AlignRight)

        row4.addWidget(self.combo_default)

        row5.addWidget(self.btn_cancel)
        row5.addWidget(self.btn_add_item)

        layout.addLayout(row1)
        layout.addSpacerItem(QSpacerItem(0, 15))

        layout.addLayout(row2)
        layout.addSpacerItem(QSpacerItem(0, 15))

        layout.addLayout(row3)
        layout.addSpacerItem(QSpacerItem(0, 15))

        layout.addLayout(row4)
        layout.addSpacerItem(QSpacerItem(0, 15))

        layout.addLayout(row5)

        self.setLayout(layout)

    def add_buffet_item(self):
        name = self.input_name.text()
        price = self.input_price.text()
        quantity = self.spin_quantity.value()
        if name.strip() == "" or price == "":
            show_message(self.tr("Name or price is not entered."))
        else:
            item = BuffetItem(name, price, quantity)
            self.buffet_items.append(item)
            show_message(self.tr("Added"))
            self.close()

    def set_default_item(self):
        item_data = self.combo_default.currentData()
        if item_data is not None:
            self.input_name.setText(item_data["name"])
            self.input_price.setText(item_data["price"])
        else:
            self.input_name.setText(None)
            self.input_price.setText(None)


class BuffetDefaultDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(self.tr("Default Item"))

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout()

        row1 = QHBoxLayout()
        row2 = QHBoxLayout()
        row3 = QHBoxLayout()

        self.lbl_name = QLabel(self.tr("Item Name") + ":")

        self.lbl_price = QLabel(self.tr("Item Price") + ":")

        self.input_name = QLineEdit()
        self.input_name.setPlaceholderText(self.tr("Item Name"))

        self.input_price = QLineEdit()
        self.input_price.setPlaceholderText(self.tr("Item Price"))
        self.input_price.setValidator(QIntValidator())
        self.input_price.textEdited.connect(lambda: self.input_price.setText(
            format_price_input(self.input_price.text())))

        self.btn_add_item = QPushButton(self.tr("Add"))
        self.btn_add_item.clicked.connect(self.add_buffet_item)

        self.btn_cancel = QPushButton(self.tr("Cancel"))
        self.btn_cancel.clicked.connect(lambda: self.close())

        if is_right_to_left(config_manager.get("LANGUAGE")):
            row1.addWidget(self.input_name, alignment=Qt.AlignLeft)
            row1.addWidget(self.lbl_name, alignment=Qt.AlignRight)

            row2.addWidget(self.input_price, alignment=Qt.AlignLeft)
            row2.addWidget(self.lbl_price, alignment=Qt.AlignRight)

        else:
            row1.addWidget(self.lbl_name, alignment=Qt.AlignLeft)
            row1.addWidget(self.input_name, alignment=Qt.AlignRight)

            row2.addWidget(self.lbl_price, alignment=Qt.AlignLeft)
            row2.addWidget(self.input_price, alignment=Qt.AlignRight)

        row3.addWidget(self.btn_cancel)
        row3.addWidget(self.btn_add_item)

        layout.addLayout(row1)
        layout.addSpacerItem(QSpacerItem(0, 15))

        layout.addLayout(row2)
        layout.addSpacerItem(QSpacerItem(0, 15))

        layout.addLayout(row3)

        self.setLayout(layout)

    def add_buffet_item(self):
        name = self.input_name.text()
        price = self.input_price.text()
        if name.strip() == "" or price == "":
            show_message(self.tr("Name or price is not entered."))
        else:
            item = BuffetItem(name, price, 1)
            items = config_manager.get("BUFFET_DEFAULT_ITEMS", [])
            items.append(item.to_dict())
            config_manager.set("BUFFET_DEFAULT_ITEMS", items)
            show_message(self.tr("Added"))
            self.close()


class BuffetDefaultItemsList(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle(self.tr("Default Item"))

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout(self)
        row = QHBoxLayout()

        self.list_widget = QListWidget()

        self.btn_add_new = QPushButton(self.tr("Add New Item"))
        self.btn_add_new.clicked.connect(self.add_new_item)

        self.btn_cancel = QPushButton(self.tr("Cancel"))
        self.btn_cancel.clicked.connect(lambda: self.close())

        row.addWidget(self.btn_cancel)
        row.addWidget(self.btn_add_new)

        layout.addWidget(self.list_widget)
        layout.addLayout(row)

        self.display_list()

    def display_list(self):
        self.list_widget.clear()
        buffet_items = config_manager.get("BUFFET_DEFAULT_ITEMS")
        if buffet_items:
            for index, item_text in enumerate(buffet_items):
                item_widget = QWidget()
                layout = QHBoxLayout(item_widget)
                layout.setContentsMargins(5, 2, 5, 2)

                label = QLabel(
                    f"{item_text['name']}: {item_text['price']} " + self.tr("Tomans"))

                delete_btn = QPushButton(self.tr("Remove"))
                delete_btn.setStyleSheet(
                    "background-color: #e34747; border-radius: 15px; font-weight: bold; font-size: 12pt; padding: 6px")

                delete_btn.clicked.connect(
                    lambda clicked, idx=index: self.delete_item(idx))

                layout.addWidget(label)
                layout.addStretch()
                layout.addWidget(delete_btn)

                list_item = QListWidgetItem()
                list_item.setSizeHint(item_widget.sizeHint())
                self.list_widget.addItem(list_item)
                self.list_widget.setItemWidget(list_item, item_widget)

    def delete_item(self, index):
        items = config_manager.get("BUFFET_DEFAULT_ITEMS")
        if 0 <= index < len(items):
            items.pop(index)
            config_manager.set("BUFFET_DEFAULT_ITEMS", items)
            self.display_list()

    def add_new_item(self):
        window = BuffetDefaultDialog(self)
        window.exec_()
        self.display_list()
