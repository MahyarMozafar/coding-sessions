# Day 42 exercise: how many lines does the will have? What does this code print?
# Answer: 2 (not 4!). The file has 2 lines; the empty lines in the video came from print, not from the file.
with open("vasiyat.txt", "w") as f:      # the will from the video (made here, so this file runs on its own)
    f.write("Mashin: be Ali\n")
    f.write("Khooneh: be gorbeh!\n")

f = open("vasiyat.txt")
print(len(f.readlines()))                # readlines() = a list of the file's lines; len = how many: 2
f.close()
