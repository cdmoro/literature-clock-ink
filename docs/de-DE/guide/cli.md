# Kommandozeilenoptionen

Diese Seite erklärt die Optionen von clock.py. Optionsnamen und Werte bleiben für das Terminal unverändert.

```sh
python3 clock.py generate --locales de-DE
```

## Bildschirm und Layout

`--device` wählt ein Geräteprofil (Profile zeigt `devices`). `--layout vertical|horizontal` legt die Ausrichtung fest; `--width` und `--height` setzen eigene Maße. `--body-align auto|left|center|right` richtet das Zitat aus, `--font-weight regular|bold` legt die Stärke fest. `--header` bestimmt den Kopfzeileninhalt; `--header-text` setzt eigenen Text mit `{{time}}`, `{{locale}}` und `{{language}}`; `--header-align` legt die Ausrichtung fest. `--attribution` und `--attribution-align` steuern Titel und Autor.

## Schriften

Nutze `--font serif|sans|monospace`, `--google-font` mit einem Google-Fonts-Familiennamen oder `--local-font` mit einem lokalen TTF-/OTF-Pfad. Die beiden benutzerdefinierten Optionen schließen sich aus. Google Fonts benötigen beim ersten Download eine Internetverbindung.

## Hintergrund, Rahmen und Farben

`--background-style` wählt einen integrierten Stil (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` verwendet ein lokales PNG-, JPEG- oder WebP-Bild (bis 10 MB und 25 Megapixel). `--border` wählt den Rahmen. `--theme light|dark` und `--display mono|color` legen die Palette fest; `--text-color`, `--highlight-color` und `--background-color` setzen eigene Farben.

## Sprachen und Erzeugung

`--locales` akzeptiert einen oder mehrere Sprachcodes oder `all`; `--mode single|fixed|rotate` wählt eine feste Sprache oder den Wechsel zwischen Sprachen. `--out` legt den Ausgabeordner und `--clock-name` den Uhrennamen fest. `--overwrite` ersetzt vorhandene Bilder. `--no-review` überspringt die Bildprüfung. `--include-unsafe` und `--config` stehen vor dem Unterbefehl.

Wenn `--locales` fehlt und die Projektdatei auf automatische Auswahl eingestellt ist, wird die Systemsprache verwendet, sofern sie unterstützt wird; andernfalls britisches Englisch (`en-GB`).

`--footer-style` ist eine ältere Kompatibilitätsoption für frühere Designs.

## Weitere Befehle

`sample` erstellt ein einzelnes Bild; `preview` öffnet die interaktive Vorschau (`--port` ändert den Port). `export` exportiert den Katalog, `frame` gibt einen Bildpfad aus, `devices` und `languages` listen Profile und Sprachen auf, und `validate` zeigt die Einstellungen.

Unterbefehle: `sample` akzeptiert `--out` und `--time`; `preview` akzeptiert `--port`; `export` akzeptiert `--out`; `frame` benötigt `--time` und akzeptiert `--dir`.

```sh
python3 clock.py generate --locales de-DE
```
