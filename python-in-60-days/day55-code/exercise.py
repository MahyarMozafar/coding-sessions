class Animal:
    def eat(self):
        print("Yum")

    def sleep(self):
        print("Zzz")


class Cat(Animal):
    def meow(self):
        print("Meow")


class Dog(Animal):
    def bark(self):
        print("Woof")


p = Cat()
h = Dog()
p.sleep()
h.sleep()
