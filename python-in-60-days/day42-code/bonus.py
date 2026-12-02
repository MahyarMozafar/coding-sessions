# Day 42 bonus: a Hafez fortune (fal-e Hafez).
# Make a wish, press Enter: Python reads hafez.txt (one verse per line) and picks one verse for you.
import random                                     # a module that picks things at random (Day 37)

with open("hafez.txt", encoding="utf-8") as f:    # today's lesson: read a file; utf-8 = so Persian letters read right
    verses = f.readlines()                        # a list: one verse per line

input("Niyat kon, bad Enter bezan... ")           # wait until you have made your wish
print(random.choice(verses).strip())              # one random verse, without the \n at its end
