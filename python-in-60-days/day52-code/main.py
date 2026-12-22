class Hero:
    pass
h1 = Hero()
h1.name = "Rostam"
h1.joon = 100
h2 = Hero()
h2.name = "Div"
h2.joon = 80
print(h1.name, h1.joon)
print(h2.name, h2.joon)
army = [Hero() for i in range(1000)]
print(len(army))
