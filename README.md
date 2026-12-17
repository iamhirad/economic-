# جزوه مبانی اقتصاد: اقتصاد خرد

جزوه کامل فارسی بخش اول درس **مبانی اقتصاد** (اقتصاد خرد، ۷۹ اسلاید)، بر پایه اسلایدهای درس دکتر علی ابراهیم‌نژاد (دانشگاه صنعتی شریف). جزوه دانشجویی و غیررسمی است.

- **نسخه PDF:** [`jozve-mabani-eghtesad.pdf`](jozve-mabani-eghtesad.pdf) (۱۱۵ صفحه، راست‌به‌چپ، با فهرست صفحه‌دار و بوکمارک)
- **نسخه وب:** https://iamhirad.github.io/economic-/ (با فهرست کناری، حالت تیره، و پاسخ‌های بازشونده)
- **خلاصه جزوه (۱۶ صفحه):** https://iamhirad.github.io/economic-/kholase/ ([PDF](kholase/kholase.pdf))
- **پاسخ تمرین سری اول:** https://iamhirad.github.io/economic-/ps01/ ([PDF](ps01/ps01-pasokh.pdf))
- **پاسخ تمرین سری دوم:** https://iamhirad.github.io/economic-/ps02/ ([PDF](ps02/ps02-pasokh.pdf))
- **پاسخ تمرین سری سوم:** https://iamhirad.github.io/economic-/ps03/ ([PDF](ps03/ps03-pasokh.pdf))
- **پاسخ کوییز اول:** https://iamhirad.github.io/economic-/quiz1/ ([PDF](quiz1/quiz1-pasokh.pdf)) · مرز امکانات تولید، بازیابی تقاضا و بیشینه‌سازی درآمد، بیمه درمان و یارانه با ظرفیت محدود
- **راهنمای مساحت‌های فصل ۵:** https://iamhirad.github.io/economic-/fasl5-masahat/ ([PDF](fasl5-masahat/fasl5-masahat.pdf)) · محاسبه مازاد مصرف‌کننده و تولیدکننده، سهم دولت و زیان رفاهی در همه سیاست‌های فصل ۵ و حالت‌های کاملاً بی‌کشش و کاملاً باکشش
- **جزوه اقتصاد کلان (بخش دوم درس):** https://iamhirad.github.io/economic-/kalan/ ([PDF](kalan/jozve-eghtesad-kalan.pdf))
- **پاسخ تمرین سری چهارم:** https://iamhirad.github.io/economic-/ps04/ ([PDF](ps04/ps04-pasokh.pdf))

## محتوا

| فصل | موضوع | اسلایدها |
|---|---|---|
| ۱ | مقدمه: کمیابی، ده اصل اقتصاد، سازوکارهای تخصیص، علیت و همبستگی، اقتصاد اثباتی و هنجاری | ۳ تا ۹ |
| ۲ | عرضه و تقاضا، برآورد تقاضا (طلا، هارلی‌دیویدسون، فدرال رزرو، L’eggs)، پنبه و گاز، تعادل | ۱۰ تا ۳۱ |
| ۳ | کشش قیمتی، درآمدی و متقاطع؛ کشش و درآمد کل؛ مثال کشاورزان و مواد مخدر | ۳۲ تا ۴۷ |
| ۴ | مازاد مصرف‌کننده و تولیدکننده، تبعیض قیمت، روش‌های قیمت‌گذاری، چوب ارزش، زیان رفاهی | ۴۸ تا ۶۲ |
| ۵ | سقف و کف قیمت، مالیات و بار آن، منحنی لافر، یارانه، سهمیه، تعرفه، پیامد خارجی، کالای عمومی، هزینه مبادله | ۶۳ تا ۷۹ |
| ۶ | فرمول‌نامه، اشتباه‌های رایج، مسائل جامع، مرور «چرا»ها، واژه‌نامه | همه |

هر فصل شامل توضیح کامل، کادرهای «چرا؟» و «چگونه؟»، مثال‌های حل‌شده (همه مثال‌های اسلایدها با عدد) و تمرین با حل تشریحی است. همه نمودارها از روی همان معادله‌های مثال‌ها رسم شده‌اند.

## نمایش به‌صورت صفحه وب (GitHub Pages)

سایت از شاخه پیش‌فرض همین مخزن منتشر می‌شود: `https://iamhirad.github.io/economic-/`. هر push به این شاخه، سایت را به‌روز می‌کند.

## ساختن دوباره

منبع جزوه در پوشه `src/` است (فصل‌ها در `src/chapters/`، نمودارها در `src/figs.py`).

```bash
cd src
npm install                 # KaTeX برای فرمول‌ها
pip install pypdf
python3 build.py --pdf      # index.html و PDF جزوه را می‌سازد (به Playwright/Chromium نیاز دارد)
python3 build_ps.py ps02    # صفحه و PDF پاسخ تمرین سری دوم (منبع: src/ps/ps02.html)
python3 build_ps.py ps03    # پاسخ تمرین سری سوم (منبع: src/ps/ps03.html)
python3 build_ps.py quiz1   # پاسخ کوییز اول (منبع: src/ps/quiz1.html)
python3 build_ps.py fasl5-masahat  # راهنمای مساحت‌های فصل ۵ (منبع: src/guides/fasl5-masahat.html)
python3 build_ps.py kalan   # جزوه اقتصاد کلان (منبع: src/guides/kalan.html)
python3 build_ps.py ps04    # پاسخ تمرین سری چهارم (منبع: src/ps/ps04.html)
python3 build_ps.py --no-pdf  # فقط صفحه‌های وب همه تمرین‌ها (بدون ساخت دوباره PDF)
python3 build_summary.py    # خلاصه جزوه (منبع: src/summary/summary.html)
```
