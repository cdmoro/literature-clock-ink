# E-reader

To install Literature Clock on an e-reader, the clock uses a KOReader plugin. You need a device with KOReader installed and working, such as a Kindle, Kobo or PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Text clock for KOReader

Design and download a text clock for KOReader. No Python is needed.

[Text clock for KOReader](/en/guide/text-clock)

## Kindle installation example

This example was tested on a Kindle. The current plugin uses /mnt/us/LiteratureClock. The path and sleep behaviour still need adaptation and validation on Kobo and PocketBook.

[Kindle](/en-GB/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>Advanced CLI</summary>

## Install multiple clocks

One plugin lets you choose different clocks in KOReader. Each clock has its own folder, images and configuration.

1. Generate each clock with a different --clock-name. You can use the same output folder for all of them.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Copy LiteratureClock to the Kindle and merge its contents with the existing folder. Generation already places each clock in LiteratureClock/clocks.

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

3. KOReader shows the folder name with hyphens and underscores replaced by spaces. For example, english_dark appears as english dark.

4. Open KOReader → Literature Clock and choose a clock. An existing valid player.conf directly in LiteratureClock also appears as the default clock.


</details>
