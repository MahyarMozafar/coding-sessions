# Day 54 secret (Instagram DM «پشمک»): a cat that gets hungry with the REAL clock,
# also while this program is closed! Come back in a few hours and look at its hearts.
# Run it: python3 bonus.py

import json            # Day 49
import os
import time

FILE = "pashmak.json"  # the cat lives in this file while the program is closed
HOURS = 4              # one heart less every 4 hours (try 0.01 to see it fast)


class Cat:             # the mould from today's video, with more methods
    def __init__(self, name, joon, last):
        self.name = name
        self.joon = joon
        self.last = last                   # the time of the last lost heart or meal

    def get_hungry(self):                  # THE SECRET: how much time has passed?
        one_heart = HOURS * 3600           # hours -> seconds
        lost = int((time.time() - self.last) // one_heart)
        if lost > 0:
            self.joon = max(self.joon - lost, 0)       # never below 0
            self.last = self.last + lost * one_heart
            print(self.name, "waited for you and got hungry!")

    def play(self):
        if self.joon == 0:
            print(self.name, "is too hungry to play. Food first!")
        else:
            self.joon = self.joon - 1
            print(self.name, "plays with you!")

    def eat(self):
        self.joon = 3
        self.last = time.time()
        print("Yum! Thank you!")

    def sleep(self):
        print("Zzz")

    def show(self):
        print(self.name, "<3 " * self.joon + "-- " * (3 - self.joon))

    def save(self):
        with open(FILE, "w") as f:
            json.dump({"name": self.name, "joon": self.joon, "last": self.last}, f)


if os.path.exists(FILE):                   # the cat is already yours
    with open(FILE) as f:
        data = json.load(f)
    cat = Cat(data["name"], data["joon"], data["last"])
else:                                      # the first time: a new cat
    name = input("Your cat's name (Enter = Pashmak): ").strip() or "Pashmak"
    cat = Cat(name, 3, time.time())

while True:
    cat.get_hungry()
    cat.show()
    cat.save()
    what = input("play / eat / sleep / bye: ").strip().lower()
    if what == "play":
        cat.play()
    elif what == "eat":
        cat.eat()
    elif what == "sleep":
        cat.sleep()
    elif what == "bye":
        print("Bye! Don't forget my food!")
        break
