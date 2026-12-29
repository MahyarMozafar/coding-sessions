# Day 58 · Build a Python quiz, part 1

Remember `Hello world` from Day 1? How many characters does it have, including the space? Today we save that question and a second one from Day 5. Tomorrow we’ll ask the player for answers and keep score.

## Try it

Open a terminal in the folder containing all five lesson files. Run these commands one at a time. On Windows, use `python` instead of `python3`.

```sh
python3 main.py
python3 exercise.py
python3 bonus.py
```

**Before running** — [main.py](main.py) creates or replaces `q.json`. [exercise.py](exercise.py) does the same with `practice.json`. Use a fresh folder or back up any existing files with those names.

1. Look at lines 2–5 of [main.py](main.py). Each question is a key in a dictionary. After the colon comes the answer. Quotes keep both as text, just like the answers players will type.
2. Lines 6–7 open `q.json` for writing. The four spaces put `json.dump(quiz, f)` inside the `with` block. Python closes the file when the block ends.
3. Lines 8–9 open the file again for reading. `json.load(f)` brings the pairs back into a dictionary called `data`.
4. Which answer will line 10 print? Python looks up the text `"2+3*4"` in the dictionary. It reads the answer you saved, so even a wrong answer would come back unchanged.

**Your turn** — Add a comma after the second answer and insert `"3*5"` with its answer before the closing brace. Change the final lookup to use your new key. Check [exercise.py](exercise.py) when you’re done.

**20 more questions** — [bonus.py](bonus.py) reads [extra.json](extra.json) and prints only the questions. Guess before opening the file to check the answers.

<details>
<summary>Check your answers</summary>

Five letters, one space and five more letters make **11**. Multiplication comes first, so 2 + 3 × 4 gives **14**. The extra question gives **15**.

</details>

<div lang="fa" dir="rtl" style="font-family: Vazirmatn, Vazir, Tahoma, sans-serif">

## روز ۵۸ · ساخت بازی کوییز با پایتون، قسمت اول

سلام روز اول یادت هست؟ به نظرت ⁦`Hello world`⁩ با فاصله‌ش چند تا کاراکتر داره؟ امروز همین سؤال و یه سؤال از روز پنجم رو با جواب‌هاشون ذخیره می‌کنیم. فردا نوبت بازی و امتیازه.

### خودت اجرا کن

هر پنج فایل درس رو توی یه پوشه بذار. ترمینال رو توی همون پوشه باز کن و سه دستور بالا رو یکی‌یکی اجرا کن. توی ویندوز به جای ⁦`python3`⁩ بنویس ⁦`python`⁩.

**قبل از اجرا** حواست باشه ⁦`main.py`⁩ فایل ⁦`q.json`⁩ رو از اول می‌نویسه. ⁦`exercise.py`⁩ هم همین کار رو با ⁦`practice.json`⁩ می‌کنه. اگه از قبل فایل‌هایی با این اسم‌ها داری، اول یه کپی ازشون نگه دار.

۱. توی خط‌های ۲ تا ۵، هر سؤال یه کلیده و بعد از دو نقطه جوابش میاد. سؤال و جواب رو توی گیومه گذاشتیم تا هر دو متن باشن، درست مثل جوابی که بازیکن تایپ می‌کنه.

۲. توی خط‌های ۶ و ۷، فایل رو برای نوشتن باز می‌کنیم. چهار فاصله یعنی ⁦`json.dump(quiz, f)`⁩ داخل بخش ⁦`with`⁩ اجرا می‌شه. بعد از این بخش، فایل خودکار بسته می‌شه.

۳. توی خط‌های ۸ و ۹، فایل رو برای خوندن باز می‌کنیم. با ⁦`json.load(f)`⁩ سؤال و جواب‌ها برمی‌گردن توی یه دیکشنری به اسم ⁦`data`⁩.

۴. خط ۱۰ چی چاپ می‌کنه؟ پایتون دنبال متن ⁦`"2+3*4"`⁩ می‌گرده و جوابی رو که خودت ذخیره کردی نشون می‌ده. اگه جواب رو اشتباه نوشته باشی، همون اشتباه رو می‌بینی.

**نوبت توئه** بعد از جواب دوم ویرگول بذار. قبل از آکولاد آخر، سؤال ⁦`"3*5"`⁩ رو با جوابش اضافه کن. توی خط آخر هم کلید جدید رو بذار و نتیجه رو با ⁦`exercise.py`⁩ مقایسه کن.

**۲۰ سؤال بیشتر** فایل ⁦`bonus.py`⁩ رو اجرا کن تا فقط سؤال‌ها رو ببینی. اول خودت جواب بده، بعد ⁦`extra.json`⁩ رو باز کن و جوابات رو چک کن.

<details>
<summary>جواب سؤال‌ها و تمرین</summary>

پنج حرف و یه فاصله و پنج حرف دیگه می‌شه ۱۱ کاراکتر. توی سؤال دوم اول ضرب می‌کنیم، پس جواب می‌شه ۱۴. جواب سؤال سوم هم ۱۵ می‌شه.

</details>
</div>
