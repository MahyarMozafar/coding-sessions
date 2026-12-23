# Day 53: `__init__`: your game character is born with a name and health

- `main.py`: the code from the video: one mould `Hero` with `__init__`, two characters in two lines
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: a small luck game: your hero walks through 7 rooms

## Run it

```bash
python main.py
```

(On Mac use `python3`.)

It prints `Rostam 100` and `Div 80`.

## What it means

- `def __init__(self, name, joon):`: a part of the mould that **runs by itself** every time a character is made. Two underscores on each side.
- `self`: "this character, the one being made". You do not give it, Python does.
- `self.name = name`: put the name you gave onto this character. `joon` = health.
- `h1 = Hero("Rostam", 100)`: one line = one whole character. The order matters: first name, then health.
- `Hero("Sohrab")`: the health is missing, so Python stops and says `TypeError ... missing ... 'joon'`.

## Exercise

Make your own hero in one line, with your name and your health. Then print it.

---

<div dir="rtl">

# روز 53: ⁦`__init__`⁩: کاراکتر بازی با اسم و جون به دنیا میاد

- ⁦`main.py`⁩: کد ویدیو: قالبِ ⁦`Hero`⁩ با ⁦`__init__`⁩، و دو تا کاراکتر توی دو خط
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)
- ⁦`bonus.py`⁩: یه بازی کوچیکِ شانسی: قهرمانِ تو از 7 تا اتاق رد می‌شه

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

⁦`Rostam 100`⁩ و ⁦`Div 80`⁩ رو چاپ می‌کنه.

## یعنی چی؟

- ⁦`def __init__(self, name, joon):`⁩: یه بخش از قالب که موقع ساختنِ هر کاراکتر **خودش اجرا می‌شه**. دو طرفش دو تا خط زیر داره.
- ⁦`self`⁩: یعنی «همین کاراکتری که داره ساخته می‌شه». تو چیزی بهش نمی‌دی؛ پایتون خودش می‌ده.
- ⁦`self.name = name`⁩: اسمی که دادی رو بذار روی همین کاراکتر. ⁦`joon`⁩ = جون.
- ⁦`h1 = Hero("Rostam", 100)`⁩: یه خط = یه کاراکترِ کامل. ترتیب مهمه: اول اسم، بعد جون.
- ⁦`Hero("Sohrab")`⁩: جون رو ندادی، پس پایتون وایمیسته و می‌گه ⁦`'joon'`⁩ کمه.

## تمرین

قهرمانِ خودت رو با یه خط بساز، با اسم و جونِ خودت. بعد چاپش کن.

</div>
