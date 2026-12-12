from PyQt6.QtWidgets import QMainWindow, QFileDialog, QTableWidgetItem
from gui import Ui_MainWindow
from accounts import Account, SavingAccount 
import math
from storage import save_account, load_account, export_transactions
import csv

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setupUi(self)

        self.account: Account | None = None
        self.transactions: list[tuple[str, float, float]] = []

        self.button_create.clicked.connect(self.create_account)
        self.button_deposit.clicked.connect(self.deposit)
        self.button_withdraw.clicked.connect(self.withdraw)
        self.button_save.clicked.connect(self.save_account)
        self.button_load.clicked.connect(self.load_account)
        self.button_export.clicked.connect(self.export_history)

        self.update_display()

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

    def validate_amount(self) -> float | None:
        try:
            amount = float(self.input_amount.text().strip())

            if not math.isfinite(amount) or amount <= 0:
                raise ValueError

            if amount != round(amount, 2):
                self.label_status.setText("Status: Amount cannot exceed two decimal places.")
                return None

            return amount

        except ValueError:
            self.label_status.setText("Status: Enter a valid positive amount.")
            return None

    def deposit(self) -> None:
        if self.account is None:
            self.label_status.setText("Status: Create or load an account first.")
            return

        amount = self.validate_amount()

        if amount is None:
            return

        if self.account.deposit(amount):
            self.transactions.append(("Deposit", amount, self.account.get_balance()))

            self.update_display()
            self.update_transactions()
            self.input_amount.clear()

            self.label_status.setText(f"Status: Successfully deposited ${amount:,.2f}.")
        else:
            self.label_status.setText("Status: Deposit failed.")

    def withdraw(self) -> None:
        if self.account is None:
            self.label_status.setText("Status: Create or load an account first.")
            return

        amount = self.validate_amount()

        if amount is None:
            return

        if self.account.withdraw(amount):
            self.transactions.append(("Withdrawal", amount, self.account.get_balance()))

            self.update_display()
            self.update_transactions()
            self.input_amount.clear()

            self.label_status.setText(f"Status: Successfully withdrew ${amount:,.2f}.")
        else:
            self.label_status.setText("Status: Insufficient available funds.")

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

    def update_transactions(self) -> None:
            self.table_transactions.setRowCount(len(self.transactions))
    
            for row, (transaction, amount, balance) in enumerate(self.transactions):
                self.table_transactions.setItem(row, 0, QTableWidgetItem(transaction))
                self.table_transactions.setItem(row, 1, QTableWidgetItem(f"${amount:,.2f}"))
                self.table_transactions.setItem(row, 2, QTableWidgetItem(f"${balance:,.2f}"))

    def save_account(self) -> None:
        if self.account is None:
            self.label_status.setText("Status: No account to save.")
            return 

        file_path, _ = QFileDialog.getSaveFileName(
            self, 
            "Save Account", 
            "account.csv", 
            "CSV Files (*.csv)"
        )

        if not file_path:
            return

        if not file_path.lower().endswith(".csv"):
            file_path += ".csv"

        try:
            save_account(self.account, file_path)

            self.label_status.setText("Status: Account saved successfully.")

        except OSError:
            self.label_status.setText("Status: Unable to save account.")

    def load_account(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Load Account",
            "",
            "CSV Files (*.csv)"
        )

        if not file_path:
            return

        try:
            self.account = load_account(file_path)

            self.transactions.clear()
            self.table_transactions.setRowCount(0)

            self.input_name.setText(self.account.get_name())

            if isinstance(self.account, SavingAccount):
                self.combo_type.setCurrentText("Savings")
            else:
                self.combo_type.setCurrentText("Standard")

            self.update_display()

            self.label_status.setText("Status: Account loaded successfully.")

        except OSError:
            self.label_status.setText("Status: Unable to open account file.")

        except (ValueError, KeyError, TypeError, csv.Error):
            self.label_status.setText("Status: Invalid account file.")

    def export_history(self) -> None:
        if not self.transactions:
            self.label_status.setText("Status: No transactions to export.")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Export Transactions",
            "transactions.csv",
            "CSV Files (*.csv)"
        )

        if not file_path:
            return

        if not file_path.lower().endswith(".csv"):
            file_path += ".csv"

        try:
            export_transactions(self.transactions, file_path)

            self.label_status.setText("Status: Transactions exported successfully.")

        except OSError:
            self.label_status.setText("Status: Unable to export transactions.")