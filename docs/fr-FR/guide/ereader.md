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

## Exemple d’installation sur Kindle

Cet exemple a été testé sur un Kindle. Le plugin utilise /mnt/us/LiteratureClock. Le chemin et la veille restent à adapter et à vérifier sur Kobo et PocketBook.

### Avant de commencer

Il vous faut un Kindle avec KOReader installé et fonctionnel, un câble USB de données et un ordinateur. Chargez le Kindle et sauvegardez vos fichiers.

### Étape 1 · Obtenir les images

Choisissez Créer son horloge pour votre collection ou Télécharger les images pour un pack de base. Une fois les dossiers LiteratureClock et literatureclock.koplugin disponibles, passez à l’étape 2.

- [Créer son horloge](/fr-FR/design-your-clock)
- [Télécharger les images](/fr-FR/guide/releases)

::: info
Si le module est déjà à jour, recopiez-le uniquement lors d’une mise à jour. Pour installer ou modifier une horloge, copiez ses images et sa configuration.
:::

### Étape 2 · Copier sur Kindle

Connectez le Kindle en USB. Ouvrez le dossier du ZIP décompressé ou le dossier de sortie de la génération. Les deux dossiers à copier s’y trouvent.

```text
…/
  LiteratureClock/
    play.sh
    player.conf
    manifest.json
    fr-FR/
      0000.png
      ...
  literatureclock.koplugin/
    main.lua
    _meta.lua
```

```text
LiteratureClock/ → /mnt/us/LiteratureClock/
```

Copiez literatureclock.koplugin dans koreader/plugins/ sur le Kindle.

```text
literatureclock.koplugin/ → /mnt/us/koreader/plugins/literatureclock.koplugin/
```

### Étape 3 · Ouvrir KOReader

Éjectez le Kindle de l’ordinateur. Ouvrez KOReader depuis l’accueil du Kindle. Avec KUAL, sélectionnez KOReader. S’il était déjà ouvert pendant la copie, quittez-le puis relancez-le pour détecter le module.

### Étape 4 · Garder le Kindle éveillé

Dans KOReader, ouvrez Outils (🔧) → Plus d’outils → Keep alive. Touchez Stay alive dans la boîte de dialogue pour rester éveillé après sa fermeture. Pour rétablir la veille normale, ouvrez Keep alive et choisissez Close. Cela consomme plus de batterie. Si KOReader se ferme inopinément, ouvrez Keep alive et touchez Close. Vérifiez que l’heure avance sans toucher l’écran.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Ouvrez More tools dans les outils." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Ouvrez More tools dans les outils.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive activé dans le menu des outils." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive activé dans le menu des outils.</figcaption>
</figure>

### Étape 5 · Ouvrir Literature Clock

Dans le menu KOReader, touchez Literature Clock. L’horloge affiche l’image correspondant à l’heure du Kindle. Touchez l’écran pour mettre en pause, reprendre ou quitter.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menu KOReader avec l’ancien nom." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menu KOReader avec l’ancien nom.</figcaption>
</figure>

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 affichant Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 affichant Literature Clock.</figcaption>
</figure>

Terminé. L’horloge fonctionne sans ordinateur connecté. Attendez quelques minutes et vérifiez que l’heure avance.

<details>
<summary>Vérifier et résoudre les problèmes</summary>

Vérifiez LiteratureClock/player.conf et les images à la racine du Kindle et le module dans les plugins KOReader. Relancez KOReader. Vérifiez l'heure de l'appareil dans les paramètres Kindle. Si l'image se fige, vérifiez la veille.

</details>

[Tutoriel de référence · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)


<a id="install-multiple-clocks"></a>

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

