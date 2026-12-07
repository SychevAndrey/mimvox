# Journal des modifications

## 0.10.0

* **L'application en 15 langues :** un bouton avec un drapeau dans la barre du haut choisit la langue : anglais,
  ukrainien, russe, allemand, français, espagnol, italien, japonais, chinois simplifié, portugais du Brésil, coréen,
  hindi, turc, polonais et indonésien. Au premier lancement, c'est la langue du système qui est choisie. Chaque écran
  la suit : l'installation, « Voix », « Parler », « Livre », « Montage », « Créer », « Réglages », le lecteur,
  les mises à jour, les boîtes de dialogue de fichiers, les messages d'erreur et les propres messages du moteur de
  parole (erreurs, étapes d'installation, notes d'enregistrement, niveaux de lecture et préréglages). Les descriptions
  de « Créer » pour VoxCPM2 restent en anglais, car c'est le modèle qui les lit. Les clients API et MCP gardent
  l'anglais, sauf s'ils demandent une autre langue avec `engine.language`.
* **Les notes de version dans votre langue :** la fenêtre « Mises à jour » et la proposition de mise à jour affichent
  les notes de chaque version dans la langue de l'application.
* **Ligne du menu et demande d'accès au micro traduites :** la ligne de l'application dans le menu Linux et la
  question de macOS pour l'accès au micro suivent la langue du système, dans les mêmes 15 langues.
* **Le README en 15 langues,** chacun avec ses propres boutons de téléchargement ; une barre de langues sous le titre
  permet de passer de l'un à l'autre.
* **Chaque texte tient dans la plus petite fenêtre :** dans les 15 langues à 1040×620, les titres des modes de
  « Montage » passent sur deux lignes au lieu de déborder sur la carte suivante, « Livre » garde ses boutons « Lire le
  livre » et « Pause » en vue (la partie des voix défile), le menu des langues défile au lieu de sortir de la fenêtre,
  le menu d'export affiche toutes ses options pour les photos, et les textes qui étaient coupés par « … » passent
  désormais à la ligne. Un test vérifie chaque écran dans chaque langue à cette taille.
* **Des marques vocales pour tous les modèles :** écrivez `[laugh]`, `[sigh]`, `[oh]`, `[ah]` ou `[hmm]` pour un son,
  `[whisper]`, `[shout]`, `[sad]`, `[happy]` ou `[angry]` pour lire le reste de la phrase dans ce style, et `[slow]` ou
  `[fast]` pour son débit. Le bouton **Marques** de « Parler » les insère et indique quels groupes le modèle choisi
  n'utilise pas et quel modèle les utilise ; elles sont surlignées dans le texte, et une ligne en dessous liste les
  marques que le modèle ignore. Les mêmes marques fonctionnent dans « Livre », « Montage », l'API et MCP
  ([#213](https://github.com/tarpetos/mimvox/issues/213)).
* **Un guide dans « Parler » :** **Fonctionnement des marques**, dans la liste des marques, explique les marques
  vocales, l'accent tonique (`+` avant la voyelle accentuée) et les phonèmes d'OmniVoice, avec un exemple pour
  chacun ; sa flèche ramène à la liste. Le nombre de mots et la durée de la parole sont passés sur la ligne sous la
  zone de texte, et **Ouvrir un fichier texte** est devenu une icône, si bien que la rangée au-dessus du texte tient
  dans toutes les langues.
* **« Parler » remarque un texte dans une autre langue :** quand le texte semble être dans une autre langue que celle
  choisie, une ligne sous **Langue** le signale, et **Changer** choisit la langue du texte.
* **Quatre onglets :** « Voix » (« Enregistrer » et « Entraîner » derrière un sélecteur
  « 1 Enregistrer | 2 Entraîner », la progression de l'entraînement sur l'onglet), « Parler », « Montage »
  (anciennement Redub), « Créer » ; les onglets font la largeur de leur nom dans toutes les langues.
* **Une vidéo se lit dans la barre du lecteur :** son image apparaît en miniature à côté du titre sur chaque écran. Un
  clic l'affiche en grand, où un clic la met en pause ou la reprend ; Échap, un clic à côté ou un autre onglet la remet
  à sa place. Un double-clic (ou le bouton « Plein écran ») n'affiche que l'image sur tout l'écran ; Échap en sort.
* **Le volume dans la barre du lecteur :** un curseur et un bouton pour couper le son ; le niveau est conservé pour
  le prochain lancement.
* **Les messages ne cachent plus les boutons :** un message apparaît désormais sous la barre du haut, alors qu'il
  cachait auparavant « Générer » et les autres boutons en bas d'un écran pendant quelques secondes.
* **« Montage » sans voix :** la ligne qui vous demande d'ajouter une voix passe à la ligne au lieu de glisser sous le
  bouton principal.
* **Le mode « Livre » reste rapide avec les longs livres :** seuls les chapitres proches de la partie visible de la
  liste sont construits, et les chapitres d'un livre lu ne sont plus hachés à nouveau à chaque rafraîchissement. Avec
  un livre de 46 chapitres, un rafraîchissement de « Parler » prend 0.85 ms au lieu de 1.3 à 2.1 ms, et le pointeur
  qui le survole 0.35 ms par image au lieu de 0.5. Les builds de développement compilent leurs dépendances avec
  optimisation, ce qui les rend environ trois fois plus rapides.
* **Un Mac chargé fait tourner les modèles au lieu de les arrêter :** avec beaucoup de programmes ouverts, macOS
  déplace leur mémoire inactive vers le swap pendant le chargement d'un modèle, et Mimvox arrêtait OmniVoice pour
  cela alors que 30% de la RAM était disponible, si bien que rien ne pouvait parler. Un modèle n'est désormais arrêté
  que quand le Mac relit la mémoire placée dans le swap, c'est-à-dire quand il ralentit. Sur un Mac de 24 GB avec
  Chrome, Telegram et Cursor ouverts, OmniVoice parle de nouveau ; à côté d'un programme qui occupe 13 GB, il est
  toujours arrêté en moins d'une seconde.
