# Day 56 · Build a bank account in Python

Start with 100. Try to take 120, then 30. The first request fails, so you still have 100 for the second one. This is a practice model using positive whole numbers.

Run these files one at a time. On Windows, use `python` in place of `python3`.

```sh
python3 main.py
python3 exercise.py
python3 bonus.py
```

**Video output**

```text
Low funds
70
```

**Try it first.** Add `a.take(70)` at the end of `main.py`. Will you see another warning or a number? Check `exercise.py` after you make a guess.

**Homework.** Add a method called `add` that deposits money using `+=`. In `bonus.py`, a deposit of 50 followed by a withdrawal of 20 leaves 30. The bonus also rejects zero and negative amounts.

<div dir="rtl" style="font-family: Vazirmatn, sans-serif">

## روز ۵۶ · ساخت حساب بانکی با پایتون

فرض کن ۱۰۰ تومن تو حسابت داری. اول می‌خوای ۱۲۰ تومن برداری. برنامه می‌گه «موجودی کافی نیست» و پولت دست‌نخورده می‌مونه. حالا ۳۰ تومن برمی‌داری و ۷۰ تومن می‌مونه.

برای اجرا، دستورهای بالا رو یکی‌یکی توی پوشه‌ی همین درس بزن. توی ویندوز به جای ⁦`python3`⁩ بنویس ⁦`python`⁩. توی مثال ویدیو فقط مبلغ‌های صحیح و مثبت رو امتحان کن.

- وقتی حساب می‌سازی، ⁦`__init__`⁩ موجودی اولیه رو توی ⁦`self.cash`⁩ می‌ذاره. ⁦`self`⁩ یعنی همین حساب.
- توی ⁦`a.take(30)`⁩ عدد ۳۰ می‌ره توی ⁦`amount`⁩، یعنی مبلغ برداشت.
- اگه مبلغ بیشتر از موجودی باشه، فقط پیغام می‌بینی. در غیر این صورت ⁦`-=`⁩ مبلغ رو کم می‌کنه و موجودی جدید رو نگه می‌داره.

**تمرین** آخر فایل ⁦`main.py`⁩ بنویس ⁦`a.take(70)`⁩. قبل از اجرا حدس بزن چی چاپ می‌شه. بعد با ⁦`exercise.py`⁩ مقایسه کن. حواست باشه شرط «بزرگ‌تر از» با «بزرگ‌تر یا مساوی» فرق داره.

**تکلیف** یه متد به اسم ⁦`add`⁩ بنویس که با ⁦`+=`⁩ پول به حساب اضافه کنه. توی ⁦`bonus.py`⁩ وقتی موجودی به صفر می‌رسه، ۵۰ تومن واریز می‌کنیم و ۲۰ تومن برمی‌داریم. این نسخه مبلغ صفر و منفی رو هم قبول نمی‌کنه.

</div>
