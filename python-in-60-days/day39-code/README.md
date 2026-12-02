# Day 39: Reading error messages

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

It prints nothing: every part of `main.py` is a comment. Remove the `#` in front of one part to see its error.

## What it means

- An error is not the end: it is Python telling you what went wrong. Read it **from the bottom**: the last line says WHAT (the error's name + a short reason), `line N` says WHERE.
- `NameError`: Python does not know this name. Here `prnit` is a typo, and Python even asks `Did you mean: 'print'?`
- `TypeError`: the types don't fit. Text (`str`) sticks only to text, so `"Sen: " + age` fails; `str(age)` turns the number into text (Day 8).
- `SyntaxError`: the grammar of the code is wrong (here the `:` after `if` is missing). Nothing runs, and the `^` arrow points at the exact spot.
- The three broken parts are comments in `main.py`: remove the `#` to see each error yourself.

## Exercise

Run each of these lines, read its error and fix it: `print(Salam)`, `print("Sen: " + 25)`, `if 5 > 3 print("Ok")`. Write your answer in the comments!

---

<div dir="rtl">

# روز 39: خواندن پیام خطا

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

- ارور آخر کار نیست؛ پایتون داره می‌گه چی اشتباه شده. **از پایین بخونش**: خط آخر می‌گه چی شده (اسم ارور + دلیلش) و ⁦`line N`⁩ می‌گه کجا.
- ⁦`NameError`⁩: پایتون این اسم رو نمی‌شناسه. اینجا ⁦`prnit`⁩ غلط تایپیه و پایتون حتی می‌پرسه: ⁦`Did you mean: 'print'?`⁩
- ⁦`TypeError`⁩: نوع‌ها جور نیستن. متن (⁦`str`⁩) فقط به متن می‌چسبه؛ ⁦`str(age)`⁩ عدد رو متن می‌کنه (روز 8).
- ⁦`SyntaxError`⁩: دستور زبانِ کد غلطه (اینجا دونقطه‌ی بعد از ⁦`if`⁩ جا افتاده). هیچ خطی اجرا نمی‌شه و فلش ⁦`^`⁩ دقیقاً جای اشتباه رو نشون می‌ده.
- سه تا کد خراب توی ⁦`main.py`⁩ به شکل کامنت هستن: ⁦`#`⁩ رو پاک کن تا ارور هر کدوم رو خودت ببینی.

## تمرین

هر خط رو ⁦`Run`⁩ کن و درستش کن!

</div>

```python
print(Salam)
print("Sen: " + 25)
if 5 > 3 print("Ok")
```
