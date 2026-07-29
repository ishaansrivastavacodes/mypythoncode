bot_choice = "rock"

user_choice = input("Your choice (rock/paper/scissor): ").strip().lower()

if user_choice == "paper":
    print("You Win!")
elif user_choice == "rock":
    print("Tie!")
else:
    print("You Lose!")
