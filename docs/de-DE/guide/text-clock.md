# Textuhr für KOReader

Gestalte eine Textuhr und lade sie für KOReader herunter. Python ist nicht nötig.

Wähle im [Uhrdesigner](/de-DE/design-your-clock) „Text für KOReader“, richte die Uhr ein und lade sie herunter. Du kannst die Uhr, das Plugin oder beides mit Installationsanleitung herunterladen. Das gemeinsame ZIP enthält `LiteratureClock/` und `koreader/plugins/`.

Die Textuhr speichert Zitate in JSON-Dateien, die KOReader darstellt. Bei mehreren Sprachen wählt KOReader jede Minute zufällig eine Sprache aus. In den Uhrsteuerungen kannst du eine Sprache festlegen. Eine oder mehrere Sprachen sind möglich.

## Installation

Kopiere `LiteratureClock/` in den Kindle-Speicher und `literatureclock.koplugin/` nach `koreader/plugins/`. Starte KOReader neu und öffne Literature Clock. Um eine vorhandene Uhr zu behalten, lege den neuen Katalog unter `LiteratureClock/name/` ab.

Aktiviere **Clock on sleep screen** im KOReader-Hauptmenü, um die ausgewählte Uhr auf dem Ruhebildschirm anzuzeigen. Das Plugin zeichnet die Uhr beim Einschlafen; das Bild bleibt bis zum nächsten Aufwachen und Einschlafen stehen. Zunächst wird die erste installierte Uhr verwendet. Öffnest du eine andere, wird sie ausgewählt.

Veröffentlichte Textpakete enthalten `LiteratureClock/`. Lade zusätzlich das separate KOReader-Plugin herunter.
