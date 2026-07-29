#Build a Magic 8-Ball that picks a random answer (1 to 3) to respond to any question the user types in!
import random 

magic_ball = random.randint(1,3)
question = input("Ask me a question")




if (magic_ball == 1):
    print("Yes")
elif (magic_ball == 2):
    print("Maybe")
else:
    print("No")








