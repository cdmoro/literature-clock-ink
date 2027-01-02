# Opzioni da riga di comando

Questa pagina descrive le opzioni di clock.py. Mantieni invariati nomi e valori delle opzioni nel terminale.

```sh
python3 clock.py generate --locales it-IT
```

## Schermo e layout

`--device` sceglie un profilo dello schermo (elenco con `devices`). `--layout vertical|horizontal` imposta l’orientamento; `--width` e `--height` impostano dimensioni personalizzate. `--body-align auto|left|center|right` allinea la citazione e `--font-weight regular|bold` ne imposta lo spessore. `--header` sceglie il contenuto dell’intestazione; `--header-text` imposta un testo con `{{time}}`, `{{locale}}`, `{{language}}`; `--header-align` l’allineamento. `--attribution` e `--attribution-align` regolano titolo e autore.

## Caratteri

Usa `--font serif|sans|monospace`, `--google-font` con il nome di una famiglia Google Fonts oppure `--local-font` con il percorso di un file TTF/OTF locale. Le due opzioni per i caratteri personalizzati sono alternative. Il primo download da Google Fonts richiede una connessione Internet.

## Sfondo, bordo e colori

`--background-style` sceglie uno sfondo integrato (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` usa un’immagine locale PNG, JPEG o WebP (fino a 10 MB e 25 megapixel). `--border` sceglie il bordo. `--theme light|dark` e `--display mono|color` impostano la palette; `--text-color`, `--highlight-color` e `--background-color` impostano colori personalizzati.

## Lingue e generazione

`--locales` accetta uno o più codici lingua oppure `all`; `--mode single|fixed|rotate` sceglie una lingua fissa o la rotazione. `--out` imposta la cartella di output e `--clock-name` il nome dell’orologio. `--overwrite` sostituisce le immagini esistenti. `--no-review` salta il controllo dell’immagine campione. Inserisci `--include-unsafe` e `--config` prima del sottocomando.

Se `--locales` è omesso e il file del progetto usa la selezione automatica, viene usata la lingua del sistema se supportata; altrimenti viene usato l’inglese britannico (`en-GB`).

`--footer-style` è un’opzione legacy di compatibilità per i design precedenti.

## Altri comandi

`sample` crea un’immagine; `preview` apre l’anteprima interattiva (`--port` cambia la porta). `export` esporta il catalogo, `frame` stampa il percorso di un’immagine, `devices` e `languages` elencano profili e lingue, e `validate` mostra le impostazioni.

Opzioni dei sottocomandi: `sample` accetta `--out` e `--time`; `preview` accetta `--port`; `export` accetta `--out`; `frame` richiede `--time` e accetta `--dir`.

```sh
python3 clock.py generate --locales it-IT
```
