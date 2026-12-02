# Day 38: 🛠 Number guessing game

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

It asks you questions in the terminal (or shows random / today's results): type your answer and press Enter.

## What it means

- A full game in 12 lines, from things you already know: `random.randint` (Day 37) picks the secret `s`, `input` + `int` read your guess `g`, `if / elif` say `Bishtar!` (higher) or `Kamtar!` (lower).
- `while g != s:` asks again and again until your guess is right; `g = 0` before the loop gives `g` a first value, so the loop can start.
- `n = n + 1` counts your guesses; at the end `print("Afarin!", n, "hads")` says how many you needed.
- There is a trick that always wins in 7 guesses or fewer: that is today's secret (comment «ترفند» under the Instagram video).

## Exercise

Make the player lose after 10 wrong guesses (hint: `n` and `break`). Write your answer in the comments!

---

<div dir="rtl">

# روز 38: 🛠 بازی حدس عدد

- ⁦`main.py`⁩: کد داخل ویدیو
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحانش کن!)

## اجرا

</div>

```bash
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`python`⁩ بنویس ⁦`python3`⁩.)

## یعنی چی؟

- یه بازی کامل با 12 خط، از چیزهایی که بلدی: ⁦`random.randint`⁩ (روز 37) عدد مخفی ⁦`s`⁩ رو انتخاب می‌کنه، ⁦`input`⁩ و ⁦`int`⁩ حدست ⁦`g`⁩ رو می‌گیرن، و ⁦`if / elif`⁩ می‌گن ⁦`Bishtar!`⁩ یا ⁦`Kamtar!`⁩.
- ⁦`while g != s:`⁩ تا وقتی درست نزدی، دوباره می‌پرسه؛ ⁦`g = 0`⁩ قبل از حلقه به ⁦`g`⁩ یه مقدار اول می‌ده تا حلقه بتونه شروع بشه.
- ⁦`n = n + 1`⁩ حدس‌هات رو می‌شمره؛ آخرش ⁦`print("Afarin!", n, "hads")`⁩ می‌گه چند تا حدس زدی.
- یه ترفند هست که همیشه با 7 حدس یا کمتر می‌بری: این رازِ امروزه (زیر ویدیوی اینستاگرام «ترفند» رو کامنت کن).

## تمرین

کاری کن بعد از 10 حدسِ اشتباه، ببازی!

</div>
