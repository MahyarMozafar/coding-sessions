# Day 33: Parameters and arguments (the mind-reading number: always 3) (the code from the video)

# def trick(n): the 4 steps, trick(7)
def trick(n):
    x = n * 2
    x = x + 6
    x = x // 2
    print(x - n)
trick(7)

# any number: trick(100), trick(1000000) → 3, 3, 3; why always 3 (the whole program again)
def trick(n):
    x = n * 2
    x = x + 6
    x = x // 2
    print(x - n)
trick(7)
trick(100)
trick(1000000)

