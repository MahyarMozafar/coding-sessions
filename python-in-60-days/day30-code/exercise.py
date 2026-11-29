# Day 30 exercise: with the same one line, pick out the spends under 500.

spends = [1200, 4500, 400, 8000, 300]

small = [x for x in spends if x < 500]  # only the condition changes: < 500
print(small)                            # [400, 300]
