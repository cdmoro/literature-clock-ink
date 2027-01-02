# توليد الصور

## التوليد بالتصميم الأساسي

لتوليد الصور بالتصميم الافتراضي، نفّذ هذا الأمر في مجلد المشروع. ينشئ صورة لكل دقيقة باللغة المحددة داخل images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales ar-AE
```

## خيارات CLI المتقدمة

يشرح هذا الدليل المتقدم إنشاء ساعات صور من الطرفية. للاستخدام المعتاد، صمّم ساعة نصية ونزّلها عبر الويب.

[CLI](/ar-AE/guide/cli)

<a id="interactive-preview"></a>

## معاينة تفاعلية محلية

بالإضافة إلى عينة التوليد السريعة، يفتح `python3 clock.py preview` خادمًا محليًا تفاعليًا لتجربة الإعدادات ورؤية PNG الفعلي.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
