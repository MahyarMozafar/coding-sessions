# Day 43 exercise: Iranian taarof. What did they say in the end? What does this code print?
# Answer: bashe. split() with nothing inside cuts at every space: ['Na', 'merci', 'na', 'bashe'];
# [-1] is the last piece.
s = "Na merci na bashe"
print(s.split()[-1])
