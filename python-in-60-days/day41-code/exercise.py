# Day 41 exercise: I ran this code twice. What is inside x.txt now?
# Answer: 2 lines, Salam and Khodafez (not 4 lines!)
for run in range(2):              # the same code, run 2 times
    f = open("x.txt", "w")        # "w": the file starts again from empty, so the 1st run's lines are gone
    f.write("Salam\n")
    f.close()
    f = open("x.txt", "a")        # "a": add to the end
    f.write("Khodafez\n")
    f.close()
print("Open x.txt (next to this file) and look: Salam / Khodafez")
