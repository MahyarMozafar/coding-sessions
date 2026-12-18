# Day 48 secret (Instagram DM «عید»): a live countdown to the Persian new year (سال تحویل).
# It counts down every second in the terminal and says "Eid mobarak!" at the moment.
# Stop it any time with Ctrl + C.

from datetime import datetime
import time

t = datetime(2027, 3, 20, 23, 54, 43)    # 29 Esfand 1405, 23:54:43 (Tehran time)

while True:
    left = t - datetime.now()
    if left.total_seconds() <= 0:
        print("\nEid mobarak! 🌱")
        break
    text = str(left).split(".")[0]       # drop the millionths of a second
    print("\r" + text + "   ", end="", flush=True)   # \r = go back to the start of the line and write over it
    time.sleep(1)                        # wait one second
