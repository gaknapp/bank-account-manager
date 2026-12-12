# AI assisted with application initialization, GUI integration,
# file handling, and documentation.

import csv
import math

from PyQt6.QtWidgets import QFileDialog, QMainWindow, QTableWidgetItem

from accounts import Account, SavingAccount
from gui import Ui_MainWindow
from storage import export_transactions, load_account, save_account

class Logic(QMainWindow, Ui_MainWindow):
    """Connects the graphical interface to account operations and data storage."""
    def __init__(self) -> None:
        """Initializes the graphical interface and connects application controls."""
        super().__init__()
        self.setupUi(self) 

        # Store the active account and its session-specific transaction history.
        self.account: Account | None = None
        self.transactions: list[tuple[str, float, float]] = []

        # Connect each interface button to its corresponding method.
        self.button_create.clicked.connect(self.create_account)
        self.button_deposit.clicked.connect(self.deposit)
        self.button_withdraw.clicked.connect(self.withdraw)
        self.button_save.clicked.connect(self.save_account)
        self.button_load.clicked.connect(self.load_account)
        self.button_export.clicked.connect(self.export_history)

        self.update_display()

    def create_account(self) -> None:
        """Creates a standard or savings account using the provided information."""
        name = self.input_name.text().strip()
        account_type = self.combo_type.currentText()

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

        # Reset transaction history when a new account is created.
        self.transactions.clear()
        self.table_transactions.setRowCount(0)

        self.update_display()

        self.label_status.setText(f"Status: Account created for {name}.")

    def validate_amount(self) -> float | None:
        """Validates transaction input and returns a valid amount or None."""
        try:
            amount = float(self.input_amount.text().strip())

            # Reject non-finite, negative, and zero transaction amounts.
            if not math.isfinite(amount) or amount <= 0:
                raise ValueError

            # Prevent transactions involving fractions of a cent.
            if amount != round(amount, 2):
                self.label_status.setText("Status: Amount cannot exceed two decimal places.")
                return None

            return amount

        except ValueError:
            self.label_status.setText("Status: Enter a valid positive amount.")
            return None

    def deposit(self) -> None:
        """Processes a deposit and updates the displayed account information."""
        if self.account is None:
            self.label_status.setText("Status: Create or load an account first.")
            return

        amount = self.validate_amount()

        if amount is None:
            return

        if self.account.deposit(amount):
            # Record the successful transaction and resulting account balance.
            self.transactions.append(("Deposit", amount, self.account.get_balance()))

            self.update_display()
            self.update_transactions()
            self.input_amount.clear()

            self.label_status.setText(f"Status: Successfully deposited ${amount:,.2f}.")
        else:
            self.label_status.setText("Status: Deposit failed.")

    def withdraw(self) -> None:
        """Processes a withdrawal and updates the displayed account information."""
        if self.account is None:
            self.label_status.setText("Status: Create or load an account first.")
            return

        amount = self.validate_amount()

        if amount is None:
            return

        if self.account.withdraw(amount):
            # Record the successful transaction and resulting account balance.
            self.transactions.append(("Withdrawal", amount, self.account.get_balance()))

            self.update_display()
            self.update_transactions()
            self.input_amount.clear()

            self.label_status.setText(f"Status: Successfully withdrew ${amount:,.2f}.")
        else:
            self.label_status.setText("Status: Insufficient available funds.")

    def update_display(self) -> None:
        """Updates the interface with the current account information."""
        # Display default account information when no account is active.
        if self.account is None:
            self.label_holder_value.setText("N/A")
            self.label_type_value.setText("N/A")
            self.label_balance_value.setText("$0.00")
            return

        self.label_holder_value.setText(self.account.get_name())

        if isinstance(self.account, SavingAccount):
            self.label_type_value.setText("Savings")
        else:
            self.label_type_value.setText("Standard")

        self.label_balance_value.setText(f"${self.account.get_balance():,.2f}")

    def update_transactions(self) -> None:
            """Populates the transaction table with recorded transactions."""
            self.table_transactions.setRowCount(len(self.transactions))

            # Populate each table row using the stored transaction records.
            for row, (transaction, amount, balance) in enumerate(self.transactions):
                self.table_transactions.setItem(row, 0, QTableWidgetItem(transaction))
                self.table_transactions.setItem(row, 1, QTableWidgetItem(f"${amount:,.2f}"))
                self.table_transactions.setItem(row, 2, QTableWidgetItem(f"${balance:,.2f}"))

    def save_account(self) -> None:
        """Allows the user to save the active account to a CSV file."""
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

        # Ensure the exported file uses the CSV extension.
        if not file_path.lower().endswith(".csv"):
            file_path += ".csv"

        try:
            save_account(self.account, file_path)

            self.label_status.setText("Status: Account saved successfully.")

        except OSError:
            self.label_status.setText("Status: Unable to save account.")

    def load_account(self) -> None:
        """Loads a saved account and updates the graphical interface."""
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

            # Clear transaction history because only account information is restored.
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
        """Allows the user to export transaction history to a CSV file."""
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

        # Ensure the exported file uses the CSV extension.
        if not file_path.lower().endswith(".csv"):
            file_path += ".csv"

        try:
            export_transactions(self.transactions, file_path)

            self.label_status.setText("Status: Transactions exported successfully.")

        except OSError:
            self.label_status.setText("Status: Unable to export transactions.")