# Day 52 secret (Instagram DM «جنگ»): your hero fights the Div.
# Every run is a new fight. Who wins? Nobody knows before it ends!
# Run it: python3 bonus.py

import random          # Day 37
import time


class Hero:            # the mould from today's video
    pass


me = Hero()
me.name = input("Your hero's name (Enter = Rostam): ").strip() or "Rostam"
me.joon = 100          # health

div = Hero()           # the same mould, the enemy
div.name = "Div"
div.joon = 80          # less health, but the Div hits harder

while me.joon > 0 and div.joon > 0:        # fight while both are alive
    hit = random.randint(10, 30)
    div.joon = max(div.joon - hit, 0)      # never below 0
    print(me.name, "hits", hit, "->", div.name, "has", div.joon)
    time.sleep(0.7)

    if div.joon == 0:
        break

    hit = random.randint(15, 45)
    me.joon = max(me.joon - hit, 0)
    print(div.name, "hits", hit, "->", me.name, "has", me.joon)
    time.sleep(0.7)

print()
if me.joon > 0:
    print(me.name, "WINS!")
else:
    print("The Div wins... run it again!")
