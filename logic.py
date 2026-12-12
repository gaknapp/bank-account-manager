from PyQt6.QtCore import QMainWindow
from gui import Ui_MainWindow
from accounts import Account, SavingAccount 

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

        self.account: Account | None = None
        self.transactions: list[tuple[str, float, float]] = []

        self.update_display()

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

        self.update_display()

        self.label_status.setText(f"Status: Account created for {name}.")

    def deposit(self) -> None:
        pass

    def withdraw(self) -> None:
        pass

    def update_display(self) -> None:
        if self.account is None:
            self.label_holder_balance.setText("N/A")
            self.label_type_value.setText("N/A")
            self.label_balance_value.setText("N/A")
            return

        self.label_holder_value.setText(self.account.get_name())

        if isinstance(self.account, SavingAccount):
            self.label_type_value.setText("Savings")
        else:
            self.label_type_value.setText("Standard")

        self.label_balance_value.setText(
            f"${self.account.get_balance():.2f}"
        )

    def save_account(self) -> None:
        pass

    def load_account(self) -> None:
        pass