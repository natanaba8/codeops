class Account:
    def __init__(self, owner, number, balance=0):
        self.owner = owner
        self.account_number = number
        self.__balance = balance

    # Read-only property
    @property
    def balance(self):
        return self.__balance

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        self.__balance += amount
        print(f"Deposited ETB {amount:.2f}")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        print(f"Withdrew ETB {amount:.2f}")

    # Print account statement
    def statement(self):
        print("\n------ Account Statement ------")
        print(f"Owner: {self.owner}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance: ETB {self.__balance:.2f}")
        print("-------------------------------")


# Test the class
if __name__ == "__main__":
    acc1 = Account("Abebe Kebede", "1001", 500)
    acc2 = Account("Natan", "1002")

    acc1.deposit(300)
    acc1.withdraw(200)
    acc1.statement()

    acc2.deposit(1000)
    acc2.statement()

    # Demonstrate error handling
    try:
        acc2.withdraw(2000)
    except ValueError as e:
        print("Error:", e)

    try:
        acc2.deposit(-50)
    except ValueError as e:
        print("Error:", e)

    # Read-only property
    print("\nCurrent Balance:", acc1.balance)