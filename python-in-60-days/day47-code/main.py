# Day 47: pip and packages (the code from the video)
# The QR code on a café table is only a link. Python can turn any link into a QR code picture.
#
# First install the package in the TERMINAL (not in this file):
#     pip install qrcode pillow
# (On Mac: pip3 install qrcode pillow)
# qrcode makes the code; pillow is the part that draws the picture.
# Without installing, "import qrcode" gives: ModuleNotFoundError: No module named 'qrcode'

import qrcode
img = qrcode.make(input("Link? "))   # input asks for the link, make turns it into a QR code
img.save("qr.png")                   # save writes the picture next to main.py

# Run 1 in the video:  Link? https://mahyarmozafar.ir/menu            (the café menu)
# Run 2 in the video:  Link? https://instagram.com/code.with.mahyar   (my page; the phone opens it)
