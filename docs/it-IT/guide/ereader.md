# E-reader

Per installare Literature Clock su un e-reader, l’orologio usa un plugin di KOReader. Serve un dispositivo con KOReader installato e funzionante, come Kindle, Kobo o PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Orologio testuale per KOReader

Crea un orologio testuale e scaricalo per KOReader. Python non serve.

[Orologio testuale per KOReader](/en/guide/text-clock)

## Esempio di installazione su Kindle

Questo esempio è stato provato su Kindle. Il plugin usa /mnt/us/LiteratureClock. Percorso e sospensione vanno ancora adattati e verificati su Kobo e PocketBook.

[Kindle](/it-IT/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>CLI avanzata</summary>

## Installare più orologi

Un solo plugin permette di scegliere diversi orologi in KOReader. Ogni orologio ha immagini e configurazione proprie.

1. Genera ogni orologio con un --clock-name diverso. Puoi usare la stessa cartella di output.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Copia LiteratureClock sul Kindle e unisci il contenuto alla cartella esistente. Gli orologi sono già in LiteratureClock/clocks.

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

3. KOReader sostituisce trattini e underscore nel nome della cartella con spazi. english_dark diventa english dark.

4. Apri KOReader → Literature Clock e scegli un orologio. Un player.conf valido direttamente in LiteratureClock appare anche come orologio predefinito.


</details>
