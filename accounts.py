# Based on my original Lab 9 submission.
# AI assisted with type hinting, persistent account state, and documentation.

class Account:
    """Represents a standard bank account with deposit and withdrawal functionality."""
    def __init__(self, name, balance=0) -> None:
        """Initializes the account with a name and starting balance."""
        self.__account_name = name
        self.__account_balance = balance
        self.set_balance(self.__account_balance)

    def deposit(self, amount) -> bool:
        """Deposits a positive amount and returns whether the transaction succeeded."""
        if amount <= 0:
            return False

        self.set_balance(self.get_balance() + amount)
        return True

    def withdraw(self, amount) -> bool:
        """Withdraws funds if the amount is valid and sufficient funds exist."""
        if amount <= 0 or amount > self.get_balance():
            return False

        self.set_balance(self.get_balance() - amount)
        return True

    def get_balance(self) -> float:
        """Returns the current account balance."""
        return self.__account_balance

    def get_name(self) -> str:
        """Returns the account holder's name."""
        return self.__account_name

    def set_balance(self, value) -> None:
        """Updates the balance while preventing negative balances."""
        if value < 0:
            self.__account_balance = 0
        else:
            self.__account_balance = value

    def set_name(self, value) -> None:
        """Updates the account holder's name."""
        self.__account_name = value

    def __str__(self) -> str:
        """Returns a formatted representation of the account."""
        return f"Account name = {self.get_name()}, Account balance = {self.get_balance():.2f}"

class SavingAccount(Account):
    """Represents a savings account with a minimum balance and automatic interest."""
    MINIMUM = 100
    RATE = 0.02

    def __init__(self, name: str, balance: float = MINIMUM, deposit_count: int = 0) -> None:
        """Initializes a savings account with a balance and deposit count."""
        super().__init__(name, balance)

        if deposit_count < 0:
            raise ValueError("Deposit count cannot be negative")

        self.__deposit_count = deposit_count

    def get_deposit_count(self) -> int:
        """Returns the number of successful deposits."""
        return self.__deposit_count

    def apply_interest(self) -> None:
        """Applies interest to the current account balance."""
        self.set_balance(self.get_balance() * (1 + self.RATE))

    def deposit(self, amount) -> bool:
        """Processes a deposit and applies interest after every fifth successful deposit."""
        if super().deposit(amount):
            self.__deposit_count += 1

            if self.__deposit_count % 5 == 0:
                self.apply_interest()

            return True
        
        return False

    def withdraw(self, amount) -> bool:
        """Withdraws funds while maintaining the required minimum balance."""
        if amount <= 0:
            return False

        if self.get_balance() - amount < self.MINIMUM:
            return False

        return super().withdraw(amount)

    def set_balance(self, value) -> None:
        """Updates the balance while enforcing the savings account minimum."""
        if value < self.MINIMUM:
            value = self.MINIMUM

        super().set_balance(value)

    def __str__(self) -> str:
        """Returns a formatted representation of the savings account."""
        return f"SAVING ACCOUNT: {super().__str__()}"
