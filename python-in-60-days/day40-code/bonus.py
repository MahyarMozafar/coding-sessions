# Day 40 bonus: a program that never gives up.
# It asks again and again until you type a real number, and it never crashes.
while True:                     # repeat forever (like the phone lock, Day 17)
    try:
        n = int(input("Adad? "))
        break                   # a real number: leave the loop
    except ValueError:          # letters (bist, abc...): catch the error and ask again
        print("Faqat adad! Dobare bezan.")
print("Afarin! Adadet:", n)
