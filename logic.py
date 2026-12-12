from PyQt6.QtCore import QMainWindow
from gui import Ui_MainWindow

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

    def create_account(self) -> None:
        pass

    def deposit(self) -> None:
        pass

    def withdraw(self) -> None:
        pass

    def update_display(self) -> None:
        pass

    def save_account(self) -> None:
        pass

    def load_account(self) -> None:
        pass