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

## Installationsbeispiel für Kindle

Dieses Beispiel wurde auf einem Kindle getestet. Das Plugin verwendet /mnt/us/LiteratureClock. Pfad und Ruheverhalten müssen für Kobo und PocketBook noch angepasst und geprüft werden.

### Vorbereitung

Du brauchst einen Kindle mit funktionierendem KOReader, ein USB-Datenkabel und einen Computer. Lade den Kindle und sichere deine Dateien.

### Schritt 1 · Bilder beschaffen

Wähle Uhr gestalten für eine eigene Sammlung oder Bilder herunterladen für ein Basispaket. Sobald die Ordner LiteratureClock und literatureclock.koplugin vorliegen, fahre mit Schritt 2 fort.

- [Uhr gestalten](/de-DE/design-your-clock)
- [Bilder herunterladen](/de-DE/guide/releases)

::: info
Ist das Plugin bereits aktuell installiert, musst du es nur bei einem Update erneut kopieren. Zum Installieren oder Ändern einer Uhr kopiere ihre Bilder und Einstellungen.
:::

### Schritt 2 · Auf Kindle kopieren

Verbinde den Kindle per USB. Öffne den entpackten ZIP-Ordner oder den Ausgabeordner der Erzeugung. Dort liegen beide Ordner zum Kopieren.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    de-DE/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Kopiere literatureclock.koplugin nach koreader/plugins/ auf dem Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### Schritt 3 · KOReader öffnen

Wirf den Kindle am Computer aus. Öffne KOReader vom Kindle-Startbildschirm. Mit KUAL kannst du KOReader dort auswählen. War es beim Kopieren schon geöffnet, schließe und öffne es erneut.

### Schritt 4 · Kindle wach halten

Öffne in KOReader Werkzeuge (🔧) → Weitere Werkzeuge → Keep alive. Tippe im Dialog auf Stay alive, damit der Kindle nach dem Schließen wach bleibt. Für den normalen Ruhezustand öffne Keep alive und wähle Close. Dies verbraucht mehr Akku. Falls KOReader unerwartet endet, öffne Keep alive und tippe auf Close. Prüfe, ob die Zeit ohne Berührung weiterläuft.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Öffne More tools im Werkzeugmenü." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Öffne More tools im Werkzeugmenü.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive ist im Werkzeugmenü aktiviert." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive ist im Werkzeugmenü aktiviert.</figcaption>
</figure>

### Schritt 5 · Literature Clock öffnen

Tippe im KOReader-Menü auf Literature Clock. Die Uhr zeigt das Bild zur aktuellen Kindle-Zeit. Tippe auf den Bildschirm, um zu pausieren, fortzusetzen oder zu beenden.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="KOReader-Menü mit dem früheren Namen." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>KOReader-Menü mit dem früheren Namen.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 mit Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 mit Literature Clock.</figcaption>
</figure>

Fertig. Die Uhr läuft ohne Computerverbindung. Warte einige Minuten und prüfe, ob die Zeit weiterläuft.

<details>
<summary>Prüfen und Fehler beheben</summary>

Prüfe LiteratureClock/player.conf und die Bilder im Kindle-Stammverzeichnis sowie das Plugin in KOReader plugins. Starte KOReader neu. Prüfe bei falscher Zeit die Gerätezeit in den Kindle-Einstellungen. Prüfe bei einem eingefrorenen Bild den Ruhezustand.

</details>

[Referenzanleitung · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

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

