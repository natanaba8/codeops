import random

# ==========================================================
# 1. Recursive Functions
# ==========================================================

print("1. Recursive Functions")

def total(nums):
    if not nums:
        return 0
    return nums[0] + total(nums[1:])

def count_down(n):
    if n <= 0:
        return
    print(n)
    count_down(n - 1)

numbers = [10, 20, 30, 40, 50]
print("Sum:", total(numbers))

print("Countdown:")
count_down(5)

# ==========================================================
# 2. Binary Search
# ==========================================================

print("\n2. Binary Search")

def binary_search(items, target):
    left = 0
    right = len(items) - 1

    while left <= right:
        mid = (left + right) // 2

        if items[mid] == target:
            return mid
        elif items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

balances = [100, 200, 300, 400, 500, 600, 700]

target = 500
index = binary_search(balances, target)

print("Balances:", balances)
print("Target:", target)
print("Index:", index)

# ==========================================================
# 3. Merge Sort
# ==========================================================

print("\n3. Merge Sort")

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

def merge_sort(items):
    if len(items) <= 1:
        return items

    mid = len(items) // 2

    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    return merge(left, right)

random_list = [random.randint(1, 100) for _ in range(10)]

print("Original:", random_list)
print("Merge Sort:", merge_sort(random_list))
print("Python sorted():", sorted(random_list))
print("Match:", merge_sort(random_list) == sorted(random_list))

# ==========================================================
# 4. Sort with a Key
# ==========================================================

print("\n4. Sort by Balance (Descending)")

accounts = [
    ("Alice", 5000),
    ("Bob", 3200),
    ("Charlie", 7800),
    ("David", 4500)
]

sorted_accounts = sorted(accounts, key=lambda x: x[1], reverse=True)

print("Sorted Accounts:")
for name, balance in sorted_accounts:
    print(name, balance)

# ==========================================================
# 5. Two Pointers
# ==========================================================

print("\n5. Two Pointers")

def has_pair(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        current = nums[left] + nums[right]

        if current == target:
            return True
        elif current < target:
            left += 1
        else:
            right -= 1

    return False

sorted_numbers = [2, 4, 6, 8, 10, 12, 14]

target = 18

print("Numbers:", sorted_numbers)
print("Target:", target)
print("Pair Exists:", has_pair(sorted_numbers, target))