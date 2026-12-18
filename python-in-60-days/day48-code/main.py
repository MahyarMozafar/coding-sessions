# Day 48: dates and time with datetime (the code from the video)
# When exactly does the Persian new year start (سال تحویل)? Which day of the week, and how long is left?
# The official calendar says: 29 Esfand 1405, 23:54:43 Tehran time = 20 March 2027.
# Python only knows the Gregorian calendar (میلادی), so we give it the Gregorian date.
# datetime is part of Python itself: no pip install needed.

from datetime import datetime                 # from the datetime box, bring the datetime tool
t = datetime(2027, 3, 20, 23, 54, 43)         # year, month, day, hour, minute, second
print(t.strftime("%A"))                       # %A = the name of the weekday -> Saturday

print(t - datetime.now())                     # the new-year moment minus right now = how long is left
# e.g. 91 days, 3:54:42.519306  (days, hours:minutes:seconds . millionths of a second)
# Saturday night is the moment; Nowruz day (1 Farvardin) is the next day, Sunday.
