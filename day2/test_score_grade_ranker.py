score = int(input("Enter your score: "))

if score >= 90:
    rank = "S Rank"
elif score >= 80:
    rank = "A Rank"
elif score >= 70:
    rank = "B Rank"
else:
    rank = "Needs Training"

print(rank)

