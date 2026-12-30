# Prepari la medion

[Literature Clock Ink · GitHub](https://github.com/cdmoro/literature-clock-ink)

Instalu Python 3.9 aŭ pli novan. Kreu virtualan medion kaj instalu la dependecojn per pip. En Windows uzu `python` anstataŭ `python3`.

Malfermu terminalon en la projekta dosierujo kun clock.py.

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

[Generi bildojn](/eo/guide/generate)
