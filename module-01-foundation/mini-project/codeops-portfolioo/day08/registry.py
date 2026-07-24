from bank import Account


def binary_search(numbers, target):
    """Binary search that returns the index of target or -1."""

    left = 0
    right = len(numbers) - 1

    while left <= right:
        mid = (left + right) // 2

        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


class AccountRegistry:
    def __init__(self):
        self.by_number = {}
        self.order = []

    def add(self, account):
        """Add an account."""
        self.by_number[account.number] = account
        self.order.append(account.number)

    def find(self, number):
        """O(1) dictionary lookup."""
        return self.by_number.get(number)

    def list_all(self):
        """Return accounts in insertion order."""
        return [self.by_number[num] for num in self.order]

    # -------------------------
    # Day 8
    # -------------------------

    def top_by_balance(self, n=5):
        """Return the top n accounts by balance."""
        accounts = sorted(
            self.by_number.values(),
            key=lambda account: account.balance,
            reverse=True,
        )
        return accounts[:n]

    def find_by_number(self, number):
        """Find an account using binary search."""
        numbers = sorted(self.by_number.keys())

        index = binary_search(numbers, number)

        if index == -1:
            return None

        return self.by_number[numbers[index]]

    def total_transactions(self, number):
        """Recursively total all transaction amounts."""
        account = self.find(number)

        if account is None:
            return 0

        return self._recursive_total(account.history)

    def _recursive_total(self, history):
        """Recursive helper."""
        if not history:
            return 0

        transaction_type, amount = history[-1]

        return amount + self._recursive_total(history[:-1])