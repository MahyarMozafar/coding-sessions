# Day 52: classes and objects: make your own game character (write once, build a thousand)

- `main.py`: the code from the video: one mould `Hero`, two characters, then an army of 1000
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: a small fight game: your hero against the Div

## Run it

```bash
python main.py
```

(On Mac use `python3`.)

It prints `Rostam 100`, `Div 80` and `1000`.

## What it means

- `class Hero:`: makes a **mould**, like a cookie cutter. `Hero` is its name (class names start with a capital letter). This is called a **class**.
- `pass`: nothing inside yet. The line is moved right, so it belongs to the mould.
- `h1 = Hero()`: take one thing out of the mould. That thing is called an **object**.
- `h1.name = "Rostam"` and `h1.joon = 100`: the dot means "this character's". `joon` = health.
- `h2 = Hero()`: the same mould, a second character. Each one has its own name and health.
- `army = [Hero() for i in range(1000)]`: a list in one line (Day 30) that uses the mould 1000 times (`range`, Day 16).
- `print(len(army))`: `len` = how many things are inside. It prints `1000`.

## Exercise

Make your own character with your name: three lines, like `h2`. Then print it.

---

<div dir="rtl">

# روز 52: کلاس و شیء: کاراکتر بازیِ خودت رو بساز (یه بار بنویس، هزار بار بساز)

- ⁦`main.py`⁩: کد ویدیو: یه قالب به اسم ⁦`Hero`⁩، دو تا کاراکتر، و بعد یه لشکر هزار نفره
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)
- ⁦`bonus.py`⁩: یه بازی کوچیک: قهرمانِ تو در برابر دیو

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

⁦`Rostam 100`⁩ و ⁦`Div 80`⁩ و ⁦`1000`⁩ رو چاپ می‌کنه.

## یعنی چی؟

- ⁦`class Hero:`⁩: یه **قالب** می‌سازه، مثل قالب کلوچه. اسمش ⁦`Hero`⁩ (اسم قالب با حرف بزرگ). به این می‌گن **کلاس**.
- ⁦`pass`⁩: فعلاً هیچی توش نیست. خط جلو رفته، یعنی توی قالبه.
- ⁦`h1 = Hero()`⁩: یکی از قالب دربیار. به اون می‌گن **شیء** (⁦object⁩).
- ⁦`h1.name = "Rostam"`⁩ و ⁦`h1.joon = 100`⁩: نقطه یعنی «مالِ همین کاراکتر». ⁦`joon`⁩ = جون.
- ⁦`h2 = Hero()`⁩: همون قالب، یه کاراکتر دیگه. هر کدوم اسم و جونِ خودش.
- ⁦`army = [Hero() for i in range(1000)]`⁩: یه لیست توی یه خط (روز 30) که هزار بار از قالب می‌سازه (⁦`range`⁩، روز 16).
- ⁦`print(len(army))`⁩: ⁦`len`⁩ یعنی چند تا توشه. ⁦`1000`⁩ رو چاپ می‌کنه.

## تمرین

کاراکترِ خودت رو با اسم خودت بساز: سه خط، مثل ⁦`h2`⁩. بعد چاپش کن.

</div>
