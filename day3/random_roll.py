import random 

#Generate a random integer between 1 and 6 (like rolling a die)
dice_roll = random.randint(1, 6)
print("You rolled a:", dice_roll)

if dice_roll == 6:
    print("CRITICAL HIT!")