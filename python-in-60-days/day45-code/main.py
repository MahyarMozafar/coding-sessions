# Day 45: CSV files: csv.reader turns each line of the leaked salary file into a list; max with key=lambda finds the top salary (the boss's nephew), min the lowest (me) (the code from the video)

# the file this lesson reads (made here, so the code runs on its own)
with open("hoghoogh.csv", "w") as f:
    f.write("Ali,18\nSara,22\nMan,15\nPesar khale-ye rais,95\n")

# CSV = a table with commas; csv.reader: each line → a list; max with key=lambda (the salary as a number)
import csv
with open("hoghoogh.csv") as f:
    h = list(csv.reader(f))
t = max(h, key=lambda r: int(r[1]))
print(t)

# max → min: the lowest salary (the whole program again)
import csv
with open("hoghoogh.csv") as f:
    h = list(csv.reader(f))
t = min(h, key=lambda r: int(r[1]))
print(t)

