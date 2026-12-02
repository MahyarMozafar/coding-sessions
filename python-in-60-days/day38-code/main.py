# Day 38: Mini project: the number guessing game (12 lines: random, input, if / elif, while, a counter) (the code from the video)

# one guess: the secret s, the guess g, if / elif; run → 50, Kamtar!
import random
s = random.randint(1, 100)
g = int(input("Hads? "))
if g < s:
    print("Bishtar!")
elif g > s:
    print("Kamtar!")

# the whole game: while until right + a counter n; run → 3 guesses
import random
s = random.randint(1, 100)
n = 0
g = 0
while g != s:
    g = int(input("Hads? "))
    n = n + 1
    if g < s:
        print("Bishtar!")
    elif g > s:
        print("Kamtar!")
print("Afarin!", n, "hads")

