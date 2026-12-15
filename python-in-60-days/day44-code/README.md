# Day 44: Sorting with `key` and `lambda`

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

You should see:

```text
Farvardin
Mehr
Aban
('Man', 2)
```

## What it means

- `sorted()` on words sorts them like a dictionary, by the first letter. It doesn't know months, so the year starts with Aban and Farvardin comes 6th.
- Each month is a pair `(name, number)`, like `("Mehr", 7)`. `x[0]` is the name, `x[1]` is the number (counting from 0).
- `key=` tells `sorted` what to sort by. `lambda x: x[1]` is a tiny one-line function with no name: give it a pair, it gives back the number. So the months are sorted by their number: Farvardin, Mehr, Aban.
- The same `lambda` works on any list of pairs: the family's birthday months. `s[0]` is the first one after sorting.

## Exercise

Three months, sorted with NO key. What does this code print? Write your answer in the comments!

---

<div dir="rtl">

# روز 44: مرتب‌سازی با ⁦`key`⁩ و ⁦`lambda`⁩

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

- ⁦`sorted()`⁩ کلمه‌ها رو مثل لغت‌نامه، از حرف اول مرتب می‌کنه. ماه رو نمی‌شناسه؛ برای همین سال با ⁦`Aban`⁩ شروع می‌شه و ⁦`Farvardin`⁩ ششم می‌شه.
- هر ماه یه جفته: ⁦`("Mehr", 7)`⁩. ⁦`x[0]`⁩ اسمشه و ⁦`x[1]`⁩ شماره‌ش (از 0 می‌شمره).
- ⁦`key=`⁩ به ⁦`sorted`⁩ می‌گه بر اساس چی مرتب کنه. ⁦`lambda x: x[1]`⁩ یه تابع کوچیکِ یه‌خطیِ بی‌اسمه: یه جفت بهش بده، شماره‌ش رو پس می‌ده. پس ماه‌ها بر اساس شماره‌شون مرتب می‌شن: فروردین، مهر، آبان.
- همین ⁦`lambda`⁩ روی هر لیستی از جفت‌ها کار می‌کنه؛ مثلاً ماهِ تولدِ خانواده. ⁦`s[0]`⁩ اولیِ لیست بعد از مرتب‌سازیه.

## تمرین

بدون ⁦`key`⁩، پایتون این سه تا ماه رو چطوری مرتب می‌کنه؟ (مثل لغت‌نامه: از حرف اول)

</div>

```python
m = ["Tir", "Dey", "Mehr"]
print(sorted(m))
```
