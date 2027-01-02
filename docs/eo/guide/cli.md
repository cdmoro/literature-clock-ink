# Opcioj de la komandlinio

Ĉi tiu paĝo klarigas la opciojn de clock.py. Konservu la nomojn kaj valorojn de opcioj samaj en la terminalo.

```sh
python3 clock.py generate --locales eo
```

## Ekrano kaj aranĝo

`--device` elektas ekranan profilon (listigu ilin per `devices`). `--layout vertical|horizontal` elektas orientiĝon; `--width` kaj `--height` difinas proprajn dimensiojn. `--body-align auto|left|center|right` vicigas la citaĵon; `--font-weight regular|bold` elektas dikecon. `--header` elektas kapenhavon; `--header-text` difinas propran tekston kun `{{time}}`, `{{locale}}`, `{{language}}`; `--header-align` elektas vicigon. `--attribution` kaj `--attribution-align` regas montron de titolo kaj aŭtoro.

## Tiparoj

Uzu `--font serif|sans|monospace`, `--google-font` kun nomo de Google Fonts-familio, aŭ `--local-font` kun loka TTF/OTF-dosierindiko. La du propraj tiparaj opcioj estas reciproke ekskluzivaj. La unua elŝuto de Google Fonts bezonas retkonekton.

## Fono, rando kaj koloroj

`--background-style` elektas enkonstruitan stilon (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` uzas lokan PNG, JPEG aŭ WebP-bildon (ĝis 10 MB kaj 25 megapikseloj). `--border` elektas randon. `--theme light|dark` kaj `--display mono|color` elektas paletron; `--text-color`, `--highlight-color`, `--background-color` difinas proprajn kolorojn.

## Lingvoj kaj generado

`--locales` akceptas unu aŭ plurajn lingvokodojn aŭ `all`; `--mode single|fixed|rotate` elektas fiksan lingvon aŭ alternadon. `--out` difinas la eligan dosierujon kaj `--clock-name` la horloĝnomon. `--overwrite` anstataŭigas bildojn. `--no-review` preterlasas la specimenan kontrolon. Metu `--include-unsafe` kaj `--config` antaŭ la subkomando.

Se `--locales` mankas kaj la projekta dosiero uzas aŭtomatan elekton, oni uzas la sisteman lokaĵaron se ĝi estas subtenata; alie oni uzas la britan anglan (`en-GB`).

`--footer-style` estas malnova kongrueca opcio por antaŭaj dezajnoj.

## Aliaj komandoj

`sample` kreas unu bildon; `preview` malfermas interagan antaŭrigardon (`--port` ŝanĝas la pordon). `export` eksportas la katalogon, `frame` montras bilddosieran indikon, `devices` kaj `languages` listigas profilojn kaj lingvojn, kaj `validate` montras agordojn.

Subkomandaj opcioj: `sample` akceptas `--out` kaj `--time`; `preview` akceptas `--port`; `export` akceptas `--out`; `frame` postulas `--time` kaj akceptas `--dir`.

```sh
python3 clock.py generate --locales eo
```
