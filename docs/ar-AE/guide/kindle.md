# Kindle

## ساعة نصية لـ KOReader

صمّم ساعة نصية ونزّلها لاستخدامها في KOReader. لا تحتاج إلى Python.

[ساعة نصية لـ KOReader](/en/guide/text-clock)

<details>
<summary>خيارات CLI المتقدمة · Kindle</summary>

## قبل البدء

تحتاج إلى Kindle يعمل عليه KOReader وكابل USB للبيانات وحاسوب. اشحن Kindle وانسخ ملفاتك احتياطيًا.

## الخطوة 1 · الحصول على الصور

[خيارات CLI المتقدمة](/ar-AE/guide/cli) · [تنزيل الساعات](/ar-AE/guide/releases)

::: info
إذا كانت الإضافة محدثة بالفعل فلا تنسخها مجددًا إلا عند تحديثها. لتثبيت ساعة أو تغييرها، انسخ صورها وإعداداتها.
:::

## الخطوة 2 · انسخ إلى Kindle

صِل Kindle عبر USB. افتح مجلد ZIP بعد فك الضغط أو مجلد ناتج التوليد. ستجد المجلدين المطلوب نسخهما هناك.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    ar-AE/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

انسخ literatureclock.koplugin إلى koreader/plugins/ على Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

## الخطوة 3 · فتح KOReader

أخرج Kindle من الحاسوب بأمان. افتح KOReader من الشاشة الرئيسية لـ Kindle. إذا كنت تستخدم KUAL فاختر KOReader منه. إذا كان مفتوحًا أثناء النسخ فأغلقه وافتحه مجددًا لاكتشاف الملحق.

## الخطوة 4 · فتح Literature Clock

في قائمة KOReader المس Literature Clock. تعرض الساعة الصورة الموافقة لوقت Kindle الحالي. المس الشاشة للإيقاف المؤقت أو الاستئناف أو الخروج.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="قائمة KOReader بالاسم السابق." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>قائمة KOReader بالاسم السابق.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="جهاز Kindle Paperwhite 1 يعرض Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>جهاز Kindle Paperwhite 1 يعرض Literature Clock.</figcaption>
</figure>

تم. تعمل الساعة دون اتصال بالحاسوب. انتظر بضع دقائق وتحقق من تقدم الوقت.

<details>
<summary>التحقق وحل المشكلات</summary>

تحقق من LiteratureClock/player.conf والصور في جذر Kindle والملحق في plugins الخاصة بـ KOReader. أعد تشغيل KOReader. إذا كان الوقت خاطئًا فتحقق من وقت الجهاز في إعدادات Kindle. إذا تجمدت الصورة فتحقق من السكون.

</details>

[الدليل المرجعي · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)

</details>
