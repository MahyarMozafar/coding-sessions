class Account:
    def __init__(self):
        self.cash = 100

    def take(self, amount):
        if amount <= 0:
            print("Use a positive amount")
        elif amount > self.cash:
            print("Low funds")
        else:
            self.cash -= amount
            print(self.cash)

    def add(self, amount):
        if amount <= 0:
            print("Use a positive amount")
        else:
            self.cash += amount
            print(self.cash)


a = Account()
a.take(120)
a.take(30)
a.take(70)
a.add(50)
a.take(20)
