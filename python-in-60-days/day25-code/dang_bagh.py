# Day 25, part 2: the weekend garden trip (the code from the reel «دنگ باغ»)
# Ali paid for the garden, Nima paid for the joojeh, Sara paid... nothing. Who owes whom?

names = ["Ali", "Nima", "Sara"]   # line 1: the friends
paid = [1500, 900, 0]             # line 2: what each one paid, in the same order (thousand toman)
share = sum(paid) // len(paid)    # line 3: sum adds all the money, len counts the people, // divides (no decimals)
for n, p in zip(names, paid):     # line 4: zip pairs each name with its money
    print(n, p - share)           # line 5: paid minus share: plus = gets money back, minus = owes money

# Ali 700    -> gets 700 back
# Nima 100   -> gets 100 back
# Sara -800  -> owes 800 (Sara, where is your wallet?)
