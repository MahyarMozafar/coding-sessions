# Day 33 exercise: change the 6 to a 10. Now every number gives 5 (half of what you add).
def trick(n):
    x = n * 2
    x = x + 10
    x = x // 2
    print(x - n)


trick(7)
trick(100)
trick(1000000)
