# Day 49, program 2: open the file again and pick one fortune
import json, random
f = open("fal.json")
fal = json.load(f)
f.close()
print(random.choice(fal))
