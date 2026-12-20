# Day 50: data from the internet with `requests` (how long is your Yalda night?)

- `main.py`: the code from the video: asks a weather site for your city's sunset and sunrise
- `exercise.py`: the answer to today's exercise (try it yourself first!)
- `bonus.py`: today's secret (comment «دورهمی» under the Instagram video): a Yalda card for your family group (night length, sunrise, moon, temperature)

`requests` is a package: install it once with `pip install requests` (Day 47). It needs the internet.

## Run it

```bash
pip install requests
python main.py
```

(On Mac use `pip3` and `python3`.)

It prints two times, for example `16:53:56 07:09:42`: sunset (16:53 = 4:53 pm) and sunrise (07:09 am).

## What it means

- `import requests`: bring the `requests` tool box (Day 37: `import`).
- `city = "Tehran"`: a variable (Day 3) with the city name, in English.
- `link = "https://wttr.in/" + city`: the address of a weather site (wttr.in) + the city. `+` glues two texts (Day 6).
- `ask = "?format=%s %S"`: our question to the site. `%s` = when is sunset? `%S` (capital) = when is sunrise?
- `r = requests.get(link + ask)`: `get` asks the site and brings the answer back. `r` = the box with the answer.
- `print(r.text)`: `r.text` = the text of the answer.
- How long is the night? From sunset to midnight + from midnight to sunrise. Tehran: 16:53 → 24:00 = 7:07, then 7:09 → 14:16. Tabriz (change ONE word: `"Tabriz"`): 17:07 → 07:36 = 14:29. **13 minutes** longer!
- The same code with `Ardabil` and `Chabahar`: 14:31 and 13:27, more than one hour apart.

## Exercise

Put your own city in the link (in English, like `Shiraz`). How long is your Yalda night? Write it in the comments!

---

<div dir="rtl">

# روز 50: داده از اینترنت با ⁦`requests`⁩ (شب یلدای تو چند ساعته؟)

- ⁦`main.py`⁩: کد ویدیو: از یه سایت هواشناسی می‌پرسه غروب و طلوعِ شهرت کِیه
- ⁦`exercise.py`⁩: جواب تمرین امروز (اول خودت امتحان کن!)
- ⁦`bonus.py`⁩: رازِ امروز (زیر ویدیوی اینستاگرام «دورهمی» رو کامنت کن): کارت شب یلدا برای گروه فامیل (طول شب، طلوع، ماه، دما)

⁦`requests`⁩ یه پکیجه: یه بار با ⁦`pip install requests`⁩ نصبش کن (روز 47). اینترنت لازم داره.

## اجرا

</div>

```bash
pip install requests
python main.py
```

<div dir="rtl">

(در مک به‌جای ⁦`pip`⁩ و ⁦`python`⁩ بنویس ⁦`pip3`⁩ و ⁦`python3`⁩.)

دو تا ساعت چاپ می‌کنه؛ مثلاً ⁦`16:53:56 07:09:42`⁩: غروب (16:53 = 4:53 عصر) و طلوع (7:09 صبح).

## یعنی چی؟

- ⁦`import requests`⁩: جعبه‌ابزار ⁦`requests`⁩ رو بیار (روز 37).
- ⁦`city = "Tehran"`⁩: یه متغیر (روز 3) با اسم شهر، به انگلیسی.
- ⁦`link = "https://wttr.in/" + city`⁩: آدرس یه سایت هواشناسی (wttr.in) + اسم شهر. ⁦`+`⁩ دو تا متن رو به هم می‌چسبونه (روز 6).
- ⁦`ask = "?format=%s %S"`⁩: سؤالِ ما از سایت. ⁦`%s`⁩ = غروب کِیه؟ ⁦`%S`⁩ (حرف بزرگ) = طلوع کِیه؟
- ⁦`r = requests.get(link + ask)`⁩: ⁦`get`⁩ از سایت می‌پرسه و جواب رو میاره. ⁦`r`⁩ = جعبه‌ی جواب.
- ⁦`print(r.text)`⁩: ⁦`r.text`⁩ = متنِ جواب.
- شب چند ساعته؟ از غروب تا نیمه‌شب + از نیمه‌شب تا طلوع. تهران: 16:53 تا 24:00 = 7:07، بعد 7:09 ← 14:16. تبریز (فقط یه کلمه عوض کن: ⁦`"Tabriz"`⁩): 17:07 تا 07:36 = 14:29. **13 دقیقه** بلندتر!
- همین کد با ⁦`Ardabil`⁩ و ⁦`Chabahar`⁩: 14:31 و 13:27؛ بیشتر از یه ساعت فرق.

## تمرین

اسم شهر خودت رو (به انگلیسی، مثل ⁦`Shiraz`⁩) توی لینک بذار. شب یلدای شهرت چند ساعته؟ توی کامنت‌ها بنویس!

</div>
