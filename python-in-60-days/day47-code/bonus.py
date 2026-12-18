# Day 47 secret (Instagram DM «وایفای»): a Wi-Fi QR code.
# Guests scan it with their phone camera and join your Wi-Fi, no password typing.
# Print wifi.png and stick it on the wall (Yalda night, Nowruz guests...).
#
# Needs: pip install qrcode pillow   (Mac: pip3 install qrcode pillow)

import qrcode

name = input("Wi-Fi name? ")
password = input("Wi-Fi password? ")

# The standard Wi-Fi text that iPhone and Android cameras understand:
# WIFI:T:<security>;S:<name>;P:<password>;;
# Special characters ; , : \ and " must get a \ in front of them.
def safe(s):
    for ch in '\\;,:"':
        s = s.replace(ch, "\\" + ch)
    return s

text = "WIFI:T:WPA;S:" + safe(name) + ";P:" + safe(password) + ";;"
img = qrcode.make(text)
img.save("wifi.png")
print("Saved wifi.png: scan it with your phone camera to join", name)
