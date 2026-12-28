# Day 57 · Clean code in Python

What does `f(3, 4)` mean? The answer is 12, but you still have to guess what was measured. Compare it with `area(3, 4)` in [main.py](main.py). The wall is 3 meters wide and 4 meters tall. Its area is 12 square meters.

## Three habits

1. Pick names that tell the reader what the function and its inputs mean. Rename the inputs inside the formula too.
2. Explain the units. The first string inside the function is its documentation (a docstring). Here we put three double quotes on each side. Indent the docstring and the return line by four spaces. In the video, the editor inserts four spaces when you press Tab.
3. Show the expected types. Each `: int` tells the reader to pass a whole number. The `-> int` says the function should return a whole number. These hints do not check or convert values by themselves.

Open a terminal in this folder. Run one command at a time. On Windows, use `python` in place of `python3`.

```sh
python3 main.py
python3 exercise.py
python3 bonus.py
```

**Practice.** Guess what `print(area(5, 4))` prints before you open [exercise.py](exercise.py).

**Homework.** How many meters of trim would go all the way around the same wall? Write a function named `perimeter`. Add the width and height, then double the sum. Include the units and type hints. Compare with [bonus.py](bonus.py).

<details>
<summary>Check your answers</summary>

The wall covers 5 × 4 = **20 square meters**. Its four edges measure 5 + 4 + 5 + 4 = **18 meters**. The programs print only the numbers.

</details>

<div dir="rtl" style="font-family: Vazirmatn, sans-serif">

## روز ۵۷ · کد تمیز در پایتون

از روی ⁦`f(3, 4)`⁩ می‌فهمی عدد ۱۲ چی رو نشون می‌ده؟ توی ⁦`main.py`⁩ اسم تابع رو گذاشتیم ⁦`area`⁩، یعنی مساحت. عرض دیوار ۳ متره و ارتفاعش ۴ متر. پس مساحتش می‌شه ۱۲ متر مربع.

### سه عادت برای نوشتن کد تمیز

۱. اسم‌ها رو طوری انتخاب کن که معنی‌شون معلوم باشه. ⁦`width`⁩ یعنی عرض و ⁦`height`⁩ یعنی ارتفاع. وقتی اسم ورودی‌ها رو عوض می‌کنی، توی فرمول هم همون اسم‌ها رو بنویس.

۲. اولین چیزی که داخل تابع نوشتیم یه متن کوتاهه که واحدها رو توضیح می‌ده. به این متن می‌گن ⁦`docstring`⁩. اینجا دو طرفش سه‌تا علامت نقل‌قول دوتایی گذاشتیم. خط توضیح و خط ⁦`return`⁩ هر دو با چهار فاصله شروع می‌شن. ویرایشگر توی ویدیو طوری تنظیم شده که با زدن ⁦`Tab`⁩ چهار فاصله وارد می‌کنه.

۳. کنار هر ورودی، ⁦`: int`⁩ یعنی انتظار داریم عدد صحیح بگیریم. آخر خط، ⁦`-> int`⁩ یعنی انتظار داریم عدد صحیح برگردونیم. این راهنماها به‌خودی‌خود جلوی ورود عدد اعشاری رو نمی‌گیرن و اونو به عدد صحیح هم تبدیل نمی‌کنن.

دستورهای بالا رو توی پوشه‌ی همین درس یکی‌یکی اجرا کن. توی ویندوز به جای ⁦`python3`⁩ بنویس ⁦`python`⁩.

**تمرین** اگه عرض بشه ۵ متر و ارتفاع ۴ متر بمونه، چه عددی چاپ می‌شه؟ اول حدس بزن، بعد ⁦`exercise.py`⁩ رو اجرا کن.

**تکلیف** برای قاب گرفتن دور همین دیوار چند متر نوار لازم داری؟ یه تابع به اسم ⁦`perimeter`⁩ بنویس. عرض و ارتفاع رو جمع کن و حاصل رو دو برابر کن. توضیح واحدها و راهنمای نوع داده یادت نره. جوابت رو با ⁦`bonus.py`⁩ مقایسه کن.

<details>
<summary>جواب تمرین و تکلیف</summary>

مساحت دیوار ۲۰ متر مربعه. برای محیط، طول چهار ضلع رو جمع می‌کنیم و می‌رسیم به ۱۸ متر. برنامه‌ها فقط عدد رو چاپ می‌کنن.

</details>
</div>
