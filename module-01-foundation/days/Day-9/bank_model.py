from collections import deque


# ----------------------------
# Branch Tree
# ----------------------------
class Branch:
    def __init__(self, name):
        self.name = name
        self.children = []      # Sub-branches
        self.accounts = []      # Accounts in this branch

    def add_child(self, branch):
        self.children.append(branch)

    def add_account(self, account):
        self.accounts.append(account)

    def total_balance(self):
        """Recursively sum balances for this branch and all sub-branches."""
        total = sum(account.balance for account in self.accounts)

        for child in self.children:
            total += child.total_balance()

        return total


# ----------------------------
# Transfers Graph (BFS)
# ----------------------------
def bfs(transfers, start):
    """
    Breadth-First Search of the transfers graph.

    Args:
        transfers: dict of account_number -> list of recipients
        start: starting account number

    Returns:
        List of reachable account numbers.
    """
    visited = set()
    queue = deque([start])
    reachable = []

    while queue:
        current = queue.popleft()

        if current not in visited:
            visited.add(current)
            reachable.append(current)

            for neighbor in transfers.get(current, []):
                if neighbor not in visited:
                    queue.append(neighbor)

    return reachable