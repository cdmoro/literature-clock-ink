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

## Ekzemplo de instalado ĉe Kindle

Ĉi tiu ekzemplo estis provita ĉe Kindle. La kromprogramo uzas /mnt/us/LiteratureClock. La vojo kaj dorma konduto ankoraŭ bezonas adapton kaj kontrolon ĉe Kobo kaj PocketBook.

### Antaŭ ol komenci

Necesas Kindle kun funkcianta KOReader, USB-datumkablo kaj komputilo. Ŝargu la Kindle kaj sekurkopiu viajn dosierojn.

### Paŝo 1 · Akiri la bildojn

Elektu horloĝan dezajnon por krei kolekton aŭ elŝutu bildojn por uzi bazan pakaĵon. Kiam vi havas la dosierujojn LiteratureClock kaj literatureclock.koplugin, iru al paŝo 2.

- [Desegni horloĝon](/eo/design-your-clock)
- [Elŝuti bildojn](/eo/guide/releases)

::: info
Se la kromprogramo estas aktuala, rekopiu ĝin nur post ĝisdatigo. Por instali aŭ ŝanĝi horloĝon kopiu ĝiajn bildojn kaj agordon.
:::

### Paŝo 2 · Kopii al Kindle

Konektu Kindle per USB. Malfermu la elpakitan ZIP-dosierujon aŭ la eligan dosierujon de generado. Tie estas la du kopiotaj dosierujoj.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    eo/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Kopiu literatureclock.koplugin al koreader/plugins/ en la Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### Paŝo 3 · Malfermi KOReader

Sekure elĵetu Kindle el la komputilo. Malfermu KOReader el la hejma ekrano de Kindle. Se vi uzas KUAL, elektu KOReader tie. Se ĝi jam estis malfermita dum kopiado, fermu kaj remalfermu ĝin por trovi la kromprogramon.

### Paŝo 4 · Teni Kindle veka

En KOReader malfermu Iloj (🔧) → Pliaj iloj → Keep alive. Tuŝu Stay alive por teni Kindle veka post fermo de la mesaĝo. Por restarigi normalan dormon malfermu Keep alive kaj elektu Close. Tio uzas pli da baterio. Se KOReader neatendite finiĝas, malfermu Keep alive kaj premu Close. Kontrolu ke la horo progresas sen tuŝo.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Malfermu More tools en la ilobreto." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Malfermu More tools en la ilobreto.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive estas aktiva en la ilmenuo." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive estas aktiva en la ilmenuo.</figcaption>
</figure>

### Paŝo 5 · Malfermi Literature Clock

En la KOReader-menuo tuŝu Literature Clock. La horloĝo montras la bildon por la nuna Kindle-horo. Tuŝu la ekranon por paŭzi, daŭrigi aŭ eliri.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="KOReader-menuo kun la antaŭa nomo." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>KOReader-menuo kun la antaŭa nomo.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 montranta Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 montranta Literature Clock.</figcaption>
</figure>

Preta. La horloĝo funkcias sen konektita komputilo. Atendu kelkajn minutojn kaj kontrolu ke la horo progresas.

<details>
<summary>Kontrolo kaj problemoj</summary>

Kontrolu LiteratureClock/player.conf kaj la bildojn ĉe la Kindle-radiko kaj la kromprogramon en KOReader plugins. Restartigu KOReader. Se la horo malĝustas kontrolu la aparatan horon en Kindle-agordoj. Se la bildo frostiĝas kontrolu dormon.

</details>

[Referenca lernilo · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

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

