import random

roll = random.randint(1, 100)

if roll > 90:
    print("LEGENDARY ITEM DROPPED!")
else:
    print("Common Item")