# Day 39 exercise: three broken lines, fixed (the broken line and its error are in the comment above each fix).

# 1. print(Salam)  ->  NameError: name 'Salam' is not defined
#    Text needs quotes. Without them Python looks for a box (variable) called Salam.
print("Salam")

# 2. print("Sen: " + 25)  ->  TypeError: can only concatenate str (not "int") to str
#    Text sticks only to text: str() turns the number into text.
print("Sen: " + str(25))

# 3. if 5 > 3 print("Ok")  ->  SyntaxError: invalid syntax
#    if needs a colon at the end, and the line it runs goes under it, 4 spaces in.
if 5 > 3:
    print("Ok")
