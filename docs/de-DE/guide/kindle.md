# Kindle

## Vorbereitung

Du brauchst einen Kindle mit funktionierendem KOReader, ein USB-Datenkabel und einen Computer mit dem Projekt. Lade den Kindle auf und sichere persönliche Dateien.

## Schritt 1 · Bilder wählen

[Erste Schritte](/de-DE/guide/start)

Bereite Python und die Abhängigkeiten wie unter Erste Schritte vor. Wähle das Geräteprofil. Ersetze für Paperwhite 2 oder 3 paperwhite-1 durch paperwhite-2 oder paperwhite-3. Die vollständige Erzeugung erstellt 1.440 Bilder pro Sprache. Prüfe den freien Speicher.

Häufige Auflösungen

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Uhr gestalten](/de-DE/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales de-DE
```

[Python-Vorschau](/de-DE/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales de-DE --out LiteraryClock
```

## Schritt 2 · Auf Kindle kopieren

Verbinde den Kindle per USB und öffne seinen Speicher.

Kopiere LiteraryClock ins Stammverzeichnis des Kindle. Die Datei muss unter /mnt/us/LiteraryClock/player.conf liegen.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    de-DE/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Touch-Steuerung mit KOReader

Kopiere literaryclock.koplugin direkt in den plugins-Ordner von KOReader. Wirf den Kindle aus und starte KOReader neu. Wähle Literature Clock im Menü. Tippe zum Pausieren, Fortsetzen oder Beenden auf den Bildschirm. KUAL kann KOReader öffnen.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="KOReader-Menü mit dem früheren Namen." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>KOReader-Menü mit dem früheren Namen.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Tägliche Nutzung

Öffne Literature Clock im KOReader-Menü. Das Plugin wählt das Bild nach der Kindle-Uhr und aktualisiert es im aktiven Zustand jede Minute. Tippe zum Pausieren, Fortsetzen oder Beenden. Der Computer kann getrennt bleiben. Ruhezustand kann Updates unterbrechen. Prüfe später, ob die Minute wechselt.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 mit Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 mit Literature Clock.</figcaption>
</figure>

## Kindle wach halten

Öffne in KOReader Werkzeuge (🔧) → Weitere Werkzeuge → Keep alive. Tippe im Dialog auf Stay alive, damit der Kindle nach dem Schließen wach bleibt. Öffne dann Literature Clock. Für den normalen Ruhezustand öffne Keep alive und wähle Close. Dies verbraucht mehr Akku. Falls KOReader unerwartet endet, öffne Keep alive und tippe auf Close. Prüfe, ob die Zeit ohne Berührung weiterläuft.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Öffne More tools im Werkzeugmenü." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Öffne More tools im Werkzeugmenü.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive ist im Werkzeugmenü aktiviert." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive ist im Werkzeugmenü aktiviert.</figcaption>
</figure>

## Sprachen anpassen

Erzeuge mit rotate eine weitere Sammlung für wechselnde Sprachen. Der Ordner auf dem Kindle muss LiteraryClock heißen.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Prüfen und Fehler beheben

Prüfe LiteraryClock/player.conf und die Bilder im Kindle-Stammverzeichnis sowie das Plugin in KOReader plugins. Starte KOReader neu. Prüfe bei falscher Zeit die Gerätezeit in den Kindle-Einstellungen. Prüfe bei einem eingefrorenen Bild den Ruhezustand.

[Referenzanleitung · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
