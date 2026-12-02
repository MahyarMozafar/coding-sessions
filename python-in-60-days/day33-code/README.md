# Day 33: Parameters and arguments

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

You should see:

```text
3
3
3
3
```

## What it means

- `def trick(n):` makes a function with an empty spot `n` (a **parameter**). When you call `trick(7)`, the `7` (the **argument**) goes into `n`.
- The 4 lines are the 4 steps: double it, add 6, take half (`//` divides without decimals), then take away the number you started with.
- `trick(7)`, `trick(100)`, `trick(1000000)`: every number gives 3. Why? (n × 2 + 6) ÷ 2 = n + 3, and n + 3 − n = 3.

## Exercise

Change the 6 to a 10. What does the function print now, for any number? Write your answer in the comments!

---

<div dir="rtl">

# روز 33: پارامتر و آرگومان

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

- ⁦`def trick(n):`⁩ یه تابع با یه جای خالی به اسم ⁦`n`⁩ می‌سازه (پارامتر). وقتی ⁦`trick(7)`⁩ رو صدا می‌زنی، ⁦`7`⁩ (آرگومان) می‌ره توی ⁦`n`⁩.
- 4 خطِ تابع همون 4 قدمن: دو برابر، به‌علاوه‌ی 6، نصف (⁦`//`⁩ یعنی تقسیم بدون اعشار)، منهای عدد اول.
- هر عددی بدی، جواب 3 می‌شه؛ چون (n × 2 + 6) ÷ 2 = n + 3 و n + 3 − n = 3.

## تمرین

به‌جای 6 بنویس 10؛ جواب چند می‌شه؟

</div>
