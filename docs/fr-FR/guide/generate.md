# Générer les images

## Générer avec le design de base

Pour générer les images avec le design par défaut, exécutez cette commande dans le dossier du projet. Une image par minute est créée pour la langue choisie dans images/.

Generation opens one temporary sample in your browser and prints its file path. Press Enter to continue; enter n to cancel and remove the sample. Use --no-review to skip this step.

```sh
python3 clock.py generate --locales fr-FR
```

## Options CLI avancées

Ce guide avancé explique comment générer des horloges en images depuis un terminal. Pour un usage courant, créez et téléchargez une horloge texte sur le web.

[CLI](/fr-FR/guide/cli)

<a id="interactive-preview"></a>

## Aperçu interactif local

En plus de l’échantillon rapide de `generate`, `python3 clock.py preview` ouvre un aperçu interactif local pour essayer les réglages et voir le vrai PNG.

```sh
python3 clock.py preview
```

[http://127.0.0.1:8765](http://127.0.0.1:8765) · Ctrl+C
