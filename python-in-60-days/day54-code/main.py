class Cat:
    def __init__(self, name):
        self.name = name
        self.joon = 3
    def play(self):
        self.joon = self.joon - 1
    def eat(self):
        self.joon = 3
p = Cat("Pashmak")
p.play()
p.play()
print(p.name, p.joon)
p.eat()
print(p.name, p.joon)
