from bank import AccountFactory
from registry import AccountRegistry

# Create registry
registry = AccountRegistry()

# Create accounts
acc1 = AccountFactory.create("savings", "Dawit", "A100", 5000)
acc2 = AccountFactory.create("current", "Abebe", "A101", 1200)
acc3 = AccountFactory.create("savings", "Selam", "A102", 9000)
acc4 = AccountFactory.create("current", "Bruk", "A103", 2500)

# Add accounts
registry.add(acc1)
registry.add(acc2)
registry.add(acc3)
registry.add(acc4)

# Perform transactions
acc1.deposit(500)
acc1.withdraw(200)

acc2.deposit(100)

acc3.withdraw(1000)
acc3.deposit(200)

acc4.deposit(300)

# ----------------------------
# Top balances
# ----------------------------
print("Top 3 Accounts")

for account in registry.top_by_balance(3):
    print(account)

# ----------------------------
# Binary search
# ----------------------------
print("\nFind Account A102")

account = registry.find_by_number("A102")

if account:
    print(account)
else:
    print("Not found")

# ----------------------------
# Recursive total
# ----------------------------
print("\nTransaction Total")

print("Dawit:", registry.total_transactions("A100"))
print("Selam:", registry.total_transactions("A102"))