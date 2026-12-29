import json
with open("q.json") as f:
    quiz = json.load(f)
score = 0
for q in quiz:
    a = input(q + " = ")
    if a == quiz[q]:
        score += 2
print("Score:", score)
