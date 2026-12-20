import requests
city = "Tehran"
link = "https://wttr.in/" + city
ask = "?format=%s %S"
r = requests.get(link + ask)
print(r.text)
