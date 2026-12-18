# Day 47: `pip` and packages (the café menu QR code)

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: today's secret (comment «وایفای» under the Instagram video): a Wi-Fi QR code for your guests

## Install first (in the Terminal, not in a Python file)

```bash
pip install qrcode pillow
```

(On Mac use `pip3` instead of `pip`.) `qrcode` makes the code and `pillow` draws the picture. The newest `qrcode` needs a picture library: with `qrcode` alone, `qrcode.make(...)` stops with "PyPNG library not installed".

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

It asks for a link: type it and press Enter. `qr.png` appears next to `main.py`; scan it with your phone camera.

## What it means

- The QR code on a café table is only text: the link of the menu page. Any text can become a QR code.
- Python does not know how to make QR codes by itself: `import qrcode` before installing gives `ModuleNotFoundError: No module named 'qrcode'` ("there is no such thing").
- A **package** is code other people wrote and shared for free. `pip` downloads and installs it.
- `import qrcode` brings the package in (like `import random`).
- `qrcode.make(input("Link? "))`: `input` asks for the link, `make` turns it into a QR code. `img` is just the name we give the picture.
- `img.save("qr.png")` saves the picture as a file.
- Try it with the café link `https://mahyarmozafar.ir/menu`, then with your own page.

## Exercise

Make a QR code of your own page.

---

<div dir="rtl">

# روز 47: ⁦`pip`⁩ و پکیج‌ها (کیو آر کد منوی کافه)

- ⁦`main.py`⁩: کد داخل ویدیو
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)
- ⁦`bonus.py`⁩: رازِ امروز (زیر ویدیوی اینستاگرام «وایفای» رو کامنت کن): کیو آر کد وایفای برای مهمون‌ها

## اول نصب (توی ترمینال، نه توی فایل پایتون)

</div>

```bash
pip install qrcode pillow
```

<div dir="rtl">

(در مک به‌جای ⁦`pip`⁩ بنویس ⁦`pip3`⁩.) ⁦`qrcode`⁩ کیو آر کد رو می‌سازه و ⁦`pillow`⁩ عکسش رو می‌کشه. نسخه‌ی جدید ⁦`qrcode`⁩ بدون یه کتابخونه‌ی عکس کار نمی‌کنه: اگه فقط ⁦`qrcode`⁩ رو نصب کنی، ⁦`qrcode.make(...)`⁩ ارور «PyPNG library not installed» می‌ده.

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

لینک رو می‌پرسه: بنویسش و Enter بزن. ⁦`qr.png`⁩ کنار ⁦`main.py`⁩ ساخته می‌شه؛ با دوربین گوشی اسکنش کن.

## یعنی چی؟

- کیو آر کد روی میز کافه فقط یه متنه: لینک صفحه‌ی منو. هر متنی می‌تونه کیو آر کد بشه.
- پایتون خودش کیو آر کد بلد نیست: قبل از نصب، ⁦`import qrcode`⁩ ارور ⁦`ModuleNotFoundError: No module named 'qrcode'`⁩ می‌ده (یعنی «همچین چیزی نداریم»).
- **پکیج** یعنی کدی که بقیه نوشتن و مجانی گذاشتن. ⁦`pip`⁩ دانلود و نصبش می‌کنه.
- ⁦`import qrcode`⁩ پکیج رو میاره (مثل ⁦`import random`⁩).
- ⁦`qrcode.make(input("Link? "))`⁩: ⁦`input`⁩ لینک رو می‌پرسه، ⁦`make`⁩ ازش کیو آر کد می‌سازه. ⁦`img`⁩ فقط اسمیه که روی عکس گذاشتیم.
- ⁦`img.save("qr.png")`⁩ عکس رو به‌شکل فایل ذخیره می‌کنه.
- با لینک کافه امتحانش کن: ⁦`https://mahyarmozafar.ir/menu`⁩، بعد با لینک پیج خودت.

## تمرین

کیو آر کد پیج خودت رو بساز.

</div>
