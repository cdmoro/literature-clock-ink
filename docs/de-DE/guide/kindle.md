# Kindle

## Textuhr für KOReader

Gestalte eine Textuhr und lade sie für KOReader herunter. Python ist nicht nötig.

[Textuhr für KOReader](/en/guide/text-clock)

<details>
<summary>Erweiterte CLI · Kindle</summary>

## Vorbereitung

Du brauchst einen Kindle mit funktionierendem KOReader, ein USB-Datenkabel und einen Computer. Lade den Kindle und sichere deine Dateien.

## Schritt 1 · Bilder beschaffen

[Erweiterte CLI](/de-DE/guide/cli) · [Uhren herunterladen](/de-DE/guide/releases)

::: info
Ist das Plugin bereits aktuell installiert, musst du es nur bei einem Update erneut kopieren. Zum Installieren oder Ändern einer Uhr kopiere ihre Bilder und Einstellungen.
:::

## Schritt 2 · Auf Kindle kopieren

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

## Schritt 3 · KOReader öffnen

Wirf den Kindle am Computer aus. Öffne KOReader vom Kindle-Startbildschirm. Mit KUAL kannst du KOReader dort auswählen. War es beim Kopieren schon geöffnet, schließe und öffne es erneut.

## Schritt 4 · Literature Clock öffnen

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

</details>
