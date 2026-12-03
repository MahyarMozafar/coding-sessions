# Day 43: split and join: split(" vali ") cuts the crush's message in two (t[1] = what she meant); join glues swapped pieces back (the code from the video)

# split at « vali »: a list of 2 pieces; t[1] = the second piece
m = "Khoshgeli vali doost bemoonim"
t = m.split(" vali ")
print(t)
print(t[1])

# swap the pieces, join them with « vali »: the meaning flips
n = ["doost bemoonim", "Khoshgeli"]
print(" vali ".join(n))

