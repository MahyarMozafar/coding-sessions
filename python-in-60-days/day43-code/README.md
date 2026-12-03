# Day 43: `split` and `join`

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

You should see:

```text
['Khoshgeli', 'doost bemoonim']
doost bemoonim
doost bemoonim vali Khoshgeli
```

## What it means

- `m.split(" vali ")` cuts the text at every " vali " and gives back a list of the pieces: `['Khoshgeli', 'doost bemoonim']`. The spaces are part of the cut, so the pieces come out clean.
- `t[1]` is the second piece (lists count from 0): `doost bemoonim`, what the message really meant.
- `" vali ".join(n)` is the opposite of split: it glues the pieces of the list `n` together, with " vali " between them. We swapped the pieces first, so now the nice part comes after "vali".
- `split()` with nothing inside cuts at every space. `[-1]` is the last piece.
- Who said «I love you» more in your chat? A love counter for your real WhatsApp chat is today's secret: comment «ولی» under the Instagram video.

## Exercise

Iranian taarof: what did they say in the end? What does this code print? Write your answer in the comments!

---

<div dir="rtl">

# روز 43: ⁦`split`⁩ و ⁦`join`⁩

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

- ⁦`m.split(" vali ")`⁩ متن رو هر جا ⁦`" vali "`⁩ باشه تیکه می‌کنه و یه لیست از تیکه‌ها می‌ده: ⁦`['Khoshgeli', 'doost bemoonim']`⁩. فاصله‌ها هم جزو بُرش‌ان، برای همین تیکه‌ها تمیز درمیان.
- ⁦`t[1]`⁩ تیکه‌ی دومه (لیست از 0 می‌شمره): ⁦`doost bemoonim`⁩؛ منظورِ واقعیِ پیام.
- ⁦`" vali ".join(n)`⁩ برعکسِ ⁦`split`⁩ ـه: تیکه‌های لیستِ ⁦`n`⁩ رو به هم می‌چسبونه و ⁦`" vali "`⁩ رو وسطشون می‌ذاره. اول جای تیکه‌ها رو عوض کردیم، برای همین حالا قسمتِ خوب بعد از «ولی» اومده.
- ⁦`split()`⁩ خالی، از هر فاصله تیکه می‌کنه. ⁦`[-1]`⁩ آخرین تیکه‌ست.
- توی چتتون کی بیشتر گفته «دوستت دارم»؟ عشق‌شمار برای چت واقعیِ واتساپت، رازِ امروزه: زیر ویدیوی اینستاگرام «ولی» رو کامنت کن.

## تمرین

تعارف ایرانی: آخرش چی گفت؟ این کد چی چاپ می‌کنه؟ (⁦`split()`⁩ خالی = از هر فاصله تیکه می‌کنه؛ ⁦`[-1]`⁩ = آخرین تیکه)

</div>

```python
s = "Na merci na bashe"
print(s.split()[-1])
```
