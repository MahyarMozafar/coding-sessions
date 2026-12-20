# Day 50 exercise: put YOUR city in the link. How long is your Yalda night?
# Write the city name in English, like the video (Tehran → Tabriz).
import requests
city = "Shiraz"
link = "https://wttr.in/" + city
ask = "?format=%s %S"
r = requests.get(link + ask)
print(r.text)

# It prints two times: sunset, then sunrise. Example for Shiraz: 17:04:33 06:50:00
# Night = from sunset to midnight + from midnight to sunrise:
#   17:04 → 24:00 = 6:56
#   00:00 → 06:50 = 6:50
#   6:56 + 6:50 = 13:46  → Shiraz's Yalda night is about 13 hours 46 minutes.
# Write your city's number in the comments!
