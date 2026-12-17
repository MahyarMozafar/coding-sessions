# Day 46: 🛠 To-do list saved to a file

- `main.py`: the code from the video
- `bonus.py`: today's secret (comment «شنبه» under the Instagram video): the full app with a menu

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

It asks you questions in the terminal (or shows random / today's results): type your answer and press Enter.

## What it means

- A to-do list that remembers: the tasks live in `todo.txt`, so they are still there after the program closes.
- `open(..., "a")` adds to the END of the file ("w" would erase it first). `\n` ends the line.
- `f.readlines()` gives a list: one item per line. `enumerate` numbers them; `t.strip()` removes the line end.
- `L.count("Rezhim\n")` counts how many times that line is in the list.
- `L.pop(0)` removes the first task (it is done); `open(..., "w")` + `f.writelines(L)` writes the rest back.
- Your turn: build your own version with a menu (1 add, 2 show, 3 done, 4 quit).

## Your turn

Build your own version and share it in the comments

---

<div dir="rtl">

# روز 46: 🛠 لیست کارها با ذخیره در فایل

- ⁦`main.py`⁩: کد داخل ویدیو

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

## یعنی چی؟

- لیستی که یادش می‌مونه: کارها توی فایل ⁦`todo.txt`⁩ هستن، پس بعد از بستن برنامه هم سر جاشونن.
- ⁦`open(..., "a")`⁩ به ته فایل اضافه می‌کنه (⁦`"w"`⁩ اول پاکش می‌کنه). ⁦`\n`⁩ یعنی خط تموم شد.
- ⁦`f.readlines()`⁩ یه لیست می‌ده: هر خط یه خونه. ⁦`enumerate`⁩ شماره می‌ده؛ ⁦`t.strip()`⁩ ته خط رو پاک می‌کنه.
- ⁦`L.count("Rezhim\n")`⁩ می‌شمره اون خط چند بار توی لیست هست.
- ⁦`L.pop(0)`⁩ کار اول رو برمی‌داره (انجام شد)؛ ⁦`open(..., "w")`⁩ و ⁦`f.writelines(L)`⁩ بقیه رو دوباره می‌نویسن.
- نوبت توئه: نسخه‌ی خودت رو با یه منو بساز (1 اضافه، 2 نشون بده، 3 انجام شد، 4 خروج). اپ کاملش رازِ امروزه: زیر ویدیوی اینستاگرام «شنبه» رو کامنت کن.

## نوبت توئه

نسخه‌ی خودت رو بساز؛ یه منو اضافه کن

</div>
