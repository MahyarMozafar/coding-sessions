# Day 48: dates and time with `datetime` (when exactly is the Persian new year?)

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: today's secret (comment «عید» under the Instagram video): a live countdown to the new year

`datetime` is part of Python itself: no `pip install` needed.

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

It prints the weekday of the new-year moment (`Saturday`), then how long is left, for example `91 days, 3:54:42.519306`.

## What it means

- The Persian new year 1406 starts (سال تحویل) on Saturday 29 Esfand 1405 at 23:54:43 Tehran time, which is 20 March 2027. Nowruz day (1 Farvardin) is the next day, Sunday 21 March 2027.
- Python only knows the Gregorian calendar, so we give it the Gregorian date.
- `from datetime import datetime`: from the `datetime` box (module), bring the `datetime` tool. Same word twice: the box and the tool inside it.
- `datetime(2027, 3, 20, 23, 54, 43)`: year, month, day, hour, minute, second. `23` = 11 at night.
- `t.strftime("%A")`: `%A` gives the name of the weekday.
- `datetime.now()`: right now. `t - datetime.now()` = how long is left: days, then hours:minutes:seconds, then millionths of a second after the dot. Run it again and the number is smaller.

## Exercise

Which day of the week were you born? Change your birthday to the Gregorian calendar first, put it in line 2 (year, month, day), and print `%A`.

---

<div dir="rtl">

# روز 48: تاریخ و زمان با ⁦`datetime`⁩ (سال تحویل دقیقاً کِیه؟)

- ⁦`main.py`⁩: کد داخل ویدیو
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)
- ⁦`bonus.py`⁩: رازِ امروز (زیر ویدیوی اینستاگرام «عید» رو کامنت کن): ثانیه‌شمار زنده تا سال تحویل

⁦`datetime`⁩ توی خود پایتونه: ⁦`pip install`⁩ نمی‌خواد.

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

اول روزِ هفته‌ی سال تحویل رو چاپ می‌کنه (⁦`Saturday`⁩)، بعد اینکه چقدر مونده؛ مثلاً ⁦`91 days, 3:54:42.519306`⁩.

## یعنی چی؟

- سال تحویل 1406: شنبه 29 اسفند 1405، ساعت 23:54:43 به وقت تهران؛ یعنی 20 مارس 2027. عید (اول فروردین) فرداشه: یکشنبه 21 مارس 2027.
- پایتون فقط تاریخ میلادی بلده، پس تاریخ میلادی رو بهش می‌دیم.
- ⁦`from datetime import datetime`⁩: از جعبه‌ی ⁦`datetime`⁩، ابزار ⁦`datetime`⁩ رو بیار. اولی جعبه‌ست، دومی ابزارِ توش.
- ⁦`datetime(2027, 3, 20, 23, 54, 43)`⁩: سال، ماه، روز، ساعت، دقیقه، ثانیه. ⁦`23`⁩ یعنی یازده شب.
- ⁦`t.strftime("%A")`⁩: ⁦`%A`⁩ اسم روزِ هفته رو می‌ده.
- ⁦`datetime.now()`⁩: همین الان. ⁦`t - datetime.now()`⁩ یعنی چقدر مونده: روزها، بعد ساعت:دقیقه:ثانیه، و بعد از نقطه میلیونیم ثانیه. دوباره اجرا کنی، عدد کمتر می‌شه.

## تمرین

تو چه روزی از هفته به دنیا اومدی؟ اول تاریخ تولدت رو میلادی کن، بذارش توی خط 2 (سال، ماه، روز) و ⁦`%A`⁩ رو چاپ کن.

</div>
