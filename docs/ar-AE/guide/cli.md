# خيارات سطر الأوامر

تشرح هذه الصفحة خيارات clock.py. أسماء الخيارات والقيم تبقى كما هي في الطرفية.

```sh
python3 clock.py generate --locales ar-AE
```

## الشاشة والتخطيط

يحدد `--device` ملف الجهاز (اعرض الملفات باستخدام `devices`). استخدم `--layout vertical|horizontal` للاتجاه، أو `--width` و`--height` لأبعاد مخصصة. يضبط `--body-align auto|left|center|right` محاذاة الاقتباس و`--font-weight regular|bold` سماكته. يختار `--header` محتوى الترويسة، و`--header-text` نصًا مخصصًا مع `{{time}}` و`{{locale}}` و`{{language}}`؛ ويضبط `--header-align` المحاذاة. يتحكم `--attribution` و`--attribution-align` في عرض العنوان والمؤلف.

## الخطوط

اختر `--font serif|sans|monospace` أو استخدم `--google-font` لاسم عائلة من Google Fonts أو `--local-font` لمسار ملف TTF/OTF. الخياران المخصصان متنافيان؛ يتطلب تنزيل Google Fonts اتصالًا بالإنترنت أول مرة.

## الخلفية والإطار والألوان

يختار `--background-style` نمطًا مدمجًا (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). استخدم `--background-photo` لصورة PNG أو JPEG أو WebP محلية (حتى 10 MB و25 ميغابكسل). يختار `--border` الإطار. يضبط `--theme light|dark` و`--display mono|color` اللوحة، ويمكن تخصيص الألوان عبر `--text-color` و`--highlight-color` و`--background-color`.

## اللغات والتوليد

يقبل `--locales` رمزًا أو أكثر أو `all`، و`--mode single|fixed|rotate` يختار لغة ثابتة أو التناوب. يحدد `--out` مجلد الإخراج و`--clock-name` اسم الساعة؛ ويتيح `--overwrite` استبدال الصور. يتجاوز `--no-review` مراجعة العينة. مرّر `--include-unsafe` و`--config` قبل الأمر الفرعي.

إذا لم تحدد `--locales` وكان ملف المشروع مضبوطًا على الاختيار التلقائي، فسيُستخدم إعداد لغة النظام إن كان مدعومًا، وإلا تُستخدم الإنجليزية البريطانية (`en-GB`).

`--footer-style` خيار قديم للتوافق مع التصاميم السابقة.

## أوامر أخرى

تولّد `sample` صورة واحدة؛ وتفتح `preview` المعاينة التفاعلية (`--port` يغير المنفذ). يصدّر `export` الكتالوج، ويطبع `frame` مسار صورة، بينما يعرض `devices` و`languages` القوائم و`validate` الإعدادات.

خيارات الأوامر الفرعية: `sample` يقبل `--out` و`--time`؛ و`preview` يقبل `--port`؛ و`export` يقبل `--out`؛ و`frame` يتطلب `--time` ويقبل `--dir`.

```sh
python3 clock.py generate --locales ar-AE
```
