# Day 35 bonus: a tiny cafe menu with two default values.
# Press Enter without typing anything, and the default is used.

def order(drink="Chai", sugar=2):
    print("Yek", drink, "ba", sugar, "ta ghand")


drink = input("Che mikhori? (Enter = Chai) ")
sugar = input("Chand ta ghand? (Enter = 2) ")

if drink == "" and sugar == "":
    order()                          # both defaults
elif sugar == "":
    order(drink)                     # your drink, default sugar
elif drink == "":
    order(sugar=int(sugar))          # default drink, your sugar
else:
    order(drink, int(sugar))         # both yours
