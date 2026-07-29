total_gold = int(input("Total gold coins: "))
party_members = int(input("Total party members: "))
leftover = total_gold // party_members
gold_per_person = int((total_gold - leftover) / party_members)
print(gold_per_person)
print(leftover)
