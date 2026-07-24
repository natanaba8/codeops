import time
import bisect
from collections import deque

# ==========================================================
# 1. Big-O Examples
# ==========================================================

print("1. Big-O Examples")

# O(1) - List index (direct access)
numbers = [10, 20, 30, 40, 50]
print("List index:", numbers[2])

# O(n) - Single loop (visits every element once)
print("\nSingle Loop:")
for num in numbers:
    print(num)

# O(n^2) - Nested loop (every element paired with every other)
print("\nNested Loop:")
for i in numbers:
    for j in numbers:
        print(i, j)

# O(1) average - Dictionary lookup (hash table)
accounts = {"A001": "Alice", "A002": "Bob"}
print("\nDictionary lookup:", accounts["A002"])

# O(log n) - Binary search (halves search space each step)
sorted_numbers = [10, 20, 30, 40, 50, 60]
index = bisect.bisect_left(sorted_numbers, 40)
print("Binary search index:", index)

# ==========================================================
# 2. List vs Dict Lookup Timing
# ==========================================================

print("\n2. List vs Dict Lookup")

account_list = [f"ACC{i}" for i in range(100000)]
account_dict = {f"ACC{i}": i for i in range(100000)}

target = "ACC99999"

start = time.perf_counter()
target in account_list
list_time = time.perf_counter() - start

start = time.perf_counter()
target in account_dict
dict_time = time.perf_counter() - start

print(f"List lookup time: {list_time:.8f} seconds")
print(f"Dict lookup time: {dict_time:.8f} seconds")

# ==========================================================
# 3. Stack
# ==========================================================

print("\n3. Stack Example")

class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]

names = ["Alice", "Bob", "Charlie", "David"]

stack = Stack()

for name in names:
    stack.push(name)

print("Top of stack:", stack.peek())

reversed_names = []

while stack.items:
    reversed_names.append(stack.pop())

print("Reversed names:", reversed_names)

# ==========================================================
# 4. Queue using deque
# ==========================================================

print("\n4. Queue Example")

queue = deque()

customers = ["Alice", "Bob", "Charlie", "David", "Eva"]

for customer in customers:
    queue.append(customer)

while queue:
    print(queue.popleft(), "has been served.")

# ==========================================================
# 5. Singly Linked List
# ==========================================================

print("\n5. Singly Linked List")

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def push_front(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def print_all(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

linked_list = LinkedList()

linked_list.push_front("Alice")
linked_list.push_front("Bob")
linked_list.push_front("Charlie")

print("Linked List:")
linked_list.print_all()