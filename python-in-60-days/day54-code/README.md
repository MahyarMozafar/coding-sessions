# Day 54: methods and `self`: a cat that plays and eats

- `main.py`: the code from the video: a `Cat` with two methods, `play` and `eat`
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: a small cat game; your cat is saved in a file

## Run it

```bash
python main.py
```

(On Mac use `python3`.)

It prints `Pashmak 1` and then `Pashmak 3`.

## What it means

- **Method**: a function (`def`) that lives inside a class. It is something the cat can do.
- `def play(self):`: every time the cat plays, it loses one life: `self.joon = self.joon - 1`. `joon` = health.
- `self`: "this cat". Other cats keep their own `joon`.
- `p.play()`: the dot means "Pashmak, do this!". The brackets are empty, because Python fills in `self` by itself.
- `p.eat()`: the cat eats, and its `joon` is 3 again.

## Exercise

Teach your cat to sleep: write a method called `sleep` that prints `Zzz`. Then call it with a dot.

---

<div dir="rtl">

# روز 54: متدها و ⁦`self`⁩: گربه‌ای که بازی می‌کنه و غذا می‌خوره

- ⁦`main.py`⁩: کد ویدیو: قالبِ ⁦`Cat`⁩ با دو تا متد: ⁦`play`⁩ و ⁦`eat`⁩
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)
- ⁦`bonus.py`⁩: یه بازی کوچیک با گربه؛ گربه‌ت توی یه فایل ذخیره می‌شه

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

اول ⁦`Pashmak 1`⁩ و بعد ⁦`Pashmak 3`⁩ رو چاپ می‌کنه.

## یعنی چی؟

- **متد**: تابعی (⁦`def`⁩) که داخلِ کلاسه؛ یعنی کاری که گربه بلده.
- ⁦`def play(self):`⁩: هر بار بازی، یه جون کم می‌کنه: ⁦`self.joon = self.joon - 1`⁩. ⁦`joon`⁩ = جون.
- ⁦`self`⁩: یعنی «همین گربه». جونِ گربه‌های دیگه دست نمی‌خوره.
- ⁦`p.play()`⁩: نقطه یعنی «پشمک، این کار رو بکن!». پرانتز خالیه، چون ⁦`self`⁩ رو پایتون خودش پر می‌کنه.
- ⁦`p.eat()`⁩: گربه غذا می‌خوره و جونش دوباره 3 می‌شه.

## تمرین

به گربه‌ت خوابیدن یاد بده: یه متد به اسمِ ⁦`sleep`⁩ بنویس که ⁦`Zzz`⁩ چاپ کنه. بعد با نقطه صداش بزن.

</div>
