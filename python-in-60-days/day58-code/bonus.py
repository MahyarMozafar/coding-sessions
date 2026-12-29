import json

with open("extra.json") as f:
    questions = json.load(f)

for question in questions:
    print(question)
