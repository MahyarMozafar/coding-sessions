# Day 45 bonus: the connection finder (پارتی‌یاب). Who earns far more than everyone else?
#
# How to use it with YOUR file:
#   1. In Excel: File → Save As → CSV. Put the file next to this program.
#   2. The first column = the name, the second column = the salary (a number).
#      A title row (like "Name,Salary") is skipped by itself.
#   3. Run this file and type the file's name (or just press Enter for the sample file).
# Nothing leaves your computer: Python only reads the file.

import csv
import os

name = input("CSV file? (Enter = hoghoogh.csv) ") or "hoghoogh.csv"

if name == "hoghoogh.csv" and not os.path.exists(name):   # the sample file from the video
    with open(name, "w") as f:
        f.write("Ali,18\nSara,22\nMan,15\nPesar khale-ye rais,95\n")

rows = []   # (name, salary) pairs
# utf-8-sig: CSV files saved by Excel often start with a hidden mark; this reads them cleanly
with open(name, encoding="utf-8-sig") as f:
    for r in csv.reader(f):
        try:
            rows.append((r[0], float(r[1].replace(",", ""))))   # "1,500" → 1500.0
        except (ValueError, IndexError):   # a title row or an empty line (Day 40: try / except)
            pass

total = 0
for n, s in rows:
    total = total + s
avg = total / len(rows)
print("Average:", round(avg, 1))
print()

# from the biggest salary down (Day 44: key=lambda, reverse=True)
for n, s in sorted(rows, key=lambda r: r[1], reverse=True):
    times = round(s / avg, 1)          # how many times the average
    if times >= 2:
        print("🚩", n, "→", times, "x the average: Parti dare!")
    else:
        print("  ", n, "→", times, "x the average")
