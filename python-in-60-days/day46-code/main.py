# Day 46: Mini project: a to-do list saved to a file: add with "a", show it numbered with enumerate, count a task, remove the done one with pop + "w" (the code from the video)

# the file this lesson reads (made here, so the code runs on its own)
with open("todo.txt", "w") as f:
    f.write("Nun\nRezhim\nRezhim\n")

# add a task: input + open with a (adds to the end)
t = input("Kar? ")
with open("todo.txt", "a") as f:
    f.write(t + "\n")

# read the list: numbers with enumerate, count the promises
with open("todo.txt") as f:
    L = f.readlines()
for i, t in enumerate(L):
    print(i + 1, t.strip())
print(L.count("Rezhim\n"))

# Which one got done? pop the bread, write the rest back with w
L.pop(0)
with open("todo.txt", "w") as f:
    f.writelines(L)
print(len(L), "kar mund")
