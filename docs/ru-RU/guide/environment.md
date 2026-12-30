# Подготовить среду

[Literature Clock Ink · GitHub](https://github.com/cdmoro/literature-clock-ink)

Установите Python 3.9 или новее. Создайте виртуальную среду и установите зависимости через pip. В Windows используйте `python` вместо `python3`.

Откройте терминал в папке проекта с clock.py.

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

[Создать изображения](/ru-RU/guide/generate)
