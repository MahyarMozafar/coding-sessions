# Day 37 bonus: a backgammon (takhte-nard) dice program.
# Enter = throw the two dice, q = quit.
import random

print("Takhte-nard! Enter = tas bendaz, q = kharej sho")
while True:
    key = input("> ")
    if key == "q":
        print("Khoda hafez!")
        break
    a = random.randint(1, 6)       # die 1
    b = random.randint(1, 6)       # die 2
    if a == 6 and b == 6:
        msg = "Joft shish!"        # the best throw: 1 in 36
    elif a == b:
        msg = "Joft! 4 bar harekat kon."   # doubles: you move 4 times
    else:
        msg = "Jam: " + str(a + b)
    print(f"Tas: {a} {b}  {msg}")
