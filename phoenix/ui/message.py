from PyQt5.QtWidgets import QMessageBox


def show_message(text):
    message_window = QMessageBox()
    message_window.setText(text)
    message_window.exec_()
