# Day 47 exercise: make a QR code of YOUR OWN page.
# Type only your username; Python builds the full link and saves the picture.

import qrcode
user = input("Your Instagram username? ")
link = "https://instagram.com/" + user
img = qrcode.make(link)
img.save("my-page.png")
print("Done! Open my-page.png and scan it with your phone:", link)
