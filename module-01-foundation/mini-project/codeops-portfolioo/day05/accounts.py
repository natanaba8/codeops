class Account:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.account_number = number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    # Protected helper for subclasses
    def _set_balance(self, amount):
        self.__balance = amount

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        self.__balance += amount
        print(f"Deposited ETB {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        print(f"Withdrew ETB {amount:.2f}")

    def statement(self):
        print("----- Account Statement -----")
        print(f"Owner: {self.owner}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance: ETB {self.balance:.2f}")
        print("-----------------------------")


class SavingsAccount(Account):
    def __init__(self, owner, number, balance=0, rate=0.05):
        super().__init__(owner, number, balance)
        self.rate = rate

    def add_interest(self):
        interest = self.balance * self.rate
        self.deposit(interest)

    def statement(self):
        print("=== Savings Account ===")
        super().statement()
        print(f"Interest Rate: {self.rate * 100:.1f}%")
        print()


class CurrentAccount(Account):
    def __init__(self, owner, number, balance=0, overdraft=1000):
        super().__init__(owner, number, balance)
        self.overdraft = overdraft

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        if self.balance - amount < -self.overdraft:
            raise ValueError("Overdraft limit exceeded.")

        self._set_balance(self.balance - amount)
        print(f"Withdrew ETB {amount:.2f}")

    def statement(self):
        print("=== Current Account ===")
        super().statement()
        print(f"Overdraft Limit: ETB {self.overdraft:.2f}")
        print()


# ----------------------
# Test Program
# ----------------------

acc1 = Account("Abebe", "1001", 500)
acc2 = SavingsAccount("Natan", "1002", 1000, 0.10)
acc3 = CurrentAccount("Dawit", "1003", 300, 500)

# Transactions
acc1.deposit(200)
acc1.withdraw(100)

acc2.add_interest()

acc3.withdraw(700)   # Balance becomes -400 (within overdraft)

# Polymorphism
accounts = [acc1, acc2, acc3]

print("\nACCOUNT STATEMENTS\n")

for account in accounts:
    account.statement()