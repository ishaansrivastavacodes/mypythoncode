total_slices = int(input("Enter total pizza slices: "))
num_friends = int(input("Enter number of friends: "))

slices_per_friend = total_slices // num_friends
leftover_slices = total_slices % num_friends

print(f"Each friend gets {slices_per_friend} slice(s).")
print(f"Leftover slices for the dog: {leftover_slices}")
