from PyQt6.QtCore import QMainWindow
from gui import Ui_MainWindow
from accounts import Account, SavingAccount 

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

        self.account: Account | None = None
        self.transactions: list[tuple[str, float, float]] = []

        self.button_create.clicked.connect(self.create_account)

    def create_account(self) -> None:
        name = self.input_name.text().strip()
        account_type = self.combo_account_type.currentText()

        if not name:
            self.label_status.setText("Status: Please enter a name.")
            return

        if account_type == "Standard":
            self.account = Account(name)
        elif account_type == "Savings":
            self.account = SavingAccount(name)
        else:
            self.label_status.setText("Status: Invalid account type.")
            return

        self.transactions.clear()
        self.table_transactions.setRowCount(0)

        self.label_status.setText(f"Status: Account created for {name}.")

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