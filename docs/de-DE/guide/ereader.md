# E-reader

Für die Installation von Literature Clock auf einem E-Reader verwendet die Uhr ein KOReader-Plugin. Du benötigst ein Gerät mit installiertem und funktionierendem KOReader, etwa Kindle, Kobo oder PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Textuhr für KOReader

Gestalte eine Textuhr und lade sie für KOReader herunter. Python ist nicht nötig.

[Textuhr für KOReader](/en/guide/text-clock)

## Installationsbeispiel für Kindle

Dieses Beispiel wurde auf einem Kindle getestet. Das Plugin verwendet /mnt/us/LiteratureClock. Pfad und Ruheverhalten müssen für Kobo und PocketBook noch angepasst und geprüft werden.

[Kindle](/de-DE/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>Erweiterte CLI</summary>

## Mehrere Uhren installieren

Ein Plugin erlaubt die Auswahl verschiedener Uhren in KOReader. Jede Uhr hat eigene Bilder und Einstellungen.

1. Erzeuge jede Uhr mit einem anderen --clock-name. Der Ausgabeordner kann derselbe sein.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Kopiere LiteratureClock auf den Kindle und füge den Inhalt mit dem vorhandenen Ordner zusammen. Die Uhren liegen bereits unter LiteratureClock/clocks.

```text
LiteratureClock/
  clocks/
    espanol-clasico/
      player.conf
      es-ES/
        0000.png
        ...
    english_dark/
      player.conf
      en-US/
        0000.png
        ...
```

3. KOReader ersetzt Bindestriche und Unterstriche im Ordnernamen durch Leerzeichen. Aus english_dark wird english dark.

4. Öffne KOReader → Literature Clock und wähle eine Uhr. Eine gültige player.conf direkt in LiteratureClock erscheint ebenfalls als Standarduhr.


</details>
