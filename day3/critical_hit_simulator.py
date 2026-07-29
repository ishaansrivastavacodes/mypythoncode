import random

base_damage = 20
multiplier = random.randint(1, 3)
final_damage = base_damage * multiplier
print(final_damage)
if multiplier == 3:
    print("CRITICAL HIT!")
