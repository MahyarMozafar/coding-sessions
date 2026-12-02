# Day 35: Default values and scope

- `main.py`: the code from the video
- `exercise.py`: the answer to today's exercise (try it yourself first!)

## Run it

```bash
python main.py
```

(On Mac use `python3` instead of `python`.)

You should see:

```text
Yek Chai
Yek Ghahve
```

## What it means

- `def order(drink="Chai"):` gives the input `drink` a **default value**: if you call `order()` with nothing, `drink` is `"Chai"`.
- `order("Ghahve")` gives your own value, so it takes the default's place: `Yek Ghahve`.
- **Scope:** a box made inside a function (here `secret`) lives only inside it, like a closed room. `print(secret)` outside the function gives `NameError: name 'secret' is not defined`.
- To get a value out of a function, `return` it (Day 34). That is today's exercise. The secret itself is not on the board in the video; `bonus.py` is a small cafe menu with two defaults.

## Exercise

Make the cafe's secret come out of the function (hint: `return`, Day 34). Write your answer in the comments!

---

<div dir="rtl">

# روز 35: مقدار پیش‌فرض و محدوده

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

- ⁦`def order(drink="Chai"):`⁩ به ورودی ⁦`drink`⁩ یه **مقدار پیش‌فرض** می‌ده: اگه ⁦`order()`⁩ رو خالی صدا بزنی، ⁦`drink`⁩ می‌شه ⁦`"Chai"`⁩.
- ⁦`order("Ghahve")`⁩ مقدار خودت رو می‌ده و جای پیش‌فرض رو می‌گیره: ⁦`Yek Ghahve`⁩.
- **محدوده (scope):** جعبه‌ای که توی تابع ساخته می‌شه (اینجا ⁦`secret`⁩) فقط همون‌جا زنده‌ست؛ مثل یه اتاق دربسته. ⁦`print(secret)`⁩ بیرون از تابع خطای ⁦`NameError`⁩ می‌ده.
- برای بیرون آوردن یه مقدار از تابع، ⁦`return`⁩ش کن (روز 34): تمرین امروز همینه. ⁦`bonus.py`⁩ یه منوی کوچیک کافه‌ست با دو تا پیش‌فرض.

## تمرین

کاری کن راز کافه بیاد بیرون!

</div>
