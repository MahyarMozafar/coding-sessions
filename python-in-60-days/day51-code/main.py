costs = [
    ["food", 300], ["taxi", 120],
    ["food", 350], ["cafe", 95],
    ["food", 280], ["taxi", 140],
    ["food", 320]]
total = {}
for name, cost in costs:
    if name in total:
        total[name] += cost
    else:
        total[name] = cost
print(total)
import json
f = open("month.json", "w")
json.dump(total, f)
f.close()
