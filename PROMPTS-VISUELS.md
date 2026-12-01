# Prompts pour refaire les visuels (ChatGPT)

Ces prompts servent à redessiner les visuels de Trame dans la direction « Canevas » : du vrai pixel art, sur la même grille que le renard et l'interface. Ils sont écrits pour le générateur d'images de ChatGPT.

## Mode d'emploi

1. Ouvrez une conversation ChatGPT et joignez **la planche du renard** (l'image d'origine). Elle fixe le style : épaisseur du trait, couleurs, taille des pixels.
2. Collez le **bloc de style** ci-dessous une seule fois, au début.
3. Collez ensuite un prompt de visuel à la fois. Demandez deux ou trois variantes et gardez la plus lisible en petit.
4. Enregistrez l'image choisie en PNG et déposez-la dans `../identite-et-design/illustrations-chatgpt/` (à côté du dépôt : ces images pèsent plus d'un mégaoctet chacune).
5. ChatGPT ne dessine jamais une grille parfaitement régulière. Le script du projet retrouve la grille du dessin et ramène ses teintes à la palette, sans rééchantillonner :

```bash
python3 outils/recaler.py "../identite-et-design/illustrations-chatgpt/01_Illustrations_site/01_Livre_dialogues_vers_fiches.png" assets/illustrations/canevas/01-recueillir.png --pas 10.8
```

`--pas` est la taille d'une case dans l'image source, en pixels : la moitié de l'épaisseur du trait (le trait fait deux cases). Le script affiche le nombre de colonnes obtenu : c'est la valeur de `--c` sur l'image dans la page, et le site l'affiche à 2, 3 ou 4 px la case.

Ce qui est en place depuis le 1er décembre 2026 :

| Visuel | Source (dossier `illustrations-chatgpt`) | Fichier du site | `--pas` | Cases |
|---|---|---|---|---|
| Étape 1, recueillir | `01_Illustrations_site/01_Livre…` | `canevas/01-recueillir.png` | 10.8 | 120 × 84 |
| Étape 3, accompagner | `01_Illustrations_site/02_Carte…` | `canevas/03-accompagner.png` | 16.2 | 55 × 34 |
| Quand quelqu'un part | `01_Illustrations_site/03_Boite…` | `canevas/04-transmettre.png` | 9 | 172 × 85 |
| Pictogrammes (9) | `03_Pictogrammes/05_Planche…_C` | `pictogrammes/pixel/*.png` | 7.6 | 33 à 44 de large |
| Intégrations (fond) | `01_Illustrations_site/04_Connexions…` | modèle du tableau `.konnect`, refait en HTML | | |
| Renard, quatre poses | `02_Mascotte_renard/01_Renard_six_poses` | `assets/renard/{pointe,loupe,fiche,salue}.png` | `outils/poses.py` | |
| Bannière | `04_Banniere/…` | modèle de `assets/partage.png` | `outils/partage.mjs` | |

Une planche de pictogrammes se découpe d'un coup :

```bash
python3 outils/recaler.py "../identite-et-design/illustrations-chatgpt/03_Pictogrammes/05_Planche_pictogrammes_3x3_C.png" assets/pictogrammes/pixel 3x3 parcours,missions,ressources,entrainements,reponse,codes,manager,arrivant,entreprise --pas 7.6
```

Pour essayer une autre planche (A, B ou D), changez le nom du fichier, puis reportez dans `index.html` le nombre de colonnes que le script affiche pour chaque pictogramme.

**Ce que ChatGPT a rendu, à savoir pour la suite.** Les dessins sortent en bien plus gros pixels que demandé : 60 cases de large pour le livre, 29 pour la carte, une vingtaine par pictogramme. C'est très bien pour les pictogrammes et la carte. Le livre est plus fin que ses voisins : pour le refaire au même grain, demandez « environ 32 pixels de large, un trait d'un pixel, très peu de détails ». Les planches de pictogrammes en grille 3 × 3 donnent une série plus régulière que neuf demandes séparées.

## Bloc de style (à coller une fois)

```text
Tu vas dessiner une série d'illustrations en pixel art pour le site de Trame, un outil qui prépare l'arrivée des nouvelles recrues. Garde exactement le même style pour toute la série.

Référence : l'image jointe est la mascotte, un renard en pixel art. Reprends son épaisseur de contour, sa taille de pixel et ses couleurs. Ne redessine pas le renard sauf si je le demande.

Règles de style, à respecter strictement :
- Vrai pixel art sur une grille régulière : chaque pixel est un carré net de la même taille, aligné sur la grille. Aucun anticrénelage, aucun flou, aucun dégradé, aucune texture, aucune ombre portée douce.
- Basse résolution : l'illustration entière tient dans environ 96 pixels de large. Les pixels doivent être bien visibles.
- Contour : un trait noir d'un seul pixel d'épaisseur autour de chaque forme. Les courbes sont des escaliers.
- Palette fermée de quatre couleurs, en aplats, sans aucune autre teinte : encre #232323 (contours et lignes), pêche #F6C3A7 (aplat principal), braise #A44023 (un seul petit accent par image, par exemple un marque-page ou un drapeau), blanc cassé #FFFCF6 (intérieur des feuilles et des objets).
- Fond uni blanc cassé #FFFCF6, sans cadre, sans sol, sans décor. Laisse une marge vide autour du dessin.
- Vue de trois quarts légèrement plongeante, objets simples et reconnaissables, comme des pictogrammes agrandis.
- Aucun texte, aucune lettre, aucun chiffre, aucun logo. Les lignes de texte sur une feuille sont de simples traits horizontaux.
- Aucun personnage humain, aucun visage. Pas d'ordinateur ni de téléphone.
- Pas de pixels isolés décoratifs, pas de poussière, pas d'étoiles. Seule exception : trois petits traits rayonnants au-dessus d'un objet pour dire « nouveau ».

Réponds « prêt » et attends mes demandes.
```

## Étape 1 — Rassemblez le savoir de votre équipe

Ce que l'image doit dire : un échange avec le manager devient des fiches.

```text
Illustration au format 3:2. À gauche, un grand livre ouvert, couverture pêche, pages blanc cassé avec des lignes de texte en traits horizontaux, et un marque-page braise qui dépasse en bas. Au-dessus du livre, deux bulles de dialogue qui se chevauchent : une pêche, une blanc cassé, chacune avec deux traits horizontaux. Trois petits traits rayonnants au-dessus de la bulle pêche. À droite, une pile de trois fiches blanc cassé légèrement décalées, avec des lignes de texte. Une flèche fine part du livre et pointe vers les fiches. Même style que la série.
```

## Étape 3 — Donnez à chaque recrue les bons repères

Ce que l'image doit dire : un parcours balisé, avec une aide à chaque étape.

```text
Illustration au format 3:2. Une carte dépliée en trois volets, blanc cassé, vue de trois quarts. Un chemin en pointillés carrés la traverse de gauche à droite et relie trois jalons. Au premier jalon, une petite étiquette pêche. Au deuxième, une fiche pêche dressée avec des lignes de texte, surmontée d'une bulle de dialogue blanc cassé. Au dernier jalon, un petit drapeau braise planté sur la carte. Même style que la série.
```

## Quand quelqu'un part — Son savoir reste chez vous

Ce que l'image doit dire : le savoir d'une personne entre dans la base commune, et ressort pour la suivante.

```text
Illustration au format 3:2, plus détaillée que les autres (environ 150 pixels de large). Au centre, une boîte à fiches ouverte, pêche, couvercle relevé vers l'arrière, vue de trois quarts. Dedans, des fiches blanc cassé rangées derrière trois intercalaires pêche, tenues par deux anneaux de classeur. Un marque-page braise sur la face avant de la boîte. À gauche, une fiche blanc cassé avec un onglet pêche en haut et des lignes de texte, surmontée de trois petits traits rayonnants ; une flèche part d'elle et entre dans la boîte. À droite, la même fiche, avec une flèche qui sort de la boîte vers elle. Même style que la série.
```

## Intégrations — le fond du tableau des connexions

Les logos des outils (Slack, Notion, Drive…) ne se pixelisent pas : ce sont des marques. On ne redessine que le fond, et les logos officiels sont posés dessus à la main.

```text
Illustration très large, format 7:2. Au centre, un grand carré blanc cassé à contour noir, avec une ombre pêche décalée vers le bas à droite, vide à l'intérieur. De chaque côté, six carrés plus petits du même dessin, vides, rangés en deux rangées de trois. Des fils en pointillés carrés noirs relient chaque petit carré au grand carré central, avec des angles droits. Aucun logo, aucun symbole, aucun texte dans les carrés. Même style que la série.
```

## Pictogrammes (neuf, à faire plus tard)

Un prompt par pictogramme, même gabarit. Remplacez la dernière phrase.

```text
Pictogramme carré, format 1:1, très simple, environ 32 pixels de large, un seul objet centré avec une marge vide autour. Même style que la série, un seul accent braise au maximum. Sujet : [SUJET].
```

| Pictogramme | Sujet à mettre dans le prompt |
|---|---|
| Parcours | une carte dépliée avec un chemin en pointillés et deux repères |
| Missions | une cible avec une flèche plantée au centre |
| Ressources | deux fiches superposées, celle de devant avec un triangle de lecture |
| Entraînements | un haltère |
| Réponse | deux bulles de dialogue qui se chevauchent, trois points dans celle de devant |
| Codes de la maison | une tasse de café fumante sur sa soucoupe |
| Manager | deux bustes côte à côte, sans visage, celui de devant en pêche |
| Recrue | un buste sans visage en pêche, avec une petite étoile en bas à droite |
| Entreprise | deux immeubles simples, un pêche et un blanc cassé |

## Nouvelles poses du renard

Le renard ne se redessine pas à la main : toute nouvelle pose vient d'une planche. Joignez la planche d'origine et demandez une planche complémentaire.

```text
Voici la planche de référence de notre mascotte. Dessine une nouvelle planche du même renard, strictement identique : mêmes proportions, même taille de pixel, même contour noir épais, pelage pêche #F6C3A7, bout des oreilles noir, base de la queue noire, petites pommettes blanc cassé #FFFCF6, deux yeux en traits verticaux noirs. Fond blanc cassé uni #FFFCF6, les poses bien séparées, sans texte.

Six poses, chacune vue de face ou de trois quarts :
1. Le renard pointe une patte vers la droite, comme pour montrer quelque chose.
2. Le renard tient une loupe et regarde dedans.
3. Le renard tient une fiche de papier entre ses pattes et la tend vers l'avant.
4. Le renard lève une patte pour saluer.
5. Le renard incline la tête, un point d'interrogation en pixels au-dessus de lui.
6. Le renard saute de joie, les deux pattes avant levées.
```

La planche revient au trait, sans couleur. Le script la découpe, remplit le pelage en pêche, pose les pommettes et affiche l'épaisseur du contour de chaque pose, qui fixe sa taille d'affichage (`--rw` dans `site.css`, la largeur à laquelle le contour vaut 4 px) :

```bash
python3 outils/poses.py "../identite-et-design/illustrations-chatgpt/02_Mascotte_renard/01_Renard_six_poses.png" assets/renard 3x2 pointe,loupe:.80:.42,fiche:.62:.72,salue,-,-
```

Sur la planche du 1er décembre 2026, les poses 5 (tête penchée) et 6 (saut) s'écartent du renard d'origine : tête déformée, yeux en arcs, trait plus fin. Elles ne sont pas dans le site. Pour les refaire, ajoutez : « garde la tête droite et les deux yeux en traits verticaux, exactement comme sur la référence ».

## Image de partage (og:image)

```text
Image au format 1200 × 630. Fond uni blanc cassé #FFFCF6 couvert d'une grille régulière de petits points carrés pêche #F6C3A7 très espacés. À droite, le renard de la planche jointe, assis, grand, strictement identique à la référence. À gauche, un grand espace vide pour un titre que j'ajouterai moi-même. Aucun texte dans l'image. Même style que la série.
```

Le titre (« Préparez chaque arrivée ») et le logo s'ajoutent ensuite en Archivo, hors de ChatGPT. Dans le site, l'image de partage est composée par `outils/partage.html` avec le renard en couleur du hero ; la bannière de ChatGPT en a donné la composition.

## Si le résultat dérive

| Problème | Phrase à ajouter |
|---|---|
| Trait lissé, pixels flous | « Plus basse résolution. Chaque pixel doit être un carré net, sans anticrénelage. » |
| Couleurs en trop | « Seulement quatre couleurs : #232323, #F6C3A7, #A44023, #FFFCF6. Remplace toute autre teinte. » |
| Trop de détails | « Simplifie : moins d'objets, formes plus grosses, comme un pictogramme agrandi. » |
| Ombres ou relief | « Aucune ombre, aucun dégradé, aplats uniquement. » |
| Texte ou lettres | « Retire tout texte. Les lignes de texte sont des traits horizontaux. » |
| Le renard a changé | « Reprends exactement le renard de l'image jointe, sans le réinterpréter. » |
