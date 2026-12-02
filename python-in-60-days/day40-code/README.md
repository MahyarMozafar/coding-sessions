# Day 40: `try / except`

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: a program that never gives up: it asks again until you type a real number (`while True` + `try`)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

It asks you questions in the terminal (or shows random / today's results): type your answer and press Enter.

## What it means

- `try:` means: give it a go. The lines under it (4 spaces in) run as normal.
- If one of them makes an error, Python does NOT crash: it jumps straight to `except`. Here `int("bist")` can't turn the word into a number, so a `ValueError` happens, `print("Sabt shod!")` is skipped and `Faqat adad!` is printed instead. Type a real number and `except` is skipped.
- Every error has its own name: dividing by zero is a `ZeroDivisionError`, and `except ZeroDivisionError:` catches only that one.
- A program that never gives up (it asks again until you type a real number) is today's secret: comment «کرش» under the Instagram video.

## Exercise

Make this line crash-proof: `n = int(input("Adad? "))` (hint: `try` and `except ValueError`). Write your answer in the comments!

---

<div dir="rtl">

# روز 40: مدیریت خطا با ⁦`try / except`⁩

- ⁦`main.py`⁩: کد داخل ویدیو
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحانش کن!)
- ⁦`bonus.py`⁩: برنامه‌ای که ول‌کن نیست: تا عدد درست نزنی دوباره می‌پرسه (⁦`while True`⁩ و ⁦`try`⁩)

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

## یعنی چی؟

- ⁦`try:`⁩ یعنی امتحانش کن. خط‌های زیرش (با 4 تا فاصله) مثل همیشه اجرا می‌شن.
- اگه یکی‌شون ارور بده، پایتون کرش نمی‌کنه: مستقیم می‌پره به ⁦`except`⁩. اینجا ⁦`int("bist")`⁩ نمی‌تونه کلمه رو عدد کنه، پس یه ⁦`ValueError`⁩ پیش میاد، ⁦`print("Sabt shod!")`⁩ رد می‌شه و به‌جاش ⁦`Faqat adad!`⁩ چاپ می‌شه. عدد درست بزنی، ⁦`except`⁩ رد می‌شه.
- هر ارور اسم خودش رو داره: تقسیم بر صفر ⁦`ZeroDivisionError`⁩ ـه و ⁦`except ZeroDivisionError:`⁩ فقط همون رو می‌گیره.
- برنامه‌ای که ول‌کن نیست (تا عدد درست نزنی دوباره می‌پرسه) رازِ امروزه: زیر ویدیوی اینستاگرام «کرش» رو کامنت کن.

## تمرین

این خط رو ضدِ کرش کن!

</div>

```python
n = int(input("Adad? "))
```
