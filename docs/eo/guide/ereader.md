# E-reader

Por instali Literature Clock sur elektronika legilo, la horloĝo uzas kromprogramon de KOReader. Vi bezonas aparaton kun instalita kaj funkcianta KOReader, kiel Kindle, Kobo aŭ PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Teksta horloĝo por KOReader

Desegnu kaj elŝutu tekstan horloĝon por KOReader. Python ne necesas.

[Teksta horloĝo por KOReader](/en/guide/text-clock)

## Ekzemplo de instalado ĉe Kindle

Ĉi tiu ekzemplo estis provita ĉe Kindle. La kromprogramo uzas /mnt/us/LiteratureClock. La vojo kaj dorma konduto ankoraŭ bezonas adapton kaj kontrolon ĉe Kobo kaj PocketBook.

[Kindle](/eo/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>Altnivela CLI</summary>

## Instali plurajn horloĝojn

Unu kromprogramo ebligas elekti horloĝojn en KOReader. Ĉiu havas proprajn bildojn kaj agordon.

1. Generu ĉiun horloĝon kun alia --clock-name. La eliga dosierujo povas esti sama.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Kopiu LiteratureClock al Kindle kaj kunigu ĝin kun la ekzistanta dosierujo. La horloĝoj jam estas en LiteratureClock/clocks.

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

3. KOReader anstataŭigas streketojn kaj substrekajn signojn en dosieruja nomo per spacoj. english_dark aperas kiel english dark.

4. Malfermu KOReader → Literature Clock kaj elektu horloĝon. Valida player.conf rekte en LiteratureClock aperas ankaŭ kiel defaŭlta horloĝo.


</details>
