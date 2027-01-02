# Orologio testuale per KOReader

Crea e scarica un orologio testuale per KOReader. Python non serve.

Nella [pagina di progettazione](/it-IT/design-your-clock), scegli “Text for KOReader”, configura l’orologio e scaricalo. Puoi scaricare l’orologio, il plugin o entrambi con le istruzioni. Lo ZIP combinato contiene `LiteratureClock/` e `koreader/plugins/`.

L’orologio testuale salva le citazioni in file JSON che KOReader visualizza. Con più lingue, KOReader ne sceglie una a caso ogni minuto; dai controlli dell’orologio puoi impostarne una fissa. Puoi usare una lingua o più lingue.

## Installazione

Copia `LiteratureClock/` nella memoria del Kindle e `literatureclock.koplugin/` in `koreader/plugins/`. Riavvia KOReader e apri Literature Clock. Per conservare un orologio esistente, inserisci il nuovo catalogo in `LiteratureClock/name/`.

Per mostrare l’orologio selezionato nella schermata di sospensione di KOReader, attiva **Clock on sleep screen** dal menu principale di KOReader. Il plugin disegna l’orologio quando il dispositivo entra in sospensione; l’immagine resta ferma fino al successivo ciclo di riattivazione e sospensione. Viene usato il primo orologio installato finché non ne apri un altro, che diventa quello selezionato.

I pacchetti di testo pubblicati contengono `LiteratureClock/`. Scarica anche il plugin KOReader separato.
