# Day 40 exercise: make this line crash-proof: n = int(input("Adad? "))
try:
    n = int(input("Adad? "))    # the risky line goes under try, 4 spaces in
except ValueError:              # letters instead of a number (like "bist") = ValueError
    print("Faqat adad!")        # instead of a red crash
