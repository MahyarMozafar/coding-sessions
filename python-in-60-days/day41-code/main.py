# Day 41: Write a file: open / write / close, "w" starts the file again, "a" adds to its end (a letter to your future self) (the code from the video)

# a letter to your future self: open w, write, close; run → the file stays
f = open("nameh.txt", "w")
f.write("Salam khodam!\n")
f.close()
print("Zakhire shod!")

# w starts again (the old letter is gone), a adds to the end; run → 2 lines
f = open("nameh.txt", "a")
f.write("Dars bekhoon!\n")
f.close()
print("Ezafe shod!")

