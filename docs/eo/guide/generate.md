# Generi bildojn

## Generi per la baza dezajno

Por generi bildojn per la defaŭlta dezajno, rulu ĉi tiun komandon en la projekta dosierujo. Ĝi kreas unu bildon por ĉiu minuto en la elektita lingvo en images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales eo
```

## Nedeviga · Agordi la dezajnon

[Desegni horloĝon](/eo/design-your-clock)

Elektu dezajnon en la showcase kaj kopiu la komandon. Bildo estas generata por ĉiu minuto kaj lingvo.

<a id="python-preview"></a>

## Python-antaŭrigardo

La Python-antaŭrigardo montras la PNG per la tiparoj instalitaj en via komputilo. Kontrolu ĝin antaŭ generado de la tuta kolekto.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
