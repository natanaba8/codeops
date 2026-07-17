# 1. Unique cities
cities = ["Addis Ababa", "Adama", "Hawassa", "Adama", "Bahir Dar", "Hawassa"]

unique_cities = set(cities)

print("1. Unique Cities")
for city in unique_cities:
    print(city)
print("Count:", len(unique_cities))

# ----------------------------

# 2. Price report
groceries = {
    "Rice": 120,
    "Milk": 80,
    "Bread": 35,
    "Sugar": 95,
    "Eggs": 150
}

print("\n2. Grocery Prices")
for item, price in groceries.items():
    print(f"{item}: ETB {price}")

# ----------------------------

# 3. Tax comprehension
prices = [100, 250, 400, 80]

prices_with_tax = [price * 1.15 for price in prices]

print("\n3. Prices with 15% Tax")
print(prices_with_tax)

# ----------------------------

# 4. Cheap items
cheap_items = [price for price in prices if price < 200]

print("\n4. Prices Under ETB 200")
print(cheap_items)

# ----------------------------

# 5. Write and read names.txt
with open("names.txt", "w") as file:
    file.write("Abel\n")
    file.write("Sara\n")
    file.write("Miki\n")

print("\n5. Customer Names")
with open("names.txt", "r") as file:
    for name in file:
        print(name.strip())

# ----------------------------

# 6. Safe division
print("\n6. Safe Division")

try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

except ValueError:
    print("Error: Please enter valid numbers.")