# Day 43 bonus: the love counter. Who said "I love you" more in your chat?
#
# How to use it with YOUR chat:
#   1. WhatsApp: open the chat → ⋮ (or the name) → More → Export chat → Without media.
#   2. Save the .txt file next to this file, with the name chat.txt.
#   3. Run this file.
# Nothing leaves your computer: Python only reads the file.
# (chat.txt next to this file is a small sample, so it also runs as it is.)

LOVE = ["دوستت دارم", "عاشقتم", "doostet daram", "asheghetam", "love you"]
BUT = ["ولی", "vali"]

love = {}   # name -> how many times they said it
buts = {}   # name -> how many times they said "but"

with open("chat.txt", encoding="utf-8") as f:
    for line in f:
        # a WhatsApp line looks like:  12/2/26, 21:15 - Sara: doostet daram
        # (iPhone:  [12/2/26, 21:15:03] Sara: doostet daram)
        if " - " in line:
            line = line.split(" - ", 1)[1]      # keep what comes after the date
        elif "] " in line:
            line = line.split("] ", 1)[1]
        if ": " not in line:
            continue                            # not a message (a date line, a system note...)
        name, text = line.split(": ", 1)        # today's lesson: cut at ": " → name and message
        text = text.lower()
        love[name] = love.get(name, 0) + sum(text.count(w) for w in LOVE)
        buts[name] = buts.get(name, 0) + sum(text.split().count(w) for w in BUT)

print("Who said I love you:")
for name in love:
    print(" ", name, "→", love[name])

winner = max(love, key=love.get)
print()
print("Winner:", winner, "❤️")
print("Most «vali» (but):", max(buts, key=buts.get))
