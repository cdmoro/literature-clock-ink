# Generare immagini

## Generare con il design base

Per generare le immagini con il design predefinito, esegui questo comando nella cartella del progetto. Crea un’immagine al minuto per la lingua indicata in images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales it-IT
```

## Opzioni CLI avanzate

Questa guida avanzata spiega come generare orologi con immagini dal terminale. Per l’uso quotidiano, crea e scarica un orologio testuale sul web.

[CLI](/it-IT/guide/cli)

<a id="interactive-preview"></a>

## Anteprima interattiva locale

Oltre al campione rapido di `generate`, `python3 clock.py preview` apre un’anteprima interattiva locale per provare le impostazioni e vedere il PNG effettivo.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
