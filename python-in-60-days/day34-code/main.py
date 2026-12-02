# Day 34: return (seen, no reply: a function without return gives back None) (the code from the video)

# def crush(pm): only print, answer = crush(...), run → Seen, None
def crush(pm):
    print("Seen")
answer = crush("Salam!")
print(answer)

# print → return: the answer comes back (the whole program again)
def crush(pm):
    return "Sorry, dir didam!"
answer = crush("Salam!")
print(answer)

