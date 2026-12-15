# Day 44: sorted with key and lambda: Python sorts the month names by their first letter (Aban first, Farvardin 6th); key=lambda x: x[1] sorts them by their number (the code from the video)

# pairs (name, number); key=lambda x: x[1] sorts by the number
m = [("Mehr", 7), ("Aban", 8),
     ("Farvardin", 1)]
s = sorted(m, key=lambda x: x[1])
for x in s:
    print(x[0])

# the same lambda on the family's birthday months; s[0] = the first
t = [("Sara", 9), ("Baba", 11),
     ("Man", 2)]
s = sorted(t, key=lambda x: x[1])
print(s[0])

