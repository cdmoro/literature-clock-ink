# توليد الصور

## التوليد بالتصميم الأساسي

لتوليد الصور بالتصميم الافتراضي، نفّذ هذا الأمر في مجلد المشروع. ينشئ صورة لكل دقيقة باللغة المحددة داخل images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales ar-AE
```

## اختياري · تخصيص التصميم

[تصميم الساعة](/ar-AE/design-your-clock)

اختر تصميمًا في المعرض وانسخ الأمر. تُنشأ صورة لكل دقيقة ولكل لغة.

<a id="python-preview"></a>

## معاينة بايثون

تعرض معاينة Python صورة PNG باستخدام الخطوط المثبتة على جهازك. تحقق منها قبل توليد المجموعة كاملة.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
