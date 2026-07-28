age = int(input("What is your age? "))

if age < 12:
    price = 5
elif age >= 65:
    price = 7
else:
    price = 10

print(f"The ticket price is ${price}")