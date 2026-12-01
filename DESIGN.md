---
name: Trame — site
description: Canevas — le néo-brutalisme et le pixel du renard tissés sur une seule grille de 4 px.
pixels-de-bord:
  case: "8px"
  coins: "assets/pixels/coin-*.svg, 208 × 176 px (petit : 80 × 120 px)"
  bord-de-cloture: "assets/pixels/bord-braise.svg, 72 px de haut, en haut des clôtures en braise seulement"
colors:
  papier: "#FFFCF6"
  encre: "#232323"
  peche: "#F6C3A7"
  abricot: "#FFF0E5"
  braise: "#A44023"
  braise-appuye: "#7E3019"
  secondaire: "#625B54"
  trait: "#B6A99C"
  sur-encre-secondaire: "#D6CCC1"
  placeholder: "#6F665E"
grid:
  unite: "4px"
  trait-structure: "4px"
  trait-fin: "2px"
  ombre: "4px, 8px ou 12px, sans flou"
  marche: "4px"
typography:
  display:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "clamp(38px, min(5vw, 9.2svh), 80px)"
    fontWeight: 800
    fontStretch: "112%"
    lineHeight: 1
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "clamp(29px, min(3.3vw, 6svh), 50px)"
    fontWeight: 800
    fontStretch: "106%"
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  title:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "clamp(19px, 1.5vw, 22px)"
    fontWeight: 700
    fontStretch: "104%"
    lineHeight: 1.22
  body:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "clamp(16px, 0.9rem + 0.3vw, 18px)"
    fontWeight: 400
    lineHeight: 1.55
  small:
    fontFamily: "Archivo, Arial, sans-serif"
    fontSize: "14px à 15px"
    fontWeight: "400 à 700"
  pixel-label:
    fontFamily: "Jersey 10, Archivo, sans-serif"
    fontSize: "37.33px (2 × 56/3)"
    lineHeight: "40px"
    letterSpacing: "2px"
    note: "un point de lettre = 2 px, trait de 4 px"
  pixel-figure:
    fontFamily: "Jersey 10, Archivo, sans-serif"
    fontSize: "56px, 74.67px ou 112px (3, 4 ou 6 × 56/3)"
    lineHeight: 1
    note: "un point de lettre = 3, 4 ou 6 px"
  pixel-signature:
    fontFamily: "Jersey 10, Archivo, sans-serif"
    fontSize: "round(down, clamp(150px, 33vw, 450px), 37.33px)"
    note: "saute de 37,33 en 37,33 px"
rounded:
  tout: "0"
  coin-controle: "une marche de 4 px"
  coin-panneau: "deux marches de 4 px"
spacing:
  gouttiere: "clamp(20px, 4vw, 56px)"
  section: "clamp(72px, min(8vw, 13svh), 128px), plus 32 px en bas pour l'intercalaire suivant"
  bandeau: "68px"
  conteneur: "1240px"
components:
  button-primary:
    fill: "{colors.encre}"
    textColor: "{colors.papier}"
    shadow: "4px 4px {colors.peche}"
    height: "52px"
  button-ghost:
    fill: "{colors.papier}"
    textColor: "{colors.encre}"
    shadow: "4px 4px {colors.encre}"
  panneau:
    fill: "{colors.papier}"
    line: "4px {colors.encre}"
    shadow: "8px ou 12px {colors.encre}"
  intercalaire:
    fill: "{colors.peche}"
    typography: "{typography.pixel-label}"
  intercalaire-de-cloture:
    fill: "{colors.encre}"
    textColor: "{colors.papier}"
    shadow: "4px 4px {colors.peche}"
    note: "un lien en forme de bouton"
  bulle:
    fill: "{colors.papier}"
    typography: "{typography.pixel-label}"
    shadow: "4px 4px {colors.encre}"
  input:
    line: "2px {colors.encre}"
    height: "52px"
---

# Design System: Trame — site

## Overview

**Canevas (30 novembre 2026).** Trame, c'est la trame d'un tissage : une grille de points. Le pixel du renard et le néo-brutalisme de l'interface sont deux façons de dessiner sur cette même grille, et le système les fait tomber sur une seule unité de 4 px.

- Tout trait de structure fait 4 px, comme le trait du renard à sa taille de base.
- Toute ombre est franche, sans flou, décalée de 4, 8 ou 12 px.
- Aucun arrondi. Un coin est une marche de 4 px (contrôles) ou deux marches (panneaux).
- La police pixel a un trait de 4 px à sa taille de libellé, et ne s'emploie qu'aux tailles où ses points valent un nombre entier de pixels.
- Quelques angles de section se défont en points, jamais tous. Seule la clôture en braise se défait par son bord du haut.
- Un coin en pixels touche la couleur voisine sans trait entre les deux.
- Les illustrations et les pictogrammes sont en pixel art, recalés sur leur propre grille : leur trait fait deux cases et s'affiche à 4, 6 ou 8 px, comme celui du renard.

Le renard est la mascotte et l'assistant. Il parle dans des bulles en police pixel, et sa voix est celle du produit : une réponse courte, puis sa source.

Directions précédentes, conservées dans git : « Classeur » (néo-brutalisme sans pixel, tag `version-sans-pixels`) et la première couche pixel (branche `renard-pixels`), où le renard et les perles de pixels étaient posés sur l'interface sans partager sa grille.

## Colors

Palette inchangée.

- **Papier** (#FFFCF6) : fond dominant, fond des panneaux et des bulles.
- **Encre** (#232323) : texte, traits, contours, ombres sur papier, bouton principal, bande « Vos données », section Intégrations.
- **Pêche** (#F6C3A7) : intercalaires, surlignage des titres, ombre des boutons d'encre, aplats de fiches, points du canevas, étape faite, signature géante. Du texte en pêche seulement sur l'encre.
- **Abricot** (#FFF0E5) : bandeau d'introduction, fiches alternées, section Estimer.
- **Braise** (#A44023) : coches, focus, erreurs, drapeau, en-tête « Trame » du comparatif, fond des deux clôtures (inscription, démo). Jamais pour le bouton principal.
- **Secondaire** (#625B54) : texte d'appui sur papier (6,5:1). Sur encre : #D6CCC1.
- **Trait** (#B6A99C) : cases vides de la jauge, soulignement de survol. Plus de règles grises : les règles sont à l'encre.

## Typography

Deux polices, hébergées sur le site (`assets/fonts/`, licence OFL).

- **Archivo** (variable, graisse et largeur) porte la voix : titres en 800 élargis à 106–112 %, texte courant en 400 à largeur normale, libellés en 700. La largeur est le réglage brutaliste : plus le titre est grand, plus il est large.
- **Jersey 10** est la police pixel : grasse, à gros points, lisible en petit. Elle sert aux intercalaires, aux numéros d'étape, aux chiffres (relevé, preuve, prix, estimation), à la barre de la fenêtre du hero, aux paroles du renard et à la signature du pied de page. Son trait fait deux points d'épaisseur. `--px1` (56/3 px) est la taille à laquelle un point vaut 1 px ; on l'emploie à des multiples entiers : **37,33 px pour les libellés** (point de 2 px, trait de 4 px, soit une unité), 56, 74,67 ou 112 px pour les chiffres. Une seule exception sous 560 px de large : 28 px (point de 1,5 px) pour l'intercalaire et la barre de la fenêtre. Jamais de graisse synthétique, jamais pour un paragraphe.

Departure Mono, essayée en premier, a été écartée le 30 novembre 2026 : son trait d'un seul point était trop fin pour être lisible.

Le logo validé (symbole T en relief, puis le mot Trame) reste un SVG, inchangé.

## Layout

Conteneur de 1240 px, gouttière fluide de 20 à 56 px. Les sections sont rythmées par 72 à 128 px, avec 32 px de plus en bas : l'intercalaire de la section suivante y mord sans serrer le contenu. Deux sections sur papier sont séparées par un trait d'encre de 4 px. Il n'y a pas de trait au-dessus d'une clôture en braise, ni sous un bandeau d'encre ou de braise : le changement de couleur suffit, et un coin en pixels ne doit jamais être souligné. Bandeau collant de 68 px. Toutes les mesures fixes sont des multiples de 4.

Séquence de l'accueil :
1. Hero : titre pleine largeur ; à gauche texte, trois cases cochées et boutons ; à droite la scène (fenêtre de la recrue sur le canevas, question, renard et bulle).
2. Bande d'encre « Vos données ».
3. Bandeau abricot.
4. Relevé aux chiffres pixel.
5. Le fil des trois étapes, tiré par le renard.
6. Intégrations, sur l'encre.
7. Comparatif.
8. Six fiches « Pour l'arrivant », closes par la preuve.
9. Texte et image pour le départ.
10. Trois colonnes « Pour qui ».
11. Clôture en braise avec le formulaire.
12. Pied de page et signature brodée.

Sur ordinateur, la scène du hero tient dans la hauteur de l'écran (contrôlé à 1440×800, 1280×720 et 1024×768) : sous 840 px de haut elle se resserre et ne montre que deux étapes, puis elle se resserre encore sous 760 px.

Points de rupture : 420, 560, 640, 768, 900, 960, 1024, 1040 (liens de navigation masqués), 1180, 1200.

## Elevation & Depth

Plat. Pas de flou, de verre ni de dégradé. La profondeur vient d'**ombres franches décalées** : encre sous les surfaces posées sur le papier ou la braise, pêche sous les surfaces d'encre. 4 px pour un contrôle, 8 px pour un panneau, 12 px pour les trois surfaces majeures (fenêtre du hero, formulaire, estimation). Au survol un bouton ou une fiche se soulève de 4 px (son ombre s'allonge d'autant) ; au clic un bouton s'enfonce (ombre nulle).

## Shapes

**La boîte** est la brique du système (`site.css`, section « La boîte »). `::after` dessine le fond et un contour d'une unité, coupé en marches par `clip-path` ; `::before` dessine l'ombre décalée. Chaque composant règle quatre variables : `--bx-fill`, `--bx-line`, `--bx-shadow`, `--bx-off`. La liste des composants est en `:where()` : elle n'a aucune spécificité, un composant la surcharge toujours.

- Une marche (`--notch-1`) : boutons, étiquettes, cases cochées du hero, choix du formulaire, étapes de la fenêtre, bulles.
- Deux marches (`--notch-2`) : fiches, formules, cas d'usage, comparatif, formulaire, estimation, fenêtre du hero, numéros d'étape.
- Onglet (`--notch-tab`) : marches en haut seulement, posé sur le trait de section.

Traits : 4 px pour la structure (sections, bandeau, contours), 2 px pour le détail (lignes de tableau, champs, séparateurs internes).

## Components

- **Coins en pixels** : certains angles de section se défont en points (cases de 8 px), pleins dans l'angle puis de plus en plus clairsemés. Ils reprennent les coins de la première maquette au renard, redessinés sur la grille. Trois emplacements, pas plus : Intégrations (papier en haut à gauche et en bas à droite, comme si la page mordait dans le bandeau), « Comment ça marche » (petit coin pêche en haut à gauche), clôtures en braise (pêche en bas à droite). Ce sont des fonds (`assets/pixels/coin-*.svg`, produits par `outils/coins.py`) : ils passent derrière le contenu et jamais derrière du texte. Un coin n'est jamais cerné : le bandeau d'Intégrations n'a pas de trait en haut, ses coins papier se fondent dans la page au-dessus et en dessous, et aucun trait ne passe sous le coin pêche d'une clôture.
- **Bord de clôture** : le haut des clôtures en braise (inscription, démo) se défait en points dans la section qui précède, sur 72 px. C'est le dessin de la première maquette au renard (`assets/pixels/bord-braise.svg`), agrandi d'un tiers pour que ses points fassent 8 px. C'est le seul bord traité ainsi. Une lisière plus tranchée, essayée le 30 novembre 2026, a été écartée : elle faisait une ligne de toits.
- **Intercalaire** : onglet pêche en marches posé sur le bord de section, en police pixel 37 px. Sa position avance de gauche à droite d'une section à l'autre (`--tab-i`, de 0 à 6).
- **Intercalaire de clôture** : au-dessus d'une clôture en braise, le bord se défait en points et l'onglet n'a plus de trait où se poser. C'est donc un vrai bouton, du même dessin que le bouton principal (encre, une marche à chaque coin, ombre pêche, soulèvement au survol), à cheval sur le bord. Il mène à l'action de la clôture : le champ e-mail sur l'accueil, la page d'inscription depuis les cas d'usage, la prise de démo sur les tarifs.
- **La scène du hero** : une fenêtre construite en HTML (plus d'image) montre « Ma première semaine » de Camille, avec une étape faite, une en cours, une à venir et une jauge de cases. Elle est posée sur le canevas de points pêche. Dessous, la question de la recrue (étiquette pêche), le renard assis et sa bulle : la réponse s'écrit lettre à lettre une seule fois, puis cite sa source. Toute la scène est une image pour les lecteurs d'écran (`role="img"` et description).
- **Le renard** : sprites découpés tels quels dans la planche, jamais redessinés (`assets/renard/`). Le dessin n'a pas de grille régulière ; on cale donc son **épaisseur de trait** sur l'unité. `--rw` est la largeur à laquelle son trait vaut 4 px, `--rs` le multiplie (1,5 ou 2). Cinq apparitions : assis dans le hero, courant sur le fil, lisant à l'étape 2, endormi sur le formulaire, drapeau planté sur la signature. Quand l'inscription est envoyée, celui du formulaire se réveille et salue (même emplacement, pas une sixième apparition). Une seconde planche (1er décembre 2026) a donné quatre poses de réserve, découpées et colorées par `outils/poses.py` : `pointe`, `loupe`, `fiche`, `salue`. Ses deux autres poses (tête penchée, saut) s'écartaient du dessin d'origine et n'ont pas été gardées. Il n'apparaît pas dans les fiches à pictogrammes : une mascotte par case ferait doublon.
- **Bulle** : boîte papier à une marche, ombre d'encre de 4 px, queue en escalier, texte en police pixel 37 px sur 40. La source est en Archivo 14 px sous un trait fin. Une bulle porte une phrase utile, jamais une blague.
- **Le fil** : une courbe en points (carrés de 4 px, un sur deux) ondule entre les trois numéros d'étape jusqu'au drapeau. Elle se tisse au défilement (`animation-timeline: view()`) et le renard court dessus en suivant l'onde ; ses pattes ne bougent que si l'on défile. La course dure près de la moitié de la traversée de la section, en huit foulées, pour qu'il n'aille pas trop vite. Ses images sont coupées sous les pattes : les tirets de sol de la planche feraient doublon avec le fil. Vertical, droit et sans renard sous 1024 px. Sans prise en charge ou avec mouvement réduit : fil complet, renard à l'arrivée.
- **Relevé** : lignes réglées à l'encre, chiffre pixel de 75 ou 112 px, libellé secondaire. Les chiffres montent de 0 à leur valeur à l'entrée dans l'écran.
- **Fiches « Pour l'arrivant »** : six boîtes en aplats pêche, abricot et papier, ombre d'encre de 8 px. Le pictogramme, en pixel art, tient dans une case papier à une marche ; son trait vaut 4 px (6 px quand la case fait 148 px). La preuve chiffrée est une boîte d'encre au chiffre pêche.
- **Comparatif** : boîte à deux marches ; le tableau défile à l'intérieur sur petit écran. En-têtes d'encre, colonne Trame en pêche sous un en-tête braise en police pixel.
- **Signes** : coche, chevron et menu sont dessinés sur la grille (cases de 4 px) dans des variables CSS (`--i-check`, `--i-chev`).
- **Formulaire** : champs carrés à trait fin, ombre pêche au survol ; cases et boutons radio carrés, pleins quand ils sont choisis. Chaque erreur s'affiche sous son champ (`aria-describedby`).
- **Curseur de l'estimation** : une réglette de points et un carré braise à tirer.
- **Signature** : le mot Trame en police pixel géante, en pêche, dont la boîte s'arrête sur la ligne de base. Le renard se tient sur le m.
- **Illustrations et pictogrammes** : dessinés en pixel art avec ChatGPT (prompts dans `PROMPTS-VISUELS.md`), puis recalés par `outils/recaler.py`, qui retrouve la grille de chaque dessin et ramène ses teintes à la palette. Les fichiers font 1 px par case (`assets/illustrations/canevas/`, `assets/pictogrammes/pixel/`). Chaque image porte `--c`, son nombre de colonnes, et s'affiche à `--k` px la case, toujours un entier : 2 px (trait de 4), 3 px (trait de 6) ou 4 px (trait de 8). Étape 1 : 2 px, 3 px sur grand écran. Étape 3 : 4 px, comme le renard de l'étape 2. Boîte à fiches : 2, 3 puis 4 px selon la largeur. Pictogrammes : 2 px dans les fiches, 3 px dans « Pour qui ». Les dessins au trait d'avant restent dans `assets/illustrations/` et `assets/pictogrammes/`, sans être affichés.
- **Tableau des intégrations** (`.konnect`) : construit en HTML d'après le fond dessiné pour Canevas. Douze cases à une marche et à ombre pêche, reliées au symbole par des fils en points (carrés de 4 px, un sur deux). Six outils de chaque côté du symbole sur ordinateur ; le symbole en haut et quatre colonnes sur téléphone. Toutes les mesures sont des multiples de 4 px et le pas entre deux fils un multiple de 8 px, pour que les points se rejoignent. Les logos sont des marques : ils ne se pixelisent pas (`assets/integrations/`, découpés par `outils/logos.py`). Le libellé « Trame » est en police pixel, comme la signature.
- **Image de partage** (`assets/partage.png`, 1200 × 630) : canevas de points, titre en Archivo, renard assis à droite, d'après la bannière dessinée pour Canevas. Gabarit `outils/partage.html`, capture par `outils/partage.mjs`.

## Do's and Don'ts

- **À faire :**
  - mesurer en multiples de 4 px ;
  - afficher le renard à une taille où son trait vaut 4, 6 ou 8 px (`--rs` de 1, 1,5 ou 2) ;
  - garder la police pixel courte : un libellé, un chiffre, une phrase du renard ;
  - faire parler le renard pour le produit : une réponse, sa source, ou la personne à qui demander ;
  - garder la braise rare.
- **À éviter :**
  - tout arrondi, tout flou, tout dégradé, le verre ;
  - les pixels décoratifs hors des coins et du bord de clôture prévus (poussières, traînées, coin à chaque section) : ailleurs, le pixel porte un signe, un chiffre, une lettre ou le renard ;
  - un bord en pixels ailleurs qu'en haut d'une clôture en braise ; un coin derrière du texte ; un trait d'encre qui cerne un coin ;
  - le renard dans une fiche à pictogramme ;
  - la police pixel à une taille qui n'est pas un multiple de `--px1` ;
  - redessiner le renard ou lui inventer une pose : toute nouvelle pose vient d'une planche fournie ;
  - une illustration au trait lisse à côté du renard, ou un dessin en cases affiché à une taille où ses cases ne sont pas entières (sur ordinateur) ;
  - pixeliser le logo d'un outil tiers ;
  - plusieurs animations concurrentes : le fil est le seul mouvement lié au défilement, la frappe de la bulle le seul au chargement.
- **Écart assumé :** le livre de l'étape 1 est dessiné plus fin que la carte de l'étape 3. À côté du renard et de la carte (trait de 8 px), son trait fait 4 px, 6 px sur grand écran. Un livre redessiné en plus gros pixels (une trentaine de cases de large) réglerait l'écart.
