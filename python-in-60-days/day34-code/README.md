# Day 34: `return`

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

You should see:

```text
Seen
None
Sorry, dir didam!
```

## What it means

- `def crush(pm):` makes a function with one input, `pm` (your message). In the first version it only does `print("Seen")`: it shows something, but gives nothing back.
- `answer = crush("Salam!")` calls it and keeps what it gives back in the box `answer`. With no `return`, a function gives back `None` (nothing), so `print(answer)` prints `None`.
- In the second version `print` became `return "Sorry, dir didam!"`: `return` sends the answer back to where the function was called, so now `answer` holds that text.
- `print` only SHOWS a value on the screen; `return` GIVES it back, so you can keep it and use it.

## Exercise

What does `print(double(5) + 1)` print, if `double` returns `n * 2`? Write your answer in the comments!

---

<div dir="rtl">

# روز 34: برگرداندن مقدار با ⁦`return`⁩

- ⁦`main.py`⁩: کد داخل ویدیو
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحانش کن!)

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

## یعنی چی؟

- ⁦`def crush(pm):`⁩ یه تابع با یه ورودی به اسم ⁦`pm`⁩ (پیامت) می‌سازه. نسخه‌ی اول فقط ⁦`print("Seen")`⁩ داره: یه چیزی نشون می‌ده، ولی هیچی پس نمی‌ده.
- ⁦`answer = crush("Salam!")`⁩ تابع رو صدا می‌زنه و هر چی پس بده رو توی جعبه‌ی ⁦`answer`⁩ می‌ذاره. تابعِ بدون ⁦`return`⁩ ⁦`None`⁩ (هیچی) پس می‌ده؛ برای همین ⁦`print(answer)`⁩ چاپ می‌کنه ⁦`None`⁩.
- توی نسخه‌ی دوم ⁦`print`⁩ شد ⁦`return "Sorry, dir didam!"`⁩: ⁦`return`⁩ جواب رو برمی‌گردونه به همون‌جایی که تابع صدا زده شد؛ حالا ⁦`answer`⁩ همون متن رو داره.
- ⁦`print`⁩ فقط نشون می‌ده؛ ⁦`return`⁩ پس می‌ده، پس می‌تونی نگهش داری و باهاش کار کنی.

## تمرین

این کد چی چاپ می‌کنه؟

</div>
