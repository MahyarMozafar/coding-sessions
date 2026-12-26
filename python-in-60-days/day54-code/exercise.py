# Day 54 exercise: teach your cat to sleep.

class Cat:
    def __init__(self, name):
        self.name = name
        self.joon = 3

    def play(self):
        self.joon = self.joon - 1

    def eat(self):
        self.joon = 3

    def sleep(self):       # the new method
        print("Zzz")


p = Cat("Pashmak")
p.sleep()
