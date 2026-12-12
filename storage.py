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
    pass

def export_transactions() -> None:
    pass