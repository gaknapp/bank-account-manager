class Account:
    def __init__(self, name, balance=0):
        self.__account_name = name
        self.__account_balance = balance
        self.set_balance(self.__account_balance)

    def deposit(self, amount):
        if amount <= 0:
            return False

        self.set_balance(self.get_balance() + amount)
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.get_balance():
            return False

        self.set_balance(self.get_balance() - amount)
        return True

    def get_balance(self):
        return self.__account_balance

    def get_name(self):
        return self.__account_name

    def set_balance(self, value):
        if value < 0:
            self.__account_balance = 0
        else:
            self.__account_balance = value

    def set_name(self, value):
        self.__account_name = value

    def __str__(self):
        return f"Account name = {self.get_name()}, Account balance = {self.get_balance():.2f}"

class SavingAccount(Account):
    MINIMUM = 100
    RATE = 0.02

    def __init__(self, name):
        super().__init__(name, self.MINIMUM)
        self.__deposit_count = 0

    def apply_interest(self):
        self.set_balance(
            self.get_balance() * (1 + self.RATE)
        )

    def deposit(self, amount):
        if super().deposit(amount):
            self.__deposit_count += 1

            if self.__deposit_count % 5 == 0:
                self.apply_interest()

            return True
        
        return False

    def withdraw(self, amount):
        if amount <= 0:
            return False

        if self.get_balance() - amount < self.MINIMUM:
            return False

        return super().withdraw(amount)

    def set_balance(self, value):
        if value < self.MINIMUM:
            value = self.MINIMUM

        super().set_balance(value)

    def __str__(self):
        return f"SAVING ACCOUNT: {super().__str__()}"
