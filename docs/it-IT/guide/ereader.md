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

## Esempio di installazione su Kindle

Questo esempio è stato provato su Kindle. Il plugin usa /mnt/us/LiteratureClock. Percorso e sospensione vanno ancora adattati e verificati su Kobo e PocketBook.

### Prima di iniziare

Servono un Kindle con KOReader funzionante, un cavo USB dati e un computer. Carica il Kindle e salva i tuoi file.

### Passo 1 · Ottenere le immagini

Scegli Crea il tuo orologio per una raccolta o Scarica immagini per un pacchetto base. Quando hai le cartelle LiteratureClock e literatureclock.koplugin, passa al passo 2.

- [Crea il tuo orologio](/it-IT/design-your-clock)
- [Scarica immagini](/it-IT/guide/releases)

::: info
Se il plugin è già aggiornato, ricopialo solo quando viene aggiornato. Per installare o modificare un orologio, copia immagini e configurazione.
:::

### Passo 2 · Copia sul Kindle

Collega il Kindle via USB. Apri la cartella dello ZIP estratto o quella di output della generazione. Troverai entrambe le cartelle da copiare.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    it-IT/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Copia literatureclock.koplugin in koreader/plugins/ sul Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### Passo 3 · Aprire KOReader

Espelli il Kindle dal computer. Apri KOReader dalla schermata iniziale del Kindle. Con KUAL seleziona KOReader. Se era già aperto durante la copia, chiudilo e riaprilo per rilevare il plugin.

### Passo 4 · Tenere sveglio il Kindle

In KOReader apri Strumenti (🔧) → Altri strumenti → Keep alive. Tocca Stay alive per mantenere il Kindle sveglio dopo la chiusura del messaggio. Per ripristinare il riposo normale apri Keep alive e scegli Close. Consuma più batteria. Se KOReader termina inaspettatamente, apri Keep alive e tocca Close. Verifica che l’ora avanzi senza toccare lo schermo.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Apri More tools nella scheda strumenti." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Apri More tools nella scheda strumenti.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive attivo nel menu strumenti." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive attivo nel menu strumenti.</figcaption>
</figure>

### Passo 5 · Aprire Literature Clock

Nel menu KOReader tocca Literature Clock. L’orologio mostra l’immagine per l’ora attuale del Kindle. Tocca lo schermo per pausa, ripresa o uscita.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menu KOReader con il nome precedente." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menu KOReader con il nome precedente.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 con Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 con Literature Clock.</figcaption>
</figure>

Fatto. L’orologio funziona senza computer collegato. Aspetta qualche minuto e verifica che l’ora avanzi.

<details>
<summary>Verifica e risoluzione dei problemi</summary>

Controlla LiteratureClock/player.conf e le immagini nella radice del Kindle e il plugin nei plugins di KOReader. Riavvia KOReader. Se l'ora è errata controlla l'ora del dispositivo nelle impostazioni Kindle. Se l'immagine si blocca verifica la sospensione.

</details>

[Tutorial di riferimento · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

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

