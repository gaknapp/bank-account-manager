class Account:
    def __init__(self, name, balance=0) -> None:
        self.__account_name = name
        self.__account_balance = balance
        self.set_balance(self.__account_balance)

    def deposit(self, amount) -> bool:
        if amount <= 0:
            return False

        self.set_balance(self.get_balance() + amount)
        return True

    def withdraw(self, amount) -> bool:
        if amount <= 0 or amount > self.get_balance():
            return False

        self.set_balance(self.get_balance() - amount)
        return True

    def get_balance(self) -> float:
        return self.__account_balance

    def get_name(self) -> str:
        return self.__account_name

    def set_balance(self, value) -> None:
        if value < 0:
            self.__account_balance = 0
        else:
            self.__account_balance = value

    def set_name(self, value) -> None:
        self.__account_name = value

    def __str__(self) -> str:
        return f"Account name = {self.get_name()}, Account balance = {self.get_balance():.2f}"

class SavingAccount(Account):
    MINIMUM = 100
    RATE = 0.02

    def __init__(self, name: str, balance: float = MINIMUM, deposit_count: int = 0) -> None:
        super().__init__(name, balance)

        if deposit_count < 0:
            raise ValueError("Deposit count cannot be negative")

        self.__deposit_count = deposit_count

    def get_deposit_count(self) -> int:
        return self.__deposit_count

    def apply_interest(self) -> None:
        self.set_balance(self.get_balance() * (1 + self.RATE))

    def deposit(self, amount) -> bool:
        if super().deposit(amount):
            self.__deposit_count += 1

            if self.__deposit_count % 5 == 0:
                self.apply_interest()

            return True
        
        return False

    def withdraw(self, amount) -> bool:
        if amount <= 0:
            return False

        if self.get_balance() - amount < self.MINIMUM:
            return False

        return super().withdraw(amount)

    def set_balance(self, value) -> None:
        if value < self.MINIMUM:
            value = self.MINIMUM

        super().set_balance(value)

    def __str__(self) -> str:
        return f"SAVING ACCOUNT: {super().__str__()}"
