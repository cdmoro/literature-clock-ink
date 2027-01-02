# E-reader

لتثبيت Literature Clock على قارئ إلكتروني، تستخدم الساعة إضافة KOReader. تحتاج إلى جهاز يعمل عليه KOReader، مثل Kindle أو Kobo أو PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## ساعة نصية لـ KOReader

صمّم ساعة نصية ونزّلها لاستخدامها في KOReader. لا تحتاج إلى Python.

[ساعة نصية لـ KOReader](/en/guide/text-clock)

## مثال التثبيت على Kindle

تم اختبار هذا المثال على Kindle. تستخدم الإضافة المسار /mnt/us/LiteratureClock. لا يزال المسار وسلوك السكون بحاجة إلى التكييف والتحقق على Kobo وPocketBook.

[Kindle](/ar-AE/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>خيارات CLI المتقدمة</summary>

## تثبيت ساعات متعددة

تتيح إضافة واحدة اختيار ساعات مختلفة في KOReader. لكل ساعة صورها وإعداداتها.

1. ولّد كل ساعة باستخدام --clock-name مختلف. يمكن استخدام مجلد إخراج واحد للجميع.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. انسخ LiteratureClock إلى Kindle وادمج المحتويات مع المجلد الموجود. الساعات موجودة بالفعل في LiteratureClock/clocks.

```text
LiteratureClock/
  clocks/
    espanol-clasico/
      player.conf
      es-ES/
        0000.png
        ...
    english_dark/
      player.conf
      en-US/
        0000.png
        ...
```

3. يستبدل KOReader الشرطات والشرطات السفلية في اسم المجلد بمسافات. يظهر english_dark باسم english dark.

4. افتح KOReader → Literature Clock واختر ساعة. يظهر أيضًا player.conf الصالح مباشرة في LiteratureClock كساعة افتراضية.


</details>
