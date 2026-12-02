# Day 36: Built-ins: `min` `max` `sum` `sorted` `round`

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

You should see:

```text
19
12
48
[12, 17, 19]
0.30000000000000004
0.3
```

## What it means

- Python has **built-in functions**: ready-made tools you never wrote, like `print` and `len`.
- `max(s)` gives the biggest item of a list, `min(s)` the smallest, `sum(s)` the total, `sorted(s)` a new list in order (small to big). For `s = [17, 12, 19]`: 19, 12, 48 and `[12, 17, 19]`.
- `print(0.1 + 0.2)` prints `0.30000000000000004`, not `0.3`! Why the 4 at the end? That is today's secret: comment «چرا» under the Instagram video and it comes to your DM.
- `round(x, 1)` rounds a number to 1 digit after the dot: `round(0.1 + 0.2, 1)` prints `0.3`.

## Exercise

Find the average of your grades and round it to 1 digit (hint: `sum(s) / len(s)`, then `round`). Write your answer in the comments!

---

<div dir="rtl">

# روز 36: توابع آماده: ⁦`min`⁩ ⁦`max`⁩ ⁦`sum`⁩ ⁦`sorted`⁩ ⁦`round`⁩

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

- پایتون کلی **تابع آماده** داره: ابزارهایی که خودت ننوشتی، مثل ⁦`print`⁩ و ⁦`len`⁩.
- ⁦`max(s)`⁩ بزرگ‌ترین عضو لیست رو می‌ده، ⁦`min(s)`⁩ کوچیک‌ترین، ⁦`sum(s)`⁩ جمع همه، و ⁦`sorted(s)`⁩ یه لیست مرتب (از کم به زیاد). برای ⁦`s = [17, 12, 19]`⁩: ⁦`19`⁩، ⁦`12`⁩، ⁦`48`⁩ و ⁦`[12, 17, 19]`⁩.
- ⁦`print(0.1 + 0.2)`⁩ چاپ می‌کنه ⁦`0.30000000000000004`⁩، نه ⁦`0.3`⁩! اون 4 آخرش از کجا اومد؟ این راز امروزه: زیر ویدیوی اینستاگرام «چرا» رو کامنت کن تا برات دایرکت بیاد.
- ⁦`round(x, 1)`⁩ عدد رو با یه رقم بعد از ممیز گرد می‌کنه: ⁦`round(0.1 + 0.2, 1)`⁩ چاپ می‌کنه ⁦`0.3`⁩.

## تمرین

میانگینِ نمره‌هات رو حساب کن!

</div>
