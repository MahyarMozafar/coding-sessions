# Day 49 secret (Instagram DM «یلدا»): a full Hafez fortune program for Yalda night.
# - The verses are saved in hafez.json (made the first time you run it).
# - It remembers tonight's fortune in emshab.json: run it again the same night
#   and it will NOT give you a new one. No cheating! 😄
# Run it in a terminal: python3 bonus.py

import json, random, os
from datetime import date

verses = [
    "یوسف گم‌گشته بازآید به کنعان غم مخور / کلبه‌ی احزان شود روزی گلستان غم مخور",
    "مژده ای دل که مسیحا نفسی می‌آید / که ز انفاس خوشش بوی کسی می‌آید",
    "الا یا ایها الساقی ادر کأسا و ناولها / که عشق آسان نمود اول ولی افتاد مشکل‌ها",
    "بیا تا گل برافشانیم و می در ساغر اندازیم / فلک را سقف بشکافیم و طرحی نو دراندازیم",
    "صبا به لطف بگو آن غزال رعنا را / که سر به کوه و بیابان تو داده‌ای ما را",
    "دل می‌رود ز دستم صاحب‌دلان خدا را / دردا که راز پنهان خواهد شد آشکارا",
    "هرگز نمیرد آن که دلش زنده شد به عشق / ثبت است بر جریده‌ی عالم دوام ما",
    "در ازل پرتو حسنت ز تجلی دم زد / عشق پیدا شد و آتش به همه عالم زد",
]

# 1) save the verses once (json.dump), like save.py in the video
if not os.path.exists("hafez.json"):
    f = open("hafez.json", "w", encoding="utf-8")
    json.dump(verses, f, ensure_ascii=False)
    f.close()

# 2) read them back (json.load), like fal.py in the video
f = open("hafez.json", encoding="utf-8")
verses = json.load(f)
f.close()

today = str(date.today())      # e.g. "2026-12-21" (Day 48: dates)

# 3) did you already take a fortune tonight?
if os.path.exists("emshab.json"):
    f = open("emshab.json", encoding="utf-8")
    old = json.load(f)
    f.close()
    if old["date"] == today:
        print("امشب فالت رو گرفتی! 😄 همون فال:")
        print(old["fal"])
        raise SystemExit

# 4) a new fortune, saved with today's date
fal = random.choice(verses)
f = open("emshab.json", "w", encoding="utf-8")
json.dump({"date": today, "fal": fal}, f, ensure_ascii=False)
f.close()
print("نیت کن… 🍉")
print(fal)
