# E-reader

Pour installer Literature Clock sur une liseuse, l’horloge utilise un plugin KOReader. Il vous faut un appareil avec KOReader installé et fonctionnel, comme Kindle, Kobo ou PocketBook.

[KOReader](https://koreader.rocks/) · [Download](https://github.com/koreader/koreader/releases)

- Kindle Paperwhite 1 · 758 × 1024
- Kindle Paperwhite 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448
- Kobo Clara BW · 1072 × 1448
- Kobo Clara Colour · 1072 × 1448
- Kobo Libra Colour · 1264 × 1680
- PocketBook Era · 1264 × 1680
- PocketBook InkPad 4 · 1404 × 1872

## Horloge texte pour KOReader

Créez une horloge texte et téléchargez-la pour KOReader. Python est inutile.

[Horloge texte pour KOReader](/en/guide/text-clock)

## Exemple d’installation sur Kindle

Cet exemple a été testé sur un Kindle. Le plugin utilise /mnt/us/LiteratureClock. Le chemin et la veille restent à adapter et à vérifier sur Kobo et PocketBook.

[Kindle](/fr-FR/guide/kindle)

<a id="install-multiple-clocks"></a>

<details>
<summary>CLI avancée</summary>

## Installer plusieurs horloges

Un seul module permet de choisir plusieurs horloges dans KOReader. Chaque horloge possède ses images et sa configuration.

1. Générez chaque horloge avec un --clock-name différent. Le dossier de sortie peut être commun.

   ```sh
   python3 clock.py generate --locales es-ES --out collection --clock-name espanol-clasico
   python3 clock.py --theme dark generate --locales en-US --out collection --clock-name english_dark
   ```

2. Copiez LiteratureClock sur le Kindle et fusionnez son contenu avec le dossier existant. Les horloges sont déjà dans LiteratureClock/clocks.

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

3. KOReader remplace les tirets et les underscores du nom du dossier par des espaces. english_dark devient english dark.

4. Ouvrez KOReader → Literature Clock et choisissez une horloge. Un player.conf valide directement dans LiteratureClock apparaît aussi comme horloge par défaut.


</details>
