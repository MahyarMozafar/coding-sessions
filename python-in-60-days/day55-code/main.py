class Animal:
    def eat(self):
        print("Yum")

class Cat(Animal):
    def meow(self):
        print("Meow")

p = Cat()
p.meow()
p.eat()

class Dog(Animal):
    def bark(self):
        print("Woof")

h = Dog()
h.bark()
h.eat()
