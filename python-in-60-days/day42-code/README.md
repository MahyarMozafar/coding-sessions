# Day 42: Read a file, `with open`

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

You should see:

```text
Goftam nakhoon!
Hala dars bekhoon!

Mashin: be Ali

Khooneh: be gorbeh!

Mashin: be Ali
Khooneh: be gorbeh!
```

## What it means

- `open("nakhoon.txt")` with no second letter opens the file for reading (the same as `"r"`): nothing is erased. The file must be next to `main.py`.
- `f.read()` gives the whole text of the file; `print(...)` shows it. `f.close()` closes the file.
- `with open(...) as f:` opens the file and closes it by itself at the end (no `close()` needed). `for line in f:` reads it line by line.
- Every line in the file ends with `\n` (go to the next line), and `print` adds one more: that makes the empty lines. `line.strip()` removes the `\n`.
- A Hafez fortune program (make a wish, Python reads you a verse) is today's secret: comment «فال» under the Instagram video.

## Exercise

How many lines does the will have? What does this code print? Write your answer in the comments!

---

<div dir="rtl">

# روز 42: خواندن فایل با ⁦`with open`⁩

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

- ⁦`open("nakhoon.txt")`⁩ بدون حرف دوم، فایل رو برای خوندن باز می‌کنه (مثل ⁦`"r"`⁩): چیزی پاک نمی‌شه. فایل باید کنار ⁦`main.py`⁩ باشه.
- ⁦`f.read()`⁩ کل متن فایل رو می‌ده؛ ⁦`print(...)`⁩ نشونش می‌ده. ⁦`f.close()`⁩ فایل رو می‌بنده.
- ⁦`with open(...) as f:`⁩ فایل رو باز می‌کنه و آخرش خودش می‌بنده (دیگه ⁦`close()`⁩ نمی‌خواد). ⁦`for line in f:`⁩ خط‌به‌خط می‌خونه.
- ته هر خطِ فایل یه ⁦`\n`⁩ هست (برو خط بعد) و ⁦`print`⁩ هم یکی اضافه می‌کنه: این‌جوری خط خالی درست می‌شه. ⁦`line.strip()`⁩ اون ⁦`\n`⁩ رو پاک می‌کنه.
- فال حافظ با پایتون (نیت کن، پایتون یه بیت برات می‌خونه) رازِ امروزه: زیر ویدیوی اینستاگرام «فال» رو کامنت کن.

## تمرین

وصیت‌نامه چند خطه؟ این کد چی چاپ می‌کنه؟ (⁦`readlines`⁩ = لیستِ خط‌های فایل)

</div>

```python
f = open("vasiyat.txt")
print(len(f.readlines()))
```
