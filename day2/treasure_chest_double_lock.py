key_color = input("Enter key color: ")
pin_number = int(input("Enter pin number: "))

if key_color == "gold" and pin_number == 777:
    print("Treasure chest unlocked!")
else:
    print("Access denied. Wrong key or pin.")
