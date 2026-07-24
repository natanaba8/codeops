stock = {}

# Load stock from file
try:
    with open("stock.txt", "r") as file:
        for line in file:
            item, qty = line.strip().split(",")
            stock[item] = int(qty)
except FileNotFoundError:
    print("No stock file yet — starting empty.")

# Function to adjust stock
def adjust(item, amount):
    stock[item] = stock.get(item, 0) + amount
    print(f"{item} updated. New quantity: {stock[item]}")

# Display current stock
print("\nCurrent Stock:")
for item, qty in stock.items():
    print(f"{item}: {qty}")

# Update stock
while True:
    choice = input("\nDo you want to update stock? (yes/no): ").lower()

    if choice == "yes":
        item = input("Enter item name: ")
        amount = int(input("Enter amount (+ to add, - to remove): "))
        adjust(item, amount)

    elif choice == "no":
        break

    else:
        print("Please enter yes or no.")

# Find low-stock items
low_stock = [item for item, qty in stock.items() if qty < 10]

print("\nLow Stock Items:")
if low_stock:
    for item in low_stock:
        print(f"- {item} ({stock[item]})")
else:
    print("No low-stock items.")

# Save updated stock back to file
with open("stock.txt", "w") as file:
    for item, qty in stock.items():
        file.write(f"{item},{qty}\n")

print("\nStock has been saved successfully.")