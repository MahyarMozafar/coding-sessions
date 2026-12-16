# Day 45: CSV files

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

You should see:

```text
['Pesar khale-ye rais', '95']
['Man', '15']
```

## What it means

- A CSV file is a table saved as plain text: one line per row, a comma between the columns. Excel opens it as a table; Python reads it with the `csv` module.
- `csv.reader(f)` turns each line into a list: `['Ali', '18']`. `list(...)` keeps all the lines at once in `h`.
- Everything read from a file is text: `'18'`, not `18`. `int(r[1])` turns the second column into a number.
- `max(h, key=lambda r: int(r[1]))` gives the row with the biggest salary (the same `key=lambda` as Day 44). `min` gives the smallest.
- Who has connections? A «connection finder» for any salary file is today's secret: comment «پارتی» under the Instagram video.

## Exercise

What is the total of all the salaries? What does this code print? Write your answer in the comments!

---

<div dir="rtl">

# روز 45: فایل‌های ⁦`CSV`⁩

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

- فایل ⁦`CSV`⁩ یه جدوله که به شکل متن ذخیره شده: هر خط یه ردیف، و بین ستون‌ها ویرگول. اکسل بازش می‌کنه؛ پایتون با ⁦`csv`⁩ می‌خونتش.
- ⁦`csv.reader(f)`⁩ هر خط رو یه لیست می‌کنه: ⁦`['Ali', '18']`⁩. ⁦`list(...)`⁩ همه‌ی خط‌ها رو با هم توی ⁦`h`⁩ نگه می‌داره.
- هر چی از فایل خونده می‌شه متنه: ⁦`'18'`⁩، نه ⁦`18`⁩. ⁦`int(r[1])`⁩ ستون دوم رو عدد می‌کنه.
- ⁦`max(h, key=lambda r: int(r[1]))`⁩ ردیفی رو می‌ده که حقوقش از همه بیشتره (همون ⁦`key=lambda`⁩ روز 44). ⁦`min`⁩ کمترین رو می‌ده.
- کی پارتی داره؟ پارتی‌یاب برای هر فایل حقوقی، رازِ امروزه: زیر ویدیوی اینستاگرام «پارتی» رو کامنت کن.

## تمرین

جمع کل حقوق‌ها چند می‌شه؟ این کد چی چاپ می‌کنه؟ (⁦`r[1]`⁩ = ستون دوم، حقوقِ هر نفر؛ ⁦`int`⁩ متن رو عدد می‌کنه)

</div>

```python
s = 0
for r in h:
    s = s + int(r[1])
print(s)
```
