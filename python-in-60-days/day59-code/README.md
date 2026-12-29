# Day 59 · Build a Python quiz, part 2

Can you get both answers right? The game reads the questions from [Day 58](../day58-code/), asks them one at a time and gives you one point for each correct answer.

## Play two rounds

Keep [main.py](main.py) and [q.json](q.json) together. A copy of the questions is included. Open a terminal in this folder and run the command below. On Windows, use `python` in place of `python3`.

```sh
python3 main.py
```

Type each answer and press Enter. Use digits like `14` with no extra spaces. Run the command again for the second round.

| Round | `len('Hello world')` | `2+3*4` | Result |
| --- | --- | --- | --- |
| 1 | 11 | 20 | `Score: 1` |
| 2 | 11 | 14 | `Score: 2` |

The space in `Hello world` counts. In the second question, multiply first. Three times four is twelve, then two more makes fourteen.

## How the score changes

1. Lines 1–3 read the file into `quiz`. Each question is a key and its answer is stored as text.
2. Line 4 sets `score` to zero once per game. Putting it inside the loop would erase your earlier points.
3. Lines 5–6 take one question at a time. `q` holds the question. The plus sign adds the prompt `" = "` to it. `input` waits for you to type and saves your answer as text in `a`.
4. Lines 7–8 compare your answer with `quiz[q]`. The two equal signs ask whether the texts match. If they do, `score += 1` adds one point. The extra four spaces put that step inside the condition.
5. Line 9 starts at the left edge, outside the loop. You see your total once, after the last question.

**Your turn** — Change line 8 to give two points per correct answer. What score do you expect in each round? Try it before opening [exercise.py](exercise.py). Run the answer with `python3 exercise.py`.

**Try 20 questions** — Copy [extra.json](../day58-code/extra.json) into this folder. Change the filename on line 2 of `main.py` to `"extra.json"` and play again. Watch uppercase and lowercase letters.

Tomorrow the game will remember your best score.

<div lang="fa" dir="rtl" style="font-family: Vazirmatn, Vazir, Tahoma, sans-serif">

## روز ۵۹ · ساخت بازی کوییز با پایتون، قسمت دوم

می‌تونی هر دو سؤال رو درست جواب بدی؟ بازی سؤالای روز ۵۸ رو یکی‌یکی می‌پرسه و برای هر جواب درست یه امتیاز می‌گیری.

### دو دست بازی کن

فایل‌های ⁦`main.py`⁩ و ⁦`q.json`⁩ رو کنار هم بذار. سؤالا توی همین پوشه هستن. ترمینال رو توی این پوشه باز کن و دستور بالا رو اجرا کن. توی ویندوز به جای ⁦`python3`⁩ بنویس ⁦`python`⁩.

هر جواب رو با رقم‌های انگلیسی و بدون فاصله‌ی اضافه بنویس و اینتر بزن. دست اول به ترتیب ⁦`11`⁩ و ⁦`20`⁩ رو وارد کن. یه امتیاز می‌گیری. دوباره برنامه رو اجرا کن و این بار ⁦`11`⁩ و ⁦`14`⁩ رو بزن. حالا دو امتیاز داری!

فاصله‌ی بین دو کلمه‌ی ⁦`Hello world`⁩ هم حساب می‌شه. توی سؤال دوم اول سه رو ضرب در چهار می‌کنیم، بعد دو رو به دوازده اضافه می‌کنیم.

### بازی چطوری امتیاز می‌ده؟

۱. خط‌های ۱ تا ۳ سؤال و جوابا رو از فایل می‌خونن و توی ⁦`quiz`⁩ می‌ذارن. هر سؤال یه کلیده و جوابش به شکل متن ذخیره شده.

۲. خط ۴ فقط اول بازی امتیاز رو صفر می‌کنه. اگه این خط رو ببری توی حلقه، با هر سؤال امتیاز قبلیت می‌پره.

۳. توی خط‌های ۵ و ۶، هر بار یه سؤال می‌ره توی ⁦`q`⁩. با علامت جمع، ⁦`" = "`⁩ رو به آخر سؤال می‌چسبونیم. بعد ⁦`input`⁩ منتظر می‌مونه تا جواب بدی. جوابت به شکل متن توی ⁦`a`⁩ می‌ره.

۴. توی خط‌های ۷ و ۸، دوتا مساوی جوابت رو با ⁦`quiz[q]`⁩، یعنی جواب ذخیره‌شده‌ی همون سؤال، مقایسه می‌کنه. چهار فاصله‌ی بیشتر یعنی ⁦`score += 1`⁩ فقط وقتی اجرا می‌شه که جوابا یکی باشن.

۵. خط ۹ از اول خط شروع می‌شه، پس بیرون حلقه‌ست. برای همین فقط آخر بازی امتیازت رو می‌بینی.

**نوبت توئه** — خط ۸ رو طوری تغییر بده که هر جواب درست دو امتیاز داشته باشه. حالا توی هر دست چند امتیاز می‌گیری؟ اول خودت امتحان کن، بعد با ⁦`exercise.py`⁩ مقایسه کن. برای اجرای جواب توی ترمینال بنویس ⁦`python3 exercise.py`⁩.

**بازی با ۲۰ سؤال** — فایل ⁦`extra.json`⁩ روز ۵۸ رو توی همین پوشه کپی کن. توی خط ۲ برنامه، اسم فایل رو به ⁦`"extra.json"`⁩ تغییر بده و دوباره بازی کن. حواست به حروف بزرگ و کوچیک انگلیسی باشه.

فردا کاری می‌کنیم بازی رکوردتو یادش بمونه.

</div>
