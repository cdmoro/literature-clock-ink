# Kindle

## قبل البدء

تحتاج إلى Kindle مثبت عليه KOReader ويعمل، وكابل USB للبيانات وحاسوب مع المشروع. اشحن الجهاز واحفظ نسخة من ملفاتك.

## الخطوة 1 · اختر الصور

[البدء](/ar-AE/guide/start)

جهّز Python والاعتماديات باتباع الخطوات الأولى. اختر ملف طرازك. لـ Paperwhite 2 أو 3 استبدل paperwhite-1 بـ paperwhite-2 أو paperwhite-3. ينشئ التوليد الكامل 1440 صورة لكل لغة. تحقق من المساحة الحرة.

دقات شائعة

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[تصميم الساعة](/ar-AE/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales ar-AE
```

[معاينة بايثون](/ar-AE/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales ar-AE --out LiteraryClock
```

## الخطوة 2 · انسخ إلى Kindle

صل Kindle عبر USB وافتح وحدة التخزين.

انسخ LiteraryClock إلى جذر Kindle. يجب أن يكون الملف في /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    ar-AE/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## التحكم باللمس عبر KOReader

انسخ literaryclock.koplugin مباشرة إلى مجلد plugins في KOReader. أخرج Kindle وأعد تشغيل KOReader. اختر Literature Clock من القائمة. المس الشاشة للإيقاف المؤقت أو الاستئناف أو الخروج. يستطيع KUAL فتح KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="قائمة KOReader بالاسم السابق." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>قائمة KOReader بالاسم السابق.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## الاستخدام اليومي

افتح Literature Clock من قائمة KOReader. يختار الملحق الصورة حسب ساعة Kindle ويحدثها كل دقيقة أثناء النشاط. المس الشاشة للإيقاف المؤقت أو الاستئناف أو الخروج. لا يلزم اتصال الحاسوب. قد يوقف السكون التحديثات. تحقق من تغير الدقيقة.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="جهاز Kindle Paperwhite 1 يعرض Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>جهاز Kindle Paperwhite 1 يعرض Literature Clock.</figcaption>
</figure>

## إبقاء Kindle مستيقظًا

في KOReader افتح الأدوات (🔧) → المزيد من الأدوات → Keep alive. المس Stay alive ليبقى Kindle مستيقظًا بعد إغلاق الرسالة. ثم افتح Literature Clock. لاستعادة السكون العادي افتح Keep alive واختر Close. يستهلك ذلك بطارية أكثر. إذا انتهى KOReader فجأة، افتح Keep alive واضغط Close. تحقق من تقدم الوقت دون لمس الشاشة.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="افتح More tools في تبويب الأدوات." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>افتح More tools في تبويب الأدوات.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive مفعّل في قائمة الأدوات." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive مفعّل في قائمة الأدوات.</figcaption>
</figure>

## تخصيص اللغات

أنشئ مجموعة أخرى باستخدام rotate لتبديل اللغات. احتفظ باسم LiteraryClock على Kindle.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## التحقق وحل المشكلات

تحقق من LiteraryClock/player.conf والصور في جذر Kindle والملحق في plugins الخاصة بـ KOReader. أعد تشغيل KOReader. إذا كان الوقت خاطئًا فتحقق من وقت الجهاز في إعدادات Kindle. إذا تجمدت الصورة فتحقق من السكون.

[الدليل المرجعي · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
