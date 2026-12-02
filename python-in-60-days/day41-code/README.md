# Day 41: Write a file

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: a diary that writes the date and time by itself: every Run adds one sentence to the end of `diary.txt` (`"a"` + `datetime`)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

You should see:

```text
Zakhire shod!
Ezafe shod!
```

## What it means

- `open("nameh.txt", "w")` opens a file for writing (`w` = write); if the file is not there, Python makes it, next to `main.py`. `f` is the name the code uses for that file.
- `f.write("Salam khodam!\n")` writes the text into the file; `\n` means: go to the next line. `f.close()` closes the file, so everything is saved.
- The program ends, but the file stays: that is how a program remembers.
- Careful: `"w"` starts the file again every time (the old text is gone). `"a"` (append) adds to its end instead.
- A diary that writes the date and time by itself is today's secret: comment «ماهی» under the Instagram video.

## Exercise

I ran this code twice. What is inside x.txt now? Write your answer in the comments!

---

<div dir="rtl">

# روز 41: نوشتن در فایل

- ⁦`main.py`⁩: کد داخل ویدیو
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحانش کن!)
- ⁦`bonus.py`⁩: دفترچه‌ای که خودش تاریخ و ساعت می‌زنه: هر ⁦`Run`⁩ یه جمله به ته ⁦`diary.txt`⁩ اضافه می‌کنه (⁦`"a"`⁩ و ⁦`datetime`⁩)

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

## یعنی چی؟

- ⁦`open("nameh.txt", "w")`⁩ یه فایل رو برای نوشتن باز می‌کنه (⁦`w`⁩ = نوشتن)؛ اگه فایل نباشه، پایتون می‌سازدش، کنار ⁦`main.py`⁩. ⁦`f`⁩ اسمیه که کد به اون فایل می‌ده.
- ⁦`f.write("Salam khodam!\n")`⁩ متن رو توی فایل می‌نویسه؛ ⁦`\n`⁩ یعنی برو خط بعد. ⁦`f.close()`⁩ فایل رو می‌بنده تا همه‌چی ذخیره بشه.
- برنامه تموم می‌شه، ولی فایل می‌مونه: برنامه این‌جوری چیزها رو یادش می‌مونه.
- حواست باشه: ⁦`"w"`⁩ هر بار فایل رو از اول می‌نویسه (متن قبلی پاک می‌شه). ⁦`"a"`⁩ به آخرش اضافه می‌کنه.
- دفترچه‌ای که خودش تاریخ و ساعت می‌زنه رازِ امروزه: زیر ویدیوی اینستاگرام «ماهی» رو کامنت کن.

## تمرین

این کد رو دو بار ⁦`Run`⁩ کردم؛ توی فایل چیه؟

</div>

```python
f = open("x.txt", "w")
f.write("Salam\n")
f.close()
f = open("x.txt", "a")
f.write("Khodafez\n")
f.close()
```
