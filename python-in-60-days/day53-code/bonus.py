# Day 53 secret (Instagram DM «شانس»): your hero is born with random health.
# Then it walks through 7 rooms. Will it come out alive? Every run is different.
# Run it: python3 bonus.py

import random          # Day 37
import time


class Hero:            # the mould from today's video
    def __init__(self, name, joon):
        self.name = name
        self.joon = joon


name = input("Your hero's name (Enter = Rostam): ").strip() or "Rostam"
me = Hero(name, random.randint(50, 150))    # born in one line, with luck!
print()
print(me.name, "is born with", me.joon, "joon")

# what can be in a room: (what happens, how your joon changes)
rooms = [("A wolf attacks!", -30), ("You find some bread.", 15), ("A trap!", -25),
         ("A magic apple!", 30), ("The Div hits you!", -45)]

for number in range(1, 8):                  # 7 rooms
    time.sleep(0.8)
    text, change = random.choice(rooms)
    me.joon = max(me.joon + change, 0)      # never below 0
    print("Room", number, ":", text, "-> joon", me.joon)
    if me.joon == 0:
        break

print()
if me.joon > 0:
    print(me.name, "came out ALIVE with", me.joon, "joon!")
else:
    print(me.name, "did not make it... run it again!")
