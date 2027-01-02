# Bilder erzeugen

## Mit dem Basisdesign erzeugen

Führe diesen Befehl im Projektordner aus, um Bilder mit dem Standarddesign zu erzeugen. Für die gewählte Sprache entsteht pro Minute ein Bild in images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales de-DE
```

## Erweiterte CLI-Optionen

Diese erweiterte Anleitung erklärt die Erzeugung von Bilduhren im Terminal. Für den üblichen Gebrauch kannst du eine Textuhr im Web gestalten und herunterladen.

[CLI](/de-DE/guide/cli)

<a id="interactive-preview"></a>

## Interaktive lokale Vorschau

Zusätzlich zur schnellen Stichprobe bei `generate` öffnet `python3 clock.py preview` eine interaktive lokale Vorschau zum Ausprobieren der Einstellungen und Anzeigen des echten PNG.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
