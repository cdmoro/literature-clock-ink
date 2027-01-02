# إعداد البيئة

[Literature Clock Ink · GitHub](https://github.com/cdmoro/literature-clock-ink)

ثبّت Python 3.9 أو أحدث. أنشئ بيئة افتراضية وثبّت المتطلبات باستخدام pip. في Windows استخدم `python` بدلًا من `python3`.

افتح الطرفية في مجلد المشروع الذي يحتوي على clock.py.

Windows · PowerShell

```powershell
python -m venv .venv
./.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
```

macOS / Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

[توليد الصور](/ar-AE/guide/generate)
