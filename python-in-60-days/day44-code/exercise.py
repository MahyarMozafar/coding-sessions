# Day 44 exercise: three months, sorted with NO key. What does this code print?
# Answer: ['Dey', 'Mehr', 'Tir']. Without key, Python sorts words like a dictionary:
# by the first letter (D, M, T), not by the month of the year.
m = ["Tir", "Dey", "Mehr"]
print(sorted(m))
