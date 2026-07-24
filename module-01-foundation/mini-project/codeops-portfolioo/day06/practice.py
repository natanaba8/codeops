from bank import (
    AccountFactory,
    SMSAlert,
    AuditLog,
    BankConfig,
)

# Create accounts using the factory
savings = AccountFactory.create("savings", "Natan", "N001", 5000)
current = AccountFactory.create("current", "Dawit", "D001", 1000)

# Create observers
sms = SMSAlert()
audit = AuditLog()

# Subscribe observers
savings.subscribe(sms)
savings.subscribe(audit)

current.subscribe(sms)
current.subscribe(audit)

print("---- Savings Account ----")
savings.deposit(500)
savings.withdraw(300)
savings.add_interest()

print()

print("---- Current Account ----")
current.withdraw(1500)  # Uses overdraft
current.deposit(700)

print()

print("---- Singleton Test ----")
config1 = BankConfig()
config2 = BankConfig()

print(config1 is config2)  # True
print("Interest Rate:", config1.interest_rate)
print("Overdraft Limit:", config1.overdraft_limit)