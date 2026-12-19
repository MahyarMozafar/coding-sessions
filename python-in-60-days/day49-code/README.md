# Day 49: save data with `json` (a Hafez fortune program for Yalda night)

- `save.py`: program 1 from the video: saves the fortunes in a file
- `fal.py`: program 2 from the video: opens the file again and picks one fortune
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: today's secret (comment «یلدا» under the Instagram video): a full Hafez fortune program with 8 verses and a trick

`json` is part of Python itself: no `pip install` needed. 5 lines + 5 lines = 10 lines.

## Run it

```bash
python save.py
python fal.py
```

(On Mac use `python3` instead of `python`.)

`save.py` prints nothing: it makes the file `fal.json`. Open it: `["Fal 1", "Fal 2", "Fal 3"]`.
`fal.py` prints one of them at random, for example `Fal 1`. Run it again for another one.

## What it means

- A program forgets everything when it closes (Day 41: a goldfish memory). A file stays. **JSON** is a way to write data (a list, a dictionary) into a file as text, and read it back later.
- `import json`: bring the `json` tool box. `import json, random`: two boxes in one line.
- `fal = ["Fal 1", "Fal 2", "Fal 3"]`: a list (Day 21). Each `Fal` stands for one Hafez verse:
  - Fal 1 = یوسف گم‌گشته بازآید به کنعان غم مخور / کلبه‌ی احزان شود روزی گلستان غم مخور
  - Fal 2 = مژده ای دل که مسیحا نفسی می‌آید / که ز انفاس خوشش بوی کسی می‌آید
  - Fal 3 = الا یا ایها الساقی ادر کأسا و ناولها / که عشق آسان نمود اول ولی افتاد مشکل‌ها
- `open("fal.json", "w")`: open the file for writing (`"w"`, Day 41). Without `"w"` it is only read (Day 42).
- `json.dump(fal, f)`: put the list `fal` into the file `f`. `f.close()`: close the file.
- `json.load(f)`: read the file and give the list back. After this line, `fal` is the same list again, even though this is a new program.
- `random.choice(fal)`: pick one, at random (Day 37). Python does not know your future: it picks like opening the book at a random page.

## Exercise

What happens if you run `fal.py` WITHOUT running `save.py` first?

---

<div dir="rtl">

# روز 49: ذخیره‌ی داده با ⁦`json`⁩ (برنامه‌ی فال حافظ برای شب یلدا)

- ⁦`save.py`⁩: برنامه‌ی اول ویدیو: فال‌ها رو توی فایل ذخیره می‌کنه
- ⁦`fal.py`⁩: برنامه‌ی دوم ویدیو: فایل رو دوباره باز می‌کنه و یه فال برمی‌داره
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)
- ⁦`bonus.py`⁩: رازِ امروز (زیر ویدیوی اینستاگرام «یلدا» رو کامنت کن): برنامه‌ی کامل فال حافظ، با 8 غزل و یه ترفند

⁦`json`⁩ توی خود پایتونه: ⁦`pip install`⁩ نمی‌خواد. 5 خط و 5 خط = 10 خط.

## اجرا

</div>

```bash
python save.py
python fal.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

⁦`save.py`⁩ چیزی چاپ نمی‌کنه: فایل ⁦`fal.json`⁩ رو می‌سازه. بازش کن: ⁦`["Fal 1", "Fal 2", "Fal 3"]`⁩.
⁦`fal.py`⁩ یکی از اون‌ها رو شانسی چاپ می‌کنه؛ مثلاً ⁦`Fal 1`⁩. دوباره اجراش کن، یه فال دیگه.

## یعنی چی؟

- برنامه که بسته بشه، همه‌چی یادش می‌ره (روز 41: حافظه‌ی ماهی). ولی فایل می‌مونه. **JSON** یه روشه برای نوشتن داده (لیست، دیکشنری) توی فایل، به شکل متن، و بعداً خوندنش.
- ⁦`import json`⁩: جعبه‌ابزار ⁦`json`⁩ رو بیار. ⁦`import json, random`⁩: دو تا جعبه توی یه خط.
- ⁦`fal = ["Fal 1", "Fal 2", "Fal 3"]`⁩: یه لیست (روز 21). هر ⁦`Fal`⁩ یه بیت حافظه:
  - ⁦Fal 1⁩ = یوسف گم‌گشته بازآید به کنعان غم مخور / کلبه‌ی احزان شود روزی گلستان غم مخور
  - ⁦Fal 2⁩ = مژده ای دل که مسیحا نفسی می‌آید / که ز انفاس خوشش بوی کسی می‌آید
  - ⁦Fal 3⁩ = الا یا ایها الساقی ادر کأسا و ناولها / که عشق آسان نمود اول ولی افتاد مشکل‌ها
- ⁦`open("fal.json", "w")`⁩: فایل رو برای نوشتن باز کن (⁦`"w"`⁩، روز 41). بدون ⁦`"w"`⁩ فقط خونده می‌شه (روز 42).
- ⁦`json.dump(fal, f)`⁩: لیست ⁦`fal`⁩ رو بریز توی فایل ⁦`f`⁩. ⁦`f.close()`⁩: فایل رو ببند.
- ⁦`json.load(f)`⁩: فایل رو بخون و لیست رو برگردون. بعد از این خط، ⁦`fal`⁩ دوباره همون لیسته؛ با اینکه یه برنامه‌ی تازه‌ست.
- ⁦`random.choice(fal)`⁩: یکی، شانسی (روز 37). پایتون آینده‌ت رو نمی‌دونه؛ مثل باز کردن دیوان از یه صفحه‌ی شانسی انتخاب می‌کنه.

## تمرین

اگه ⁦`save.py`⁩ رو اجرا نکنی و مستقیم ⁦`fal.py`⁩ رو بزنی، چی می‌شه؟

</div>
