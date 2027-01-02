# Options de ligne de commande

Cette page décrit les options de clock.py. Conservez les noms et valeurs des options tels quels dans le terminal.

```sh
python3 clock.py generate --locales fr-FR
```

## Écran et mise en page

`--device` choisit un profil d’écran (la commande `devices` les liste). `--layout vertical|horizontal` définit l’orientation ; `--width` et `--height` définissent des dimensions personnalisées. `--body-align auto|left|center|right` aligne la citation et `--font-weight regular|bold` règle son épaisseur. `--header` choisit le contenu de l’en-tête ; `--header-text` définit un texte personnalisé avec `{{time}}`, `{{locale}}`, `{{language}}` ; `--header-align` règle l’alignement. `--attribution` et `--attribution-align` règlent l’affichage du titre et de l’auteur.

## Polices

Utilisez `--font serif|sans|monospace`, `--google-font` avec un nom de famille Google Fonts, ou `--local-font` avec le chemin d’un fichier TTF/OTF local. Les deux options de police personnalisée sont exclusives. Le premier téléchargement Google Fonts nécessite une connexion Internet.

## Fond, bordure et couleurs

`--background-style` choisit un fond intégré (`plain`, `paper`, `lines`, `dots`, `botanical`, `waves`, `landscape`). `--background-photo` utilise une image locale PNG, JPEG ou WebP (10 Mo et 25 mégapixels maximum). `--border` choisit la bordure. `--theme light|dark` et `--display mono|color` règlent la palette ; `--text-color`, `--highlight-color` et `--background-color` définissent des couleurs personnalisées.

## Langues et génération

`--locales` accepte un ou plusieurs codes de langue ou `all` ; `--mode single|fixed|rotate` choisit une langue fixe ou la rotation. `--out` définit le dossier de sortie et `--clock-name` le nom de l’horloge. `--overwrite` remplace les images existantes. `--no-review` ignore la vérification de l’image témoin. Placez `--include-unsafe` et `--config` avant la sous-commande.

Si `--locales` est omis et que le fichier du projet utilise la sélection automatique, la langue du système est utilisée si elle est prise en charge ; sinon, l’anglais britannique (`en-GB`) est utilisé.

`--footer-style` est une ancienne option de compatibilité pour les designs précédents.

## Autres commandes

`sample` crée une image ; `preview` ouvre l’aperçu interactif (`--port` change le port). `export` exporte le catalogue, `frame` affiche le chemin d’une image, `devices` et `languages` listent les profils et langues, et `validate` affiche les réglages.

Options des sous-commandes : `sample` accepte `--out` et `--time` ; `preview` accepte `--port` ; `export` accepte `--out` ; `frame` exige `--time` et accepte `--dir`.

```sh
python3 clock.py generate --locales fr-FR
```
