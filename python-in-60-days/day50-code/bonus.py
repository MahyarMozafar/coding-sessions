# Day 50 secret (Instagram DM «دورهمی»): a Yalda card for your family group.
# Type your city (in English), and Python asks the internet for tonight's sunset,
# sunrise, moon and temperature, does the night math itself, and prints a card
# you can copy into the family group. 🍉
# First: pip install requests     Then run it: python3 bonus.py

import requests
from datetime import datetime, timedelta

city = input("City (in English, e.g. Tabriz): ").strip() or "Tehran"
ask = "?format=%s|%S|%m|%t"            # sunset | sunrise | moon | temperature

try:                                   # Day 40: no crash when the internet is off
    r = requests.get("https://wttr.in/" + city + ask, timeout=15)
    sunset, sunrise, moon, temp = r.text.strip().split("|")
except Exception:
    print("The weather site did not answer. Check the internet (or the city name) and try again.")
    raise SystemExit

# the night math (in the video the chalk clock did it):
s = datetime.strptime(sunset, "%H:%M:%S")
u = datetime.strptime(sunrise, "%H:%M:%S") + timedelta(days=1)   # sunrise is TOMORROW morning
night = u - s
hours = night.seconds // 3600
minutes = night.seconds % 3600 // 60

print()
print("🍉 ━━━━━━━━━━━━━━━━━━━━━━━━ 🍉")
print(f"   شب یلدا در {city}")
print(f"   🌇 غروب: {sunset[:5]}")
print(f"   🌅 طلوع: {sunrise[:5]}")
print(f"   🌙 امشب {hours} ساعت و {minutes} دقیقه شبه!")
print(f"   ماهِ امشب: {moon}   دما: {temp}")
print("   یلدا مبارک! ❤️")
print("🍉 ━━━━━━━━━━━━━━━━━━━━━━━━ 🍉")
print("(این کارت رو کپی کن و بفرست توی گروه فامیل!)")
