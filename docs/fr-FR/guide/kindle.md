# Kindle

## Avant de commencer

Il faut un Kindle avec KOReader installé et fonctionnel, un câble USB de données et un ordinateur avec le projet. Chargez le Kindle et sauvegardez vos fichiers.

## Étape 1 · Choisir les images

[Premiers pas](/fr-FR/guide/start)

Préparez Python et les dépendances selon le guide de démarrage. Choisissez le profil du modèle. Pour Paperwhite 2 ou 3, remplacez paperwhite-1 par paperwhite-2 ou paperwhite-3. La génération complète crée 1 440 images par langue. Vérifiez l’espace libre.

Résolutions courantes

- Kindle Paperwhite 1 / 2 · 758 × 1024
- Kindle Paperwhite 3 · 1072 × 1448

[Créer son horloge](/fr-FR/design-your-clock)

```sh
python3 clock.py --device paperwhite-1 sample --out kindle-preview --locales fr-FR
```

[Aperçu Python](/fr-FR/guide/preview)

```sh
python3 clock.py --device paperwhite-1 generate --locales fr-FR --out LiteraryClock
```

## Étape 2 · Copier sur Kindle

Connectez le Kindle par USB et ouvrez son stockage.

Copiez LiteraryClock à la racine du Kindle. Le fichier doit être dans /mnt/us/LiteraryClock/player.conf.

```text
images/LiteraryClock/
  instructions.txt
  LiteraryClock/
    play.sh
    player.conf
    manifest.json
    fr-FR/
      0000.png
      ...
  literaryclock.koplugin/
    main.lua
    _meta.lua
```

## Commandes tactiles avec KOReader

Copiez literaryclock.koplugin directement dans le dossier plugins de KOReader. Éjectez le Kindle et relancez KOReader. Choisissez Literature Clock dans le menu. Touchez l’écran pour mettre en pause, reprendre ou quitter. KUAL peut ouvrir KOReader.

<figure>
  <img src="/kindle/koreader-clock-menu.png" alt="Menu KOReader avec l’ancien nom." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Menu KOReader avec l’ancien nom.</figcaption>
</figure>

```text
/mnt/us/LiteraryClock/player.conf
/mnt/us/koreader/plugins/literaryclock.koplugin/main.lua
```

## Utilisation quotidienne

Ouvrez Literature Clock dans KOReader. Le module choisit l'image selon l'heure du Kindle et la met à jour chaque minute lorsqu'il est actif. Touchez l'écran pour suspendre, reprendre ou quitter. L'ordinateur peut rester déconnecté. La veille peut interrompre les mises à jour. Vérifiez que la minute change.

<figure>
  <img src="/kindle/paperwhite-1.jpg" alt="Kindle Paperwhite 1 affichant Literature Clock." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Kindle Paperwhite 1 affichant Literature Clock.</figcaption>
</figure>

## Garder le Kindle éveillé

Dans KOReader, ouvrez Outils (🔧) → Plus d’outils → Keep alive. Touchez Stay alive dans la boîte de dialogue pour rester éveillé après sa fermeture. Ouvrez ensuite Literature Clock. Pour rétablir la veille normale, ouvrez Keep alive et choisissez Close. Cela consomme plus de batterie. Si KOReader se ferme inopinément, ouvrez Keep alive et touchez Close. Vérifiez que l’heure avance sans toucher l’écran.

<figure>
  <img src="/kindle/koreader-more-tools.png" alt="Ouvrez More tools dans les outils." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Ouvrez More tools dans les outils.</figcaption>
</figure>

<figure>
  <img src="/kindle/koreader-keep-alive.png" alt="Keep alive activé dans le menu des outils." width="420" loading="lazy" style="max-width: 100%; height: auto;">
  <figcaption>Keep alive activé dans le menu des outils.</figcaption>
</figure>

## Personnaliser les langues

Générez une autre collection avec rotate pour alterner les langues. Gardez le nom LiteraryClock sur le Kindle.

```sh
python3 clock.py --device paperwhite-1 generate --locales en-US ja-JP --mode rotate --out LiteraryClock-multi
```

## Vérifier et résoudre les problèmes

Vérifiez LiteraryClock/player.conf et les images à la racine du Kindle et le module dans les plugins KOReader. Relancez KOReader. Vérifiez l'heure de l'appareil dans les paramètres Kindle. Si l'image se fige, vérifiez la veille.

[Tutoriel de référence · Literary Clock Made From E-reader](https://www.instructables.com/Literary-Clock-Made-From-E-reader/)
