# Day 55 · What did Pashmak inherit?

Yesterday you taught one cat to eat. Now Hapu needs to eat too.
Write `eat` once in `Animal`. Both pets can use it. This is **inheritance**.

1. Run `python3 main.py` (or `python main.py` on Windows).
2. Read `class Cat(Animal):` as “a cat is an animal”.
3. Follow `p.eat()`. Python looks in `Cat` first, then finds `eat` in `Animal`.
   The dog gets the same method. Only the cat has `meow`. Only the dog has `bark`.

```text
Meow
Yum
Woof
Yum
```

**Try it** — Add `sleep` once so that `p.sleep()` and `h.sleep()` each print `Zzz`.
Compare your code with `exercise.py`.

**Homework** — Add a bird that can sing and eat. Can you do it without copying `eat`?

**Game** — Run `python3 bonus.py`. Read the sound and feed the right pet.
Enter 1 for Pashmak or 2 for Hapu. Each correct choice earns one point. Can you get 5 out of 5?

<div dir="rtl" style="font-family: Vazirmatn, sans-serif">

## روز ۵۵ · پشمک چی به ارث برده؟

دیروز به پشمک غذا خوردن یاد دادی. حالا هاپو هم باید غذا بخوره. این بار غذا خوردن رو فقط یه بار توی ⁦`Animal`⁩ می‌نویسیم و هر دو بلد می‌شن. به این می‌گن **ارث‌بری**.

۱. روی مک ⁦`python3 main.py`⁩ و روی ویندوز ⁦`python main.py`⁩ رو اجرا کن. خروجی رو با چهار خط بالا مقایسه کن.

۲. وقتی می‌نویسی ⁦`class Cat(Animal):`⁩ یعنی گربه یه جور حیوونه.

۳. با ⁦`p.eat()`⁩ پایتون اول توی ⁦`Cat`⁩ دنبال ⁦`eat`⁩ می‌گرده. اونجا نیست، پس می‌ره سراغ ⁦`Animal`⁩ و پیداش می‌کنه. هاپو هم همین‌طوری غذا می‌خوره، ولی میو کردن رو فقط پشمک بلده و پارس کردن رو فقط هاپو.

**تمرین** — ⁦`sleep`⁩ رو کجا بنویسی که با ⁦`p.sleep()`⁩ و ⁦`h.sleep()`⁩ هر بار ⁦`Zzz`⁩ چاپ بشه؟ اول خودت امتحان کن، بعد ⁦`exercise.py`⁩ رو ببین.

**تکلیف** — یه پرنده اضافه کن که آواز بخونه و غذا هم بخوره. می‌تونی بدون کپی کردن ⁦`eat`⁩ این کار رو بکنی؟

**بازی** — با ⁦`python3 bonus.py`⁩ بازی رو شروع کن. از روی صدایی که نوشته شده حدس بزن کی گشنه‌شه. برای پشمک ۱ و برای هاپو ۲ رو با کیبورد انگلیسی بزن. هر جواب درست یه امتیاز داره. چند تا از پنج تا رو درست می‌گی؟

</div>
