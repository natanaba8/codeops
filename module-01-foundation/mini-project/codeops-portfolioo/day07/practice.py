from bank import AccountFactory, SMSAlert, AuditLog
from registry import AccountRegistry

# Create registry
registry = AccountRegistry()

# Create observers
sms = SMSAlert()
audit = AuditLog()

# Create accounts
acc1 = AccountFactory.create("savings", "Alice", "S001", 5000)
acc2 = AccountFactory.create("current", "Bob", "C001", 1000)

# Subscribe observers
for acc in (acc1, acc2):
    acc.subscribe(sms)
    acc.subscribe(audit)

# Add accounts to registry
registry.add(acc1)
registry.add(acc2)

print("=== Find Account (O(1)) ===")
print(registry.find("S001"))

print("\n=== All Accounts ===")
for account in registry.list_all():
    print(account)

print("\n=== Transactions ===")
acc1.deposit(500)
acc1.withdraw(200)

print("History:", acc1.history)

print("\nUndo last transaction")
acc1.undo_last()

print("Balance:", acc1.balance)
print("History:", acc1.history)

print("\nUndo again")
acc1.undo_last()

print("Balance:", acc1.balance)
print("History:", acc1.history)