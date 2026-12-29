# Kindle

## Prima di iniziare

Servono un Kindle con KOReader installato e funzionante, un cavo USB dati e un computer con il progetto. Carica il Kindle e salva i file personali.

## Passo 1 · Scegli le immagini

[Primi passi](/it-IT/guide/start)

Prepara Python e le dipendenze seguendo la guida iniziale. Scegli il profilo del modello. Per Paperwhite 2 o 3 sostituisci paperwhite-1 con paperwhite-2 o paperwhite-3. La generazione completa crea 1.440 immagini per lingua. Controlla lo spazio libero.

Risoluzioni comuni

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Crea il tuo orologio](/it-IT/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales it-IT
```

[Anteprima Python](/it-IT/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales it-IT --out LiteraryClock
```

## Passo 2 · Copia sul Kindle

Collega il Kindle via USB e apri la memoria.

Copia LiteraryClock nella radice del Kindle. Il file deve trovarsi in /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    it-IT/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Comandi touch con KOReader

Copia literaryclock.koplugin direttamente nella cartella plugins di KOReader. Espelli il Kindle e riavvia KOReader. Scegli Literature Clock dal menu. Tocca lo schermo per mettere in pausa, riprendere o uscire. KUAL può aprire KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menu KOReader con il nome precedente." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menu KOReader con il nome precedente.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Uso quotidiano

Apri Literature Clock dal menu KOReader. Il plugin sceglie l'immagine secondo l'ora del Kindle e la aggiorna ogni minuto mentre è attivo. Tocca lo schermo per pausa, ripresa o uscita. Il computer può restare scollegato. La sospensione può interrompere gli aggiornamenti. Verifica che il minuto cambi.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 con Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 con Literature Clock.</figcaption>
</figure>

## Tenere sveglio il Kindle

In KOReader apri Strumenti (🔧) → Altri strumenti → Keep alive. Tocca Stay alive per mantenere il Kindle sveglio dopo la chiusura del messaggio. Poi apri Literature Clock. Per ripristinare il riposo normale apri Keep alive e scegli Close. Consuma più batteria. Se KOReader termina inaspettatamente, apri Keep alive e tocca Close. Verifica che l’ora avanzi senza toccare lo schermo.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Apri More tools nella scheda strumenti." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Apri More tools nella scheda strumenti.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive attivo nel menu strumenti." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive attivo nel menu strumenti.</figcaption>
</figure>

## Personalizzare le lingue

Genera un’altra raccolta con rotate per alternare le lingue. Mantieni il nome LiteraryClock sul Kindle.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Verifica e risoluzione dei problemi

Controlla LiteraryClock/player.conf e le immagini nella radice del Kindle e il plugin nei plugins di KOReader. Riavvia KOReader. Se l'ora è errata controlla l'ora del dispositivo nelle impostazioni Kindle. Se l'immagine si blocca verifica la sospensione.

[Tutorial di riferimento · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
