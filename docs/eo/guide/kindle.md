# Kindle

## Antaŭ ol komenci

Vi bezonas Kindle kun funkcianta KOReader, USB-datumkablon kaj komputilon kun la projekto. Ŝargu Kindle kaj sekurkopiu personajn dosierojn.

## Paŝo 1 · Elekti bildojn

[Komenci](/eo/guide/start)

Prepari Python kaj dependecojn laŭ la unuaj paŝoj. Elektu la modelprofilon. Por Paperwhite 2 aŭ 3 ŝanĝu paperwhite-1 al paperwhite-2 aŭ paperwhite-3. Plena generado kreas 1 440 bildojn por ĉiu lingvo. Kontrolu liberan spacon.

Oftaj distingivoj

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Desegni horloĝon](/eo/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales eo
```

[Python-antaŭrigardo](/eo/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales eo --out LiteraryClock
```

## Paŝo 2 · Kopii al Kindle

Konektu Kindle per USB kaj malfermu ĝian stokadon.

Kopiu LiteraryClock al la radiko de Kindle. La dosiero estu ĉe /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    eo/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Tuŝa regado per KOReader

Kopiu literaryclock.koplugin rekte al la plugins-dosierujo de KOReader. Elĵetu Kindle kaj restartigu KOReader. Elektu Literature Clock en la menuo. Tuŝu la ekranon por paŭzi, daŭrigi aŭ eliri. KUAL povas malfermi KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="KOReader-menuo kun la antaŭa nomo." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>KOReader-menuo kun la antaŭa nomo.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Ĉiutaga uzo

Malfermu Literature Clock el la KOReader-menuo. La kromprogramo elektas bildon laŭ la Kindle-horo kaj ĝisdatigas ĝin ĉiuminute dum aktiva. Tuŝu por paŭzi, daŭrigi aŭ eliri. La komputilo povas esti malkonektita. Dormo povas interrompi ĝisdatigojn. Kontrolu ĉu la minuto ŝanĝiĝas.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 montranta Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 montranta Literature Clock.</figcaption>
</figure>

## Teni Kindle veka

En KOReader malfermu Iloj (🔧) → Pliaj iloj → Keep alive. Tuŝu Stay alive por teni Kindle veka post fermo de la mesaĝo. Poste malfermu Literature Clock. Por restarigi normalan dormon malfermu Keep alive kaj elektu Close. Tio uzas pli da baterio. Se KOReader neatendite finiĝas, malfermu Keep alive kaj premu Close. Kontrolu ke la horo progresas sen tuŝo.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Malfermu More tools en la ilobreto." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Malfermu More tools en la ilobreto.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive estas aktiva en la ilmenuo." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive estas aktiva en la ilmenuo.</figcaption>
</figure>

## Agordi lingvojn

Kreu alian kolekton kun rotate por alternigi lingvojn. Konservu la nomon LiteraryClock ĉe Kindle.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Kontrolo kaj problemoj

Kontrolu LiteraryClock/player.conf kaj la bildojn ĉe la Kindle-radiko kaj la kromprogramon en KOReader plugins. Restartigu KOReader. Se la horo malĝustas kontrolu la aparatan horon en Kindle-agordoj. Se la bildo frostiĝas kontrolu dormon.

[Referenca lernilo · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
