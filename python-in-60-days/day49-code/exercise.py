# Day 49 exercise: what happens if you run fal.py WITHOUT running save.py first?
#
# Answer: an error, because fal.json does not exist yet:
#   FileNotFoundError: [Errno 2] No such file or directory: 'fal.json'
# save.py MAKES the file; fal.py only READS it. No file, nothing to read.
#
# Bonus: the same program, but it does not crash (try / except from Day 40):

import json, random

try:
    f = open("fal.json")
    fal = json.load(f)
    f.close()
    print(random.choice(fal))
except FileNotFoundError:
    print("Aval save.py ro ejra kon!")    # "Run save.py first!"
