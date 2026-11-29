book = {"Mom": "0912", "Ex": "0901"}
name = input("Call who? ")
if name == "Ex":
    print("Blocked. Go to sleep!")
else:
    print("Calling", book[name])
book.pop("Ex")
