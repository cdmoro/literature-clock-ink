# Horloge texte pour KOReader

Créez et téléchargez une horloge texte pour KOReader. Python n’est pas nécessaire.

Dans le [concepteur d’horloge](/fr-FR/design-your-clock), choisissez « Texte pour KOReader », configurez l’horloge et téléchargez-la. Vous pouvez télécharger l’horloge, le plugin ou les deux avec les instructions d’installation. Le ZIP combiné contient `LiteratureClock/` et `koreader/plugins/`.

L’horloge texte stocke les citations dans des fichiers JSON que KOReader affiche. Avec plusieurs langues, KOReader en choisit une au hasard chaque minute ; les commandes de l’horloge permettent d’en fixer une. Une ou plusieurs langues sont possibles.

## Installation

Copiez `LiteratureClock/` dans le stockage Kindle et `literatureclock.koplugin/` dans `koreader/plugins/`. Redémarrez KOReader et ouvrez Literature Clock. Pour conserver une horloge existante, placez le nouveau catalogue dans `LiteratureClock/name/`.

Pour afficher l’horloge sélectionnée sur l’écran de veille de KOReader, activez **Clock on sleep screen** dans le menu principal de KOReader. Le plugin génère l’horloge lorsque l’appareil se met en veille ; l’image reste fixe jusqu’au prochain cycle de réveil et de veille. La première horloge installée est utilisée jusqu’à ce que vous en ouvriez une autre, qui devient alors la sélectionnée.

Les paquets texte publiés contiennent `LiteratureClock/`. Téléchargez aussi le plugin KOReader séparé.
