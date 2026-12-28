class Account:
    def __init__(self):
        self.cash = 100

    def take(self, amount):
        if amount > self.cash:
            print("Low funds")
        else:
            self.cash -= amount
            print(self.cash)


a = Account()
a.take(120)
a.take(30)
a.take(70)
