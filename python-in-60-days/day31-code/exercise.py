# Day 31 exercise: block one more person (your boss?).

book = {"Mom": "0912", "Ex": "0901", "Boss": "0935"}
name = input("Call who? ")
if name == "Ex" or name == "Boss":  # or (Day 14): one of the two is enough
    print("Blocked. Go to sleep!")
else:
    print("Calling", book[name])
book.pop("Ex")
