# Umgebung einrichten

[Literature Clock Ink · GitHub](https://github.com/cdmoro/literature-clock-ink)

Installiere Python 3.9 oder neuer. Erstelle eine virtuelle Umgebung und installiere die Abhängigkeiten mit pip. Verwende unter Windows `python` statt `python3`.

Öffne ein Terminal im Projektordner mit clock.py.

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

[Bilder erzeugen](/de-DE/guide/generate)
