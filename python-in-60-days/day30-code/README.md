# Day 30: list comprehension (where did my salary go?)

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

## What it means

- `spends = [1200, 4500, 400, 8000, 300]` is this month's spends in thousand toman: Snapp, phone installment, café, rent, groceries.
- The old way (Day 22) takes 5 lines: an empty list `big = []`, `for`, `if`, and `big.append(x)`.
- `big = [x for x in spends if x > 1000]` does the same in **one line** (a **list comprehension**):
  - `[ ]` = make a new list
  - `for x in spends` = take the spends one by one; each one is called `x`
  - `if x > 1000` = keep it only if it is more than 1000 (`>` means "more than")
- `print(big)` prints `[1200, 4500, 8000]`: Snapp, phone installment, rent.
- `sum(big)` adds them up (Day 28): `13700` = 13.7 million, more than half of a 27 million salary!

## Exercise

With the same one line, pick out the spends under 500. Write your answer in the comments!

---

<div dir="rtl">

# روز 30: ساختن لیست توی یه خط (حقوقم کجا رفت؟)

- ⁦`main.py`⁩: کد داخل ویدیو
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

## یعنی چی؟

- ⁦`spends = [1200, 4500, 400, 8000, 300]`⁩ خرج‌های این ماهه، به هزار تومان: اسنپ، قسط گوشی، کافه، اجاره، خرید خونه.
- راه قدیمی (روز 22) پنج خطه: یه لیست خالی ⁦`big = []`⁩، بعد ⁦`for`⁩، ⁦`if`⁩ و ⁦`big.append(x)`⁩.
- ⁦`big = [x for x in spends if x > 1000]`⁩ همین کار رو **توی یه خط** می‌کنه (اسمش **list comprehension** ـه):
  - ⁦`[ ]`⁩ یعنی یه لیست تازه بساز
  - ⁦`for x in spends`⁩ یعنی خرج‌ها رو یکی‌یکی بردار؛ اسم هر کدوم ⁦`x`⁩ ـه
  - ⁦`if x > 1000`⁩ یعنی فقط اگه از 1000 بیشتره، نگهش دار (⁦`>`⁩ یعنی بیشتر از)
- ⁦`print(big)`⁩ چاپ می‌کنه ⁦`[1200, 4500, 8000]`⁩: اسنپ، قسط گوشی، اجاره.
- ⁦`sum(big)`⁩ جمعشون می‌کنه (روز 28): ⁦`13700`⁩ یعنی 13.7 میلیون؛ بیشتر از نصف حقوق 27 میلیونی!

## تمرین

با همین یه خط، خرج‌های زیر 500 رو جدا کن. جوابت رو کامنت کن!

</div>
