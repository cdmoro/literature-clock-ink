# E-reader

Aby zainstalować Literature Clock na czytniku, zegar korzysta z wtyczki KOReader. Potrzebujesz urządzenia z zainstalowanym i działającym KOReader, na przykład Kindle, Kobo lub PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Zegar tekstowy dla KOReader

Zaprojektuj zegar tekstowy i pobierz go dla KOReader. Python nie jest potrzebny.

[Zegar tekstowy dla KOReader](/en/guide/text-clock)

## Przykład instalacji na Kindle

Ten przykład przetestowano na Kindle. Wtyczka używa /mnt/us/LiteratureClock. Ścieżka i uśpienie wymagają dostosowania i sprawdzenia na Kobo i PocketBook.

[Kindle](/pl-PL/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>Zaawansowane CLI</summary>

## Instalowanie kilku zegarów

Jedna wtyczka pozwala wybierać różne zegary w KOReader. Każdy ma własne obrazy i konfigurację.

1. Wygeneruj każdy zegar z innym --clock-name. Możesz użyć tego samego folderu wyjściowego.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Skopiuj LiteratureClock na Kindle i połącz zawartość z istniejącym folderem. Zegary są już w LiteratureClock/clocks.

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

3. KOReader zamienia łączniki i podkreślenia w nazwie folderu na spacje. english_dark będzie wyświetlane jako english dark.

4. Otwórz KOReader → Literature Clock i wybierz zegar. Poprawny player.conf bezpośrednio w LiteratureClock pojawi się też jako zegar domyślny.


</details>
