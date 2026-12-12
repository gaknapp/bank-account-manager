# AI assisted with CSV storage implementation, data validation, and documentation.

import csv
import math

from accounts import Account, SavingAccount

def save_account(account: Account, file_path: str) -> None:
    """Saves the current account information to a CSV file."""
    account_type = "Standard"
    deposit_count = 0

    # Preserve the deposit count for savings accounts so the interest cycle
    # can continue after the account is loaded.

    if isinstance(account, SavingAccount):
        account_type = "Saving"
        deposit_count = account.get_deposit_count()

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Name", "Type", "Balance", "DepositCount"])

        writer.writerow([
            account.get_name(),
            account_type,
            account.get_balance(),
            deposit_count
        ])

def load_account(file_path: str) -> Account:
    """Validates saved account data and reconstructs the corresponding account object."""
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, strict=True)

        # Ensure the CSV follows the expected account storage format.
        if reader.fieldnames != ["Name", "Type", "Balance", "Deposit Count"]:
            raise ValueError("Invalid CSV headers.")

        account_data = next(reader, None)

        if account_data is None:
            raise ValueError("The account file is empty.")

        if None in account_data or None in account_data.values():
            raise ValueError("Invalid account data.")

        # Each account file should contain exactly one account.
        if next(reader, None) is not None:
            raise ValueError("Multiple accounts found.")

        name = account_data["Name"].strip()
        account_type = account_data["Type"]
        balance = float(account_data["Balance"])
        deposit_count = int(account_data["Deposit Count"])

        if not name:
            raise ValueError("Account name cannot be empty.")

        # Reject invalid numeric values before reconstructing the account.
        if not math.isfinite(balance) or balance < 0:
            raise ValueError("Invalid account balance.")

        if deposit_count < 0:
            raise ValueError("Invalid deposit count.")

        # Reconstruct the appropriate account type using the saved information.
        if account_type == "Standard":
            if deposit_count != 0:
                raise ValueError("Invalid standard account deposit count.")

            return Account(name, balance)

        elif account_type == "Savings":
            if balance < SavingAccount.MINIMUM:
                raise ValueError("Invalid savings account balance.")

            return SavingAccount(name, balance, deposit_count)

        else:
            raise ValueError("Invalid account type.")

def export_transactions(transactions: list[tuple[str, float, float]], file_path: str) -> None:
    """Exports recorded transactions and resulting balances to a CSV file."""
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Transaction", "Amount", "Balance"])

        # Write each transaction while formatting monetary values to two decimal places.
        for transaction, amount, balance in transactions:
            writer.writerow([
                transaction, 
                f"{amount:.2f}",
                f"{balance:.2f}"
            ])