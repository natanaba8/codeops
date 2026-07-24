from collections import deque
import heapq

# ==========================================================
# 1. Binary Search Tree (BST)
# ==========================================================

print("1. Binary Search Tree")

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)

    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)

balances = [500, 200, 700, 100, 300, 600, 800]

root = None
for balance in balances:
    root = insert(root, balance)

print("In-order Traversal (Sorted):")
inorder(root)
print()

# ==========================================================
# 2. Tree Height
# ==========================================================

print("\n2. Tree Height")

def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))

print("Tree Height:", height(root))

# ==========================================================
# 3. Breadth-First Search (BFS)
# ==========================================================

print("\n3. Breadth-First Search")

graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": []
}

def bfs(graph, start):
    visited = set()
    queue = deque([start])

    while queue:
        vertex = queue.popleft()

        if vertex not in visited:
            visited.add(vertex)

            for neighbor in graph[vertex]:
                if neighbor not in visited:
                    queue.append(neighbor)

    return visited

print("Reachable Vertices:", bfs(graph, "A"))

# ==========================================================
# 4. Depth-First Search (DFS)
# ==========================================================

print("\n4. Depth-First Search")

def dfs(graph, start, visited=None):
    if visited is None:
        visited = []

    visited.append(start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)

    return visited

print("DFS Visit Order:", dfs(graph, "A"))

# BFS visit order for comparison
def bfs_order(graph, start):
    visited = []
    queue = deque([start])

    while queue:
        vertex = queue.popleft()

        if vertex not in visited:
            visited.append(vertex)

            for neighbor in graph[vertex]:
                if neighbor not in visited:
                    queue.append(neighbor)

    return visited

print("BFS Visit Order:", bfs_order(graph, "A"))

# ==========================================================
# 5. Priority Queue using heapq
# ==========================================================

print("\n5. Priority Queue")

tasks = []

heapq.heappush(tasks, (3, "Write report"))
heapq.heappush(tasks, (1, "Pay bills"))
heapq.heappush(tasks, (5, "Exercise"))
heapq.heappush(tasks, (2, "Attend meeting"))
heapq.heappush(tasks, (4, "Read emails"))

print("Tasks by Priority:")

while tasks:
    priority, task = heapq.heappop(tasks)
    print(f"Priority {priority}: {task}")