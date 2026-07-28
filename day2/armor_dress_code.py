temperature = int(input("What is the temperature? "))

if temperature > 80:
    print("Equip Desert Robes")
elif 50 <= temperature <= 80:
    print("Equip Leather Armor")
else:
    print("Equip Heavy Winter Coat")
