# Day 31: 🛠 Project: a contact book that won't let you call your ex

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

It asks `Call who?` in the terminal: type a name (`Ex` or `Mom`) and press Enter.

## What it means

- `book = {"Mom": "0912", "Ex": "0901"}` is the contact book, a **dictionary** (Day 26): the name is the key, the number is the value. (The numbers are short and fake.)
- `input("Call who? ")` asks you a question (Day 7); your answer goes into `name`.
- `if name == "Ex":` asks "is it the ex?" (`==` means "is it the same?", Day 11).
  - If yes: `Blocked. Go to sleep!`
  - `else` (otherwise): anyone else gets called, and `book[name]` gives that person's number.
- The spaces at the start of a line mean "this line belongs to the `if` / `else` above it".
- `book.pop("Ex")` deletes the ex from the book for good (`pop`, Day 23; here it takes a name). After it, `book` is only `{'Mom': '0912'}`.

## Exercise

Block one more person (your boss, maybe?). Hint: `or` (Day 14). Write your code in the comments!

---

<div dir="rtl">

# روز 31: 🛠 پروژه: دفترچه تلفنی که نمی‌ذاره به اکست زنگ بزنی

- ⁦`main.py`⁩: کد داخل ویدیو
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

توی ترمینال می‌پرسه ⁦`Call who?`⁩: یه اسم بنویس (⁦`Ex`⁩ یا ⁦`Mom`⁩) و Enter بزن.

## یعنی چی؟

- ⁦`book = {"Mom": "0912", "Ex": "0901"}`⁩ دفترچه تلفنه، یه **دیکشنری** (روز 26): اسم کلیده، شماره مقدار. (شماره‌ها کوتاه و الکی‌ان.)
- ⁦`input("Call who? ")`⁩ ازت می‌پرسه (روز 7)؛ جوابت می‌ره توی ⁦`name`⁩.
- ⁦`if name == "Ex":`⁩ می‌پرسه: اکسه؟ (⁦`==`⁩ یعنی «همینه؟»، روز 11)
  - اگه آره: ⁦`Blocked. Go to sleep!`⁩ (بلاک شد؛ برو بخواب!)
  - ⁦`else`⁩ یعنی وگرنه: هر کس دیگه بود زنگ می‌زنه، و ⁦`book[name]`⁩ شماره‌ی همون اسم رو میاره.
- فاصله‌ی اول خط یعنی این خط مالِ همون ⁦`if`⁩ / ⁦`else`⁩ بالاییه.
- ⁦`book.pop("Ex")`⁩ اکس رو برای همیشه از دفترچه پاک می‌کنه (⁦`pop`⁩، روز 23؛ اینجا با اسم). بعدش ⁦`book`⁩ فقط ⁦`{'Mom': '0912'}`⁩ ـه.

## تمرین

یه نفر دیگه رو هم بلاک کن (مثلاً رئیست!). راهنما: ⁦`or`⁩ (روز 14). کدت رو کامنت کن!

</div>
