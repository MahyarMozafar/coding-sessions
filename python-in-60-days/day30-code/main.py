# Day 30: list comprehension (the code from the video)
# Mid-month and your salary (27 million toman) is gone: which spends ate it?

spends = [1200, 4500, 400, 8000, 300]   # this month's spends, in thousand toman:
                                        # Snapp, phone installment, cafe, rent, groceries

# the old way (Day 22): an empty list, for, if, append = 5 lines
big = []
for x in spends:
    if x > 1000:
        big.append(x)

# the same in ONE line: a list comprehension
big = [x for x in spends if x > 1000]   # [ ] = make a new list; x = each spend; if = keep only the big ones
print(big)                              # [1200, 4500, 8000]
print(sum(big))                         # 13700 = 13.7 million: more than half of 27 million!
