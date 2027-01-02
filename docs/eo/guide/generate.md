# Generi bildojn

## Generi per la baza dezajno

Por generi bildojn per la defaŭlta dezajno, rulu ĉi tiun komandon en la projekta dosierujo. Ĝi kreas unu bildon por ĉiu minuto en la elektita lingvo en images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales eo
```

## Altnivelaj CLI-opcioj

Ĉi tiu altnivela gvidilo klarigas kiel generi bildhorloĝojn per terminalo. Por kutima uzo, desegnu kaj elŝutu tekstan horloĝon en la retejo.

[CLI](/eo/guide/cli)

<a id="interactive-preview"></a>

## Interaga loka antaŭrigardo

Krom la rapida specimeno de `generate`, `python3 clock.py preview` malfermas interagan lokan antaŭrigardon por provi agordojn kaj vidi la efektivan PNG.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
