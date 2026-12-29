# Day 60 · Build a Python quiz, part 3

You got both answers right yesterday. Today you got one. The game should show one point and remember your best score of two.

## Play three rounds

Start with a fresh folder containing [main.py](main.py), [q.json](q.json) and [exercise.py](exercise.py). Open a terminal there. On Windows you can use `python` instead of `python3`.

```sh
python3 main.py
```

Answer each question with digits and press Enter. Repeat the command in the same folder for each round. Open `best.txt` after each game to check the record.

| Round | `len('Hello world')` | `2+3*4` | On screen | In the file |
| --- | --- | --- | --- | --- |
| 1 | 11 | 14 | `Score: 2` | `2` |
| 2 | 11 | 20 | `Score: 1` | `2` |
| 3 | 11 | 14 | `Score: 2` | `2` |

## How the game remembers

- Lines 1–9 run the [Day 59 quiz](../day59-code/). Each round starts with zero points.
- Lines 10–12 try to open the record file. `f` is the open file. `f.read()` returns text. `int("2")` gives us the number 2 so we can compare scores. The file closes when we leave the indented block under `with`.
- Lines 13–14 start the record at zero if the file is missing. Leave the saved number as a whole number. An empty file or a word would cause a different error.
- Lines 15–17 open the file for writing only when the new score is higher. This matters because `"w"` clears an existing file or creates a missing one. `str(2)` turns the number into text for `write`. A first score of zero creates no file.

**Your turn** — What happens if you score two again? Add a message for a tie. Run `python3 exercise.py` to check the answer. The two programs share the same record.

A tie leaves the file untouched because `2 > 2` is false. In the answer, `elif` checks equality if you did not beat the record. `max` picks the larger number to display.

Tomorrow we finish the quiz and celebrate graduation!

<div lang="fa" dir="rtl" style="font-family: Vazirmatn, Vazir, Tahoma, sans-serif">

## روز ۶۰ · ساخت بازی کوییز با پایتون، قسمت سوم

دیروز دوتا درست زدی، امروز یکی. بازی باید امتیاز امروزت رو یک نشون بده و یادش بمونه که رکوردت دوئه.

### سه دست بازی کن

سه فایل ⁦`main.py`⁩ و ⁦`q.json`⁩ و ⁦`exercise.py`⁩ رو توی یه پوشه‌ی تازه بذار. ترمینال رو همون‌جا باز کن و دستور بالای صفحه رو اجرا کن. توی ویندوز می‌تونی به جای ⁦`python3`⁩ بنویسی ⁦`python`⁩.

هر جواب رو با رقم‌های انگلیسی بنویس و اینتر بزن. هر بار از همون پوشه برنامه رو اجرا کن. بعد از هر دست، فایل ⁦`best.txt`⁩ رو باز کن و رکوردت رو ببین.

۱. اول ⁦`11`⁩ و بعد ⁦`14`⁩ رو بزن. دو امتیاز می‌گیری و عدد دو توی فایل ذخیره می‌شه.

۲. این بار ⁦`11`⁩ و ⁦`20`⁩ رو بزن. یه امتیاز می‌گیری، ولی رکوردت هنوز دوئه.

۳. دوباره ⁦`11`⁩ و ⁦`14`⁩ رو بزن. حالا با رکورد قبلیت مساوی شدی.

### بازی چطوری رکوردت رو یادش می‌مونه؟

خط‌های ۱ تا ۹ همون بازی روز ۵۹ هستن. امتیاز هر دست از صفر شروع می‌شه.

توی خط‌های ۱۰ تا ۱۲ با ⁦`try`⁩ سعی می‌کنیم فایل رکورد رو باز کنیم. اسم فایل بازشده توی کدمون ⁦`f`⁩ هست. با ⁦`f.read()`⁩ متنش رو می‌خونیم و با ⁦`int`⁩ به عدد صحیح تبدیلش می‌کنیم تا بشه امتیازها رو مقایسه کرد. وقتی از بخش تورفته‌ی ⁦`with`⁩ میایم بیرون، فایل بسته می‌شه.

توی خط‌های ۱۳ و ۱۴ اگه فایل پیدا نشه، با ⁦`except FileNotFoundError`⁩ رکورد رو صفر می‌گیریم. اگه فایل خالی باشه یا توش کلمه نوشته باشی، خطای دیگه‌ای می‌گیری.

توی خط‌های ۱۵ تا ۱۷ فقط وقتی امتیازت بیشتره، فایل رو با حالت ⁦`"w"`⁩ باز می‌کنیم. این کار فایل رو می‌سازه یا اگه از قبل باشه، محتواش رو پاک می‌کنه. با ⁦`str`⁩ امتیاز رو به متن تبدیل می‌کنیم تا بشه با ⁦`write`⁩ توی فایل نوشت. اگه دست اول صفر بگیری، هنوز فایلی ساخته نمی‌شه.

**نوبت توئه** — اگه دوباره دو بگیری، فایل عوض می‌شه؟ کاری کن که موقع مساوی شدن بازی بهت خبر بده. برای دیدن جواب، ⁦`exercise.py`⁩ رو اجرا کن. هر دو برنامه از همون فایل رکورد استفاده می‌کنن.

دو از دو بزرگ‌تر نیست، پس فایل تغییری نمی‌کنه. توی جواب تمرین، اگه رکورد نزده باشی، ⁦`elif`⁩ بررسی می‌کنه که مساوی شدی یا نه. برای نمایش رکورد هم ⁦`max`⁩ عدد بزرگ‌تر رو انتخاب می‌کنه.

فردا بازی‌مونو کامل می‌کنیم و جشن پایان دوره می‌گیریم!

</div>
