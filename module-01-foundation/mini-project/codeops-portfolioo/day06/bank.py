from abc import ABC, abstractmethod


# -----------------------------
# Singleton Pattern
# -----------------------------
class BankConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.interest_rate = 0.05
            cls._instance.overdraft_limit = 1000
        return cls._instance


# -----------------------------
# Observer Pattern
# -----------------------------
class Observer(ABC):
    @abstractmethod
    def update(self, message):
        pass


class SMSAlert(Observer):
    def update(self, message):
        print(f"SMS Alert: {message}")


class AuditLog(Observer):
    def update(self, message):
        print(f"Audit Log: {message}")


# -----------------------------
# Account Base Class
# -----------------------------
class Account:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.number = number
        self.balance = balance
        self._observers = []

    # Observer methods
    def subscribe(self, observer):
        self._observers.append(observer)

    def _notify(self, message):
        for observer in self._observers:
            observer.update(message)

    # Balance logic
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")

        self.balance += amount
        self._notify(
            f"{self.owner} deposited {amount:.2f}. Balance: {self.balance:.2f}"
        )

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.balance:
            raise ValueError("Insufficient funds.")

        self.balance -= amount
        self._notify(
            f"{self.owner} withdrew {amount:.2f}. Balance: {self.balance:.2f}"
        )

    def __str__(self):
        return f"{self.owner} ({self.number}) - Balance: {self.balance:.2f}"


# -----------------------------
# Savings Account
# -----------------------------
class SavingsAccount(Account):
    def add_interest(self):
        config = BankConfig()
        interest = self.balance * config.interest_rate
        self.balance += interest
        self._notify(
            f"Interest added: {interest:.2f}. Balance: {self.balance:.2f}"
        )


# -----------------------------
# Current Account
# -----------------------------
class CurrentAccount(Account):
    def withdraw(self, amount):
        config = BankConfig()

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if self.balance - amount < -config.overdraft_limit:
            raise ValueError("Overdraft limit exceeded.")

        self.balance -= amount
        self._notify(
            f"{self.owner} withdrew {amount:.2f}. Balance: {self.balance:.2f}"
        )


# -----------------------------
# Factory Pattern
# -----------------------------
class AccountFactory:
    @staticmethod
    def create(kind, owner, number, balance=0):
        kind = kind.lower()

        if kind == "savings":
            return SavingsAccount(owner, number, balance)

        elif kind == "current":
            return CurrentAccount(owner, number, balance)

        raise ValueError(f"Unknown account type: {kind}")