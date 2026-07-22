# Alert Service (SRP)
class AlertService:
    def send_alert(self, message):
        print("SMS Alert:", message)


# Parent Class
class Account:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance
        self.observers = []

    @property
    def balance(self):
        return self.__balance

    # Update balance
    def _set_balance(self, amount):
        self.__balance = amount

    # Observer methods
    def subscribe(self, observer):
        self.observers.append(observer)

    def _notify(self, message):
        for observer in self.observers:
            observer.update(message)

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit must be greater than 0.")
        else:
            self._set_balance(self.balance + amount)
            print(f"{amount} deposited.")
            self._notify(f"{self.owner} deposited {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be greater than 0.")
        elif amount > self.balance:
            print("Insufficient funds.")
        else:
            self._set_balance(self.balance - amount)
            print(f"{amount} withdrawn.")
            self._notify(f"{self.owner} withdrew {amount}")

    def statement(self):
        print(f"Account: {self.owner}")
        print(f"Balance: {self.balance}\n")


# Savings Account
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


# Current Account
class CurrentAccount(Account):
    def __init__(self, owner, account_number, balance, overdraft):
        super().__init__(owner, account_number, balance)
        self.overdraft = overdraft

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal must be greater than 0.")
        elif amount > self.balance + self.overdraft:
            print("Overdraft limit exceeded.")
        else:
            self._set_balance(self.balance - amount)
            print(f"{amount} withdrawn.")
            self._notify(f"{self.owner} withdrew {amount}")

    def statement(self):
        print("Current Account")
        print(f"Owner: {self.owner}")
        print(f"Balance: {self.balance}")
        print(f"Overdraft: {self.overdraft}\n")


# Observer
class SMSAlert:
    def update(self, message):
        alert = AlertService()
        alert.send_alert(message)


# Factory
class AccountFactory:
    @staticmethod
    def create(kind, owner, account_number, balance, extra):
        if kind == "savings":
            return SavingsAccount(owner, account_number, balance, extra)
        elif kind == "current":
            return CurrentAccount(owner, account_number, balance, extra)
        else:
            print("Invalid account type.")
            return None


# --------------------
# Test the program
# --------------------

# Create accounts using the factory
account1 = AccountFactory.create("savings", "Natan", "1001", 1000, 0.05)
account2 = AccountFactory.create("current", "Abel", "1002", 500, 300)

# Create observer
sms = SMSAlert()

# Subscribe observer
account1.subscribe(sms)
account2.subscribe(sms)

# Transactions
account1.deposit(200)
account1.add_interest()

account2.withdraw(700)
account2.deposit(100)

# Statements
accounts = [account1, account2]

print("\nAccount Statements\n")

for account in accounts:
    account.statement()