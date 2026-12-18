# Day 48 exercise: which day of the week were you born?
# Python only knows the Gregorian calendar: change your birthday to Gregorian first
# (search "تبدیل تاریخ" on Google), e.g. 30 Ordibehesht 1380 = 20 May 2001.

from datetime import datetime
b = datetime(2001, 5, 20)        # year, month, day of YOUR birthday (hour, minute, second can be left out)
print(b.strftime("%A"))          # Sunday
