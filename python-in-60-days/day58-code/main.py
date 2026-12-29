import json
quiz = {
    "len('Hello world')": "11",
    "2+3*4": "14"
}
with open("q.json", "w") as f:
    json.dump(quiz, f)
with open("q.json") as f:
    data = json.load(f)
print(data["2+3*4"])
