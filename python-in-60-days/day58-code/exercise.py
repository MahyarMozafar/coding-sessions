import json
quiz = {
    "len('Hello world')": "11",
    "2+3*4": "14",
    "3*5": "15"
}
with open("practice.json", "w") as f:
    json.dump(quiz, f)
with open("practice.json") as f:
    data = json.load(f)
print(data["3*5"])
