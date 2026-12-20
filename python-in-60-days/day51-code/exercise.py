# Day 51 exercise: write YOUR costs of this week in the same list. Which group ate the most?
# Use your own names (in English) and prices (in thousand toman). This is one example week.
costs = [
    ["food", 250], ["gym", 400],
    ["cafe", 90], ["taxi", 150],
    ["cafe", 110], ["cafe", 85],
    ["food", 300]]
total = {}
for name, cost in costs:
    if name in total:
        total[name] += cost
    else:
        total[name] = cost
print(total)

# It prints: {'food': 550, 'gym': 400, 'cafe': 285, 'taxi': 150}
# The biggest group here is food (550). Look at YOUR output: which one is the biggest?
# Extra (Day 44: max with key): Python can find it for you:
print(max(total, key=lambda name: total[name]))   # food
