# Préparer l’environnement

[Literature Clock Ink · GitHub](https://github.com/cdmoro/literature-clock-ink)

Installez Python 3.9 ou ultérieur. Créez un environnement virtuel et installez les dépendances avec pip. Sous Windows, utilisez `python` à la place de `python3`.

Ouvrez un terminal dans le dossier du projet contenant clock.py.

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

[Générer les images](/fr-FR/guide/generate)
