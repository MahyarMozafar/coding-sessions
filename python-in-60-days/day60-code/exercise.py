import json
with open("q.json") as f:
    quiz = json.load(f)
score = 0
for q in quiz:
    a = input(q + " = ")
    if a == quiz[q]:
        score += 1
print("Score:", score)
try:
    with open("best.txt") as f:
        best = int(f.read())
except FileNotFoundError:
    best = 0
if score > best:
    with open("best.txt", "w") as f:
        f.write(str(score))
    print("New record!")
elif score == best:
    print("Tie!")
else:
    print("Below record.")
print("Best:", max(score, best))
