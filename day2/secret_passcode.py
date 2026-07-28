secret_passcode = "mutant creeper"
user_guess = input("Speak the passcode to enter the castle: ")

if user_guess == secret_passcode:
    print("Access Granted! The heavy drawbridge opens.")
elif user_guess == "sword":
   print("Close! That's a weapon, not the passcode!")
else: 
   print("The guards throw you in the moat!") 







