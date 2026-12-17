# Day 46 secret (Instagram DM «شنبه»): the full to-do app with a menu.
# Add tasks, see them numbered, tick one off, and see which promise you make most often.
# Everything lives in todo.txt, so the list is still there tomorrow.

FILE = "todo.txt"


def load():
    try:
        with open(FILE) as f:
            return [t.strip() for t in f if t.strip()]
    except FileNotFoundError:      # first run: no file yet
        return []


def save(tasks):
    with open(FILE, "w") as f:
        for t in tasks:
            f.write(t + "\n")


while True:
    tasks = load()
    print("\n1 Add   2 Show   3 Done   4 Promises   5 Quit")
    c = input("? ")
    if c == "1":
        tasks.append(input("Kar? "))
        save(tasks)
    elif c == "2":
        if not tasks:
            print("List khalie!")
        for i, t in enumerate(tasks):
            print(i + 1, t)
    elif c == "3":
        for i, t in enumerate(tasks):
            print(i + 1, t)
        try:
            n = int(input("Kodoom anjam shod? "))
            print("Afarin!", tasks.pop(n - 1), "khat khord.")
            save(tasks)
        except (ValueError, IndexError):
            print("Shomare ro dorost bezan!")
    elif c == "4":
        # which task did you write again and again? (your «az shanbe» promises)
        for t in sorted(set(tasks), key=tasks.count, reverse=True):
            if tasks.count(t) > 1:
                print(t, "->", tasks.count(t), "bar ghol dadi!")
    elif c == "5":
        print("Ta farda!")
        break
