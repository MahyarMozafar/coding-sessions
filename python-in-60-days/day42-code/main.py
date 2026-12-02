# Day 42: Read a file: open (no "w" = read), read, close; with open closes by itself, for line in f reads line by line, strip() removes the empty lines (the code from the video)

# the file this lesson reads (made here, so the code runs on its own)
with open("nakhoon.txt", "w") as f:
    f.write("Goftam nakhoon!\nHala dars bekhoon!\n")

# the file this lesson reads (made here, so the code runs on its own)
with open("vasiyat.txt", "w") as f:
    f.write("Mashin: be Ali\nKhooneh: be gorbeh!\n")

# open without w = read; read the whole text; run → the funny message
f = open("nakhoon.txt")
print(f.read())
f.close()

# grandpa's will: with open + for line in f; empty lines → strip()
with open("vasiyat.txt") as f:
    for line in f:
        print(line)          # empty lines: the line's \n + print's own \n

# the fix from the video: strip() removes the \n at the end of each line
with open("vasiyat.txt") as f:
    for line in f:
        print(line.strip())

