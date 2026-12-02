# Day 40: try / except: the error came, but nobody saw it (ValueError, then ZeroDivisionError) (the code from the video)

# try: ask the age; except ValueError: Faqat adad!; run with bist
try:
    n = int(input("Sen? "))
    print("Sabt shod!")
except ValueError:
    print("Faqat adad!")

# dividing by zero: ZeroDivisionError has its own name
try:
    print(900 / 0)
except ZeroDivisionError:
    print("Bar sefr na!")

