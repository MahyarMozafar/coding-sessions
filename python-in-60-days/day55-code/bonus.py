from random import choice


class Animal:
    def __init__(self, name):
        self.name = name
        self.score = 0

    def eat(self):
        self.score += 1
        print(self.name, "says Yum!")


class Cat(Animal):
    def meow(self):
        print("Meow!")


class Dog(Animal):
    def bark(self):
        print("Woof!")


p = Cat("Pashmak")
h = Dog("Hapu")
print("Who is hungry? Feed the right pet 5 times!")

for turn in range(1, 6):
    print("Round", turn)
    hungry = choice([p, h])
    if hungry == p:
        p.meow()
    else:
        h.bark()

    answer = input("1 = Pashmak, 2 = Hapu: ").strip()
    while answer not in ["1", "2"]:
        answer = input("Please enter 1 or 2: ").strip()

    if answer == "1":
        pet = p
    else:
        pet = h

    if pet == hungry:
        pet.eat()
    else:
        print("Oops! It was", hungry.name)

print("Pashmak:", p.score, "Hapu:", h.score)
print("Your score:", p.score + h.score, "/ 5")
