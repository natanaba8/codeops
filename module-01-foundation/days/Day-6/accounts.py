# Parent class
class Account:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    # Read-only balance
    @property
    def balance(self):
        return self.__balance

    # Protected method to update balance
    def _set_balance(self, amount):
        self.__balance = amount

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than 0.")
        else:
            self._set_balance(self.balance + amount)
            print(f"{amount} deposited.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
        elif amount > self.balance:
            print("Insufficient funds.")
        else:
            self._set_balance(self.balance - amount)
            print(f"{amount} withdrawn.")

    def statement(self):
        print(f"Account: {self.owner}")
        print(f"Balance: {self.balance}\n")


# Child class - Savings Account
class SavingsAccount(Account):
    def __init__(self, owner, account_number, balance, rate):
        super().__init__(owner, account_number, balance)
        self.rate = rate

    def add_interest(self):
        interest = self.balance * self.rate
        self.deposit(interest)

    def statement(self):
        print("Savings Account")
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}\n")


# Child class - Current Account
class CurrentAccount(Account):
    def __init__(self, owner, account_number, balance, overdraft):
        super().__init__(owner, account_number, balance)
        self.overdraft = overdraft

    # Override withdraw
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
        elif amount > self.balance + self.overdraft:
            print("Overdraft limit exceeded.")
        else:
            self._set_balance(self.balance - amount)
            print(f"{amount} withdrawn.")

    def statement(self):
        print("Current Account")
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")
        print(f"Overdraft: {self.overdraft}\n")


# Create accounts
account1 = Account("Abel", "1001", 500)

savings = SavingsAccount("Natan", "1002", 1000, 0.05)
savings.add_interest()

current = CurrentAccount("Selam", "1003", 300, 200)
current.withdraw(450)

# Polymorphism
accounts = [account1, savings, current]

print("Account Statements\n")

for account in accounts:
    account.statement()