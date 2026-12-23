class Hero:
    def __init__(self, name, joon):
        self.name = name
        self.joon = joon
h1 = Hero("Rostam", 100)
h2 = Hero("Div", 80)
print(h1.name, h1.joon)
print(h2.name, h2.joon)

# Try it: remove the # below. Python says joon is missing (TypeError).
# h3 = Hero("Sohrab")
