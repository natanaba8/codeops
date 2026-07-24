# 1. Temperature label
temperature = float(input("Enter the temperature in °C: "))

if temperature < 15:
    print("cold")
elif temperature <= 28:
    print("warm")
else:
    print("hot")

print()  # Blank line


# 2. Receipt loop
for number in range(1, 11):
    print(f"Receipt #{number}")

print()  # Blank line


# 3. Even numbers
print("Even numbers from 1 to 20:")
for number in range(1, 21):
    if number % 2 == 0:
        print(number)

print()  # Blank line


# 4. Discount function
def apply_discount(price, percent=10):
    return price - (price * percent / 100)


print("Discount tests:")
print(apply_discount(100))      # Uses default 10%
print(apply_discount(100, 20))  # Uses 20%

print()  # Blank line


# 5. Countdown
count = 5

while count >= 1:
    print(count)
    count -= 1

print("Liftoff!")