# Kindle

## Horloge texte pour KOReader

Créez une horloge texte et téléchargez-la pour KOReader. Python est inutile.

[Horloge texte pour KOReader](/en/guide/text-clock)

<details>
<summary>CLI avancée · Kindle</summary>

## Avant de commencer

Il vous faut un Kindle avec KOReader installé et fonctionnel, un câble USB de données et un ordinateur. Chargez le Kindle et sauvegardez vos fichiers.

## Étape 1 · Obtenir les images

[CLI avancée](/fr-FR/guide/cli) · [Télécharger les horloges](/fr-FR/guide/releases)

::: info
Si le module est déjà à jour, recopiez-le uniquement lors d’une mise à jour. Pour installer ou modifier une horloge, copiez ses images et sa configuration.
:::

## Étape 2 · Copier sur Kindle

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

## Étape 3 · Ouvrir KOReader

Éjectez le Kindle de l’ordinateur. Ouvrez KOReader depuis l’accueil du Kindle. Avec KUAL, sélectionnez KOReader. S’il était déjà ouvert pendant la copie, quittez-le puis relancez-le pour détecter le module.

## Étape 4 · Ouvrir Literature Clock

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

</details>
