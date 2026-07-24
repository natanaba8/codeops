
from bank import AccountFactory


class AccountRegistry:
    def __init__(self):
        # O(1) account lookup
        self.by_number = {}

        # Preserve insertion order
        self.order = []

    def add(self, acc):
        """Add an account to the registry."""
        self.by_number[acc.number] = acc
        self.order.append(acc.number)

    def find(self, number):
        """Find an account in O(1)."""
        return self.by_number.get(number)

    def list_all(self):
        """Return accounts in insertion order."""
        return [self.by_number[number] for number in self.order]
    