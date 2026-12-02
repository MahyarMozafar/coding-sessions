# Day 38 exercise: the guessing game, but after 10 wrong guesses you lose.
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
    if n == 10 and g != s:      # 10 guesses and still wrong
        print("Bakhti! Adad", s, "bood.")
        break                   # stop the loop (Day 17)
if g == s:                      # only a winner hears Afarin
    print("Afarin!", n, "hads")
