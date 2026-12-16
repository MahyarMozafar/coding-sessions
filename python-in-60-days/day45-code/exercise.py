# Day 45 exercise: the total of all the salaries. What does this code print?
# Answer: 150. The loop goes over every row r of the file; r[1] is the salary column ('18'),
# int(...) turns the text into a number, and s adds them up: 18 + 22 + 15 + 95 = 150.
import csv

# the salary file from the video (made here, so this file runs on its own)
with open("hoghoogh.csv", "w") as f:
    f.write("Ali,18\nSara,22\nMan,15\nPesar khale-ye rais,95\n")

with open("hoghoogh.csv") as f:
    h = list(csv.reader(f))

s = 0
for r in h:
    s = s + int(r[1])
print(s)
