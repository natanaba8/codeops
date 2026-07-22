class Account:
    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance  # Private balance

    # Read-only property
    @property
    def balance(self):
        return self.__balance

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than 0.")
        else:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than 0.")
        elif amount > self.__balance:
            print("Insufficient funds.")
        else:
            self.__balance -= amount
            print(f"Withdrew {amount}. New balance: {self.__balance}")


# Create two accounts
account1 = Account("Abel", "1001")
account2 = Account("Natan", "1002", 500)

# Transactions
account1.deposit(300)
account1.withdraw(100)
account1.withdraw(500)      # Overdraft

account2.deposit(-50)       # Invalid deposit
account2.deposit(200)
account2.withdraw(100)

# Check balances
print("\nFinal Balances")
print(f"{account1.owner}: {account1.balance}")
print(f"{account2.owner}: {account2.balance}")