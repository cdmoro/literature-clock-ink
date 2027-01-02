# Kindle

## Teksta horloĝo por KOReader

Desegnu kaj elŝutu tekstan horloĝon por KOReader. Python ne necesas.

[Teksta horloĝo por KOReader](/en/guide/text-clock)

<details>
<summary>Altnivela CLI · Kindle</summary>

## Antaŭ ol komenci

Necesas Kindle kun funkcianta KOReader, USB-datumkablo kaj komputilo. Ŝargu la Kindle kaj sekurkopiu viajn dosierojn.

## Paŝo 1 · Akiri la bildojn

[Altnivela CLI](/eo/guide/cli) · [Elŝuti horloĝojn](/eo/guide/releases)

::: info
Se la kromprogramo estas aktuala, rekopiu ĝin nur post ĝisdatigo. Por instali aŭ ŝanĝi horloĝon kopiu ĝiajn bildojn kaj agordon.
:::

## Paŝo 2 · Kopii al Kindle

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

## Paŝo 3 · Malfermi KOReader

Sekure elĵetu Kindle el la komputilo. Malfermu KOReader el la hejma ekrano de Kindle. Se vi uzas KUAL, elektu KOReader tie. Se ĝi jam estis malfermita dum kopiado, fermu kaj remalfermu ĝin por trovi la kromprogramon.

## Paŝo 4 · Malfermi Literature Clock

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

</details>
