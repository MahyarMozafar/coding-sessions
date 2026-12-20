# Day 51: 🛠 project: an expense tracker saved as JSON (every Snapp Food order is small… but the month?)

- `main.py`: the code from the video: adds up each group of costs and saves the totals in `month.json`
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3`.)

It prints `{'food': 1250, 'taxi': 260, 'cafe': 95}` and makes the file `month.json` next to it.
Prices are in thousand toman: `1250` = 1,250,000 toman.

## What it means

- `costs = [ ... ]`: a list (Day 21) of this month's costs. Each small `["food", 300]` is one cost: a name and a price.
  `food` = Snapp Food orders: four small orders (300, 350, 280, 320).
- `total = {}`: an empty dictionary (Day 27). The total of each group goes here.
- `for name, cost in costs:`: takes the costs one by one, one pair each round (like Day 25). Round 1: `name = "food"`, `cost = 300`.
- `if name in total:`: is this name already in the dictionary? (`in`, Day 24)
  - yes → `total[name] += cost`: add the price on top of it (`+=` = `total[name] = total[name] + cost`).
  - no (`else`, Day 12) → `total[name] = cost`: a new place for it, with this price.
- `print(total)`: food 1250, taxi 260, cafe 95. Four small orders beat everything!
- `import json` + `json.dump(total, f)`: save the totals in a file (Day 49), opened with `"w"` = write (Day 41). Next month it is still there.

## Exercise

Write your own costs of this week in the same `costs` list (your names, your prices). Which group ate the most? Write it in the comments!

---

<div dir="rtl">

# روز 51: 🛠 پروژه: دفتر خرج که با JSON ذخیره می‌شه (هر سفارش اسنپ‌فود کوچیکه… ولی جمع ماه؟)

- ⁦`main.py`⁩: کد ویدیو: جمعِ هر دسته از خرج‌ها رو حساب می‌کنه و توی ⁦`month.json`⁩ ذخیره می‌کنه
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

⁦`{'food': 1250, 'taxi': 260, 'cafe': 95}`⁩ رو چاپ می‌کنه و فایل ⁦`month.json`⁩ رو کنارش می‌سازه.
قیمت‌ها به هزار تومنه: ⁦`1250`⁩ = یک میلیون و 250 هزار تومن.

## یعنی چی؟

- ⁦`costs = [ ... ]`⁩: یه لیست (روز 21) از خرج‌های این ماه. هر ⁦`["food", 300]`⁩ کوچیک = یه خرج: اسم و قیمت. ⁦`food`⁩ = سفارش‌های اسنپ‌فود: چهار تا سفارشِ کوچیک (300، 350، 280، 320).
- ⁦`total = {}`⁩: یه دیکشنری خالی (روز 27). جمعِ هر دسته اینجا می‌ره.
- ⁦`for name, cost in costs:`⁩: خرج‌ها رو یکی‌یکی برمی‌داره؛ هر دور یه جفت (مثل روز 25). دور اول: ⁦`name = "food"`⁩ و ⁦`cost = 300`⁩.
- ⁦`if name in total:`⁩: این اسم توی دیکشنری هست؟ (⁦`in`⁩، روز 24)
  - آره ← ⁦`total[name] += cost`⁩: قیمت رو روش اضافه کن (⁦`+=`⁩ یعنی ⁦`total[name] = total[name] + cost`⁩).
  - نه (⁦`else`⁩، روز 12) ← ⁦`total[name] = cost`⁩: یه جای تازه براش، با همین قیمت.
- ⁦`print(total)`⁩: غذا 1250، تاکسی 260، کافه 95. چهار تا سفارشِ کوچیک از همه بیشتر شد!
- ⁦`import json`⁩ و ⁦`json.dump(total, f)`⁩: جمع‌ها رو توی فایل ذخیره کن (روز 49)، با ⁦`"w"`⁩ یعنی نوشتن (روز 41). ماه دیگه هم سر جاشه.

## تمرین

خرج‌های این هفته‌ی خودت رو توی همون لیست ⁦`costs`⁩ بنویس (اسم‌ها و قیمت‌های خودت). کدوم دسته بیشتر خورده؟ توی کامنت‌ها بنویس!

</div>
