import csv
from accounts import Account, SavingAccount

def save_account(account: Account, file_path: str) -> None:
    account_type = "Standard"
    deposit_count = 0

    if isinstance(account, SavingAccount):
        account_type = "Saving"
        deposit_count = account.get_deposit_count()

    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Name", "Type", "Balance", "DepositCount"])

        writer.writerow([
            account.get_name(),
            account_type,
            account.get_balance(),
            deposit_count
        ])

def load_account(file_path: str) -> Account:
    with open(file_path, "r", newline="") as file:
        reader = csv.reader(file)
        account_data = next(reader, None)

        if account_data is None:
            raise ValueError("The account file is empty.")

        name = account_data["Name"]
        account_type = account_data["Type"]
        balance = float(account_data["Balance"])
        deposit_count = int(account_data["Deposit Count"])

        if account_type == "Standard":
            return Account(name, balance)

        elif account_type == "Savings":
            return SavingAccount(name, balance, deposit_count)

        else:
            raise ValueError("Invalid account type.")

def export_transactions(transactions: list[tuple[str, float, float]], file_path: str) -> None:
    with open(file_path, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Transaction", "Amount", "Balance"])

        for transaction, amount, balance in transactions:
            writer.writerow([
                transaction, 
                f"{amount:.2f}",
                f"{balance:.2f}"
            ])