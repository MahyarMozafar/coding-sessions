# Day 41 bonus: a diary that writes the date and time by itself.
# Every Run asks for one sentence and adds it to the END of diary.txt, with the date and time in front.
from datetime import datetime              # a module (like random, Day 37) that knows today's date and time

note = input("Emrooz chi shod? ")          # today's sentence
now = datetime.now().strftime("%Y-%m-%d %H:%M")   # the date and time as text, like 2026-12-12 21:40
f = open("diary.txt", "a")                 # "a": add to the end, so the old days stay
f.write(now + "  " + note + "\n")
f.close()
print("Tu daftar neveshtam!")
