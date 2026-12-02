# Day 37: Modules: import random (backgammon dice, then the car lottery) (the code from the video)

# import random; a, b = randint(1, 6); print(a, b); run, run again → 6 6
import random
a = random.randint(1, 6)
b = random.randint(1, 6)
print(a, b)

# the car lottery: random.choice(names), run → Sara (not you)
import random
names = ["Ali", "Sara", "Man"]
print(random.choice(names))

