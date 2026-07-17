# Step 1: Store bill total and number of people
bill_total = 1200  # ETB
num_people = 4

# List of friends
friends = ["Abel", "Sara", "Miki", "Hana"]

# Step 2: Function to split the bill
def split_bill(total, people, tip_rate=0.10):
    total_with_tip = total + (total * tip_rate)
    return total_with_tip / people

# Step 3: Compute per-person amount
share = split_bill(bill_total, num_people)

print(f"Total bill: ETB {bill_total}")
print(f"Each person pays: ETB {share:.2f}\n")

# Step 4: Loop through names and print each person's share
for name in friends:
    print(f"{name} pays ETB {share:.2f}")