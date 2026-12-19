# Day 49, program 1: save the fortunes in a file (fal.json)
import json
fal = ["Fal 1", "Fal 2", "Fal 3"]
f = open("fal.json", "w")
json.dump(fal, f)
f.close()
