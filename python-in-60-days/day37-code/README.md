# Day 37: Modules: `math` and `random`

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: a full backgammon dice program (`python bonus.py`, Enter = throw, q = quit)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

It asks you questions in the terminal (or shows random / today's results): type your answer and press Enter.

## What it means

- A **module** is a toolbox of ready-made code. `import random` brings in the box of chance tools.
- `random.randint(1, 6)` gives a random whole number from 1 to 6 (both included): one die. Two of them are a backgammon throw. Every run gives new numbers; two sixes come about 1 time in 36.
- `random.choice(names)` picks one item of a list by chance: a fair lottery (here your own name, "Man", is in it too).
- Python has many more modules, for example `math` (square roots, pi). `bonus.py` is the full backgammon dice program (Enter = throw, doubles are called out); the video only shows it running.

## Exercise

Make Python flip a coin for you: heads or tails (hint: `random.choice`). Write your answer in the comments!

---

<div dir="rtl">

# روز 37: ماژول‌ها: ⁦`math`⁩ و ⁦`random`⁩

- ⁦`main.py`⁩: کد داخل ویدیو
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحانش کن!)
- ⁦`bonus.py`⁩: یه تاس‌اندازِ کاملِ تخته‌نرد (Enter = تاس بنداز، q = خروج)

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

## یعنی چی؟

- **ماژول** یه جعبه‌ابزار از کدهای آماده‌ست. ⁦`import random`⁩ جعبه‌ابزارِ شانس رو میاره.
- ⁦`random.randint(1, 6)`⁩ یه عدد صحیح شانسی از 1 تا 6 می‌ده (خود 1 و 6 هم): یه تاس. دو تا ازش یعنی یه بار تاس انداختن توی تخته‌نرد. هر بار اجرا، عددهای تازه؛ جفت شیش تقریباً 1 بار از 36 بار میاد.
- ⁦`random.choice(names)`⁩ یکی از عضوهای لیست رو شانسی برمی‌داره: یه قرعه‌کشیِ منصفانه (اسم خودت، ⁦`"Man"`⁩، هم توشه).
- پایتون کلی ماژول دیگه هم داره، مثلاً ⁦`math`⁩ (جذر، عدد پی). ⁦`bonus.py`⁩ برنامه‌ی کاملِ تاس‌اندازِ تخته‌نرده (Enter = تاس بنداز، جفت‌ها رو داد می‌زنه)؛ توی ویدیو فقط اجراش دیده می‌شه.

## تمرین

کاری کن پایتون برات شیر یا خط بندازه!

</div>
