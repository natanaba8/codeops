stock = {}

# Read stock from file
try:
    with open("stock.txt", "r") as file:
        for line in file:
            item, qty = line.strip().split(",")
            stock[item] = int(qty)
except FileNotFoundError:
    print("No stock file found. Starting with an empty inventory.")

# Function to update stock
def adjust(item, amount):
    stock[item] = stock.get(item, 0) + amount

# Display current stock
print("\nCurrent Stock:")
for item, qty in stock.items():
    print(f"{item}: {qty}")

# Update stock
item = input("\nEnter item name: ")
amount = int(input("Enter quantity to add (+) or remove (-): "))
adjust(item, amount)

# Show updated stock
print("\nUpdated Stock:")
for item, qty in stock.items():
    print(f"{item}: {qty}")

# Low stock report
low_stock = [item for item, qty in stock.items() if qty < 10]

print("\nLow Stock Items:")
if low_stock:
    for item in low_stock:
        print(item)
else:
    print("No low stock items.")

# Save updated stock back to file
with open("stock.txt", "w") as file:
    for item, qty in stock.items():
        file.write(f"{item},{qty}\n")

print("\nStock saved successfully.")