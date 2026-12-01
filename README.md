# Trame · site

Site de Trame : accueil, cas d'usage et tarifs. HTML, CSS et JavaScript statiques, sans dépendance ni service tiers chargé.

C'est le site de Trame. Il remplace l'ancienne landing Trame (`trame-landing`), dont l'adresse redirige désormais ici. Il est séparé de l'application : on ne se connecte pas sur le site.

En ligne : https://balthaduchaffaut-dotcom.github.io/trame-site/ (page `noindex`). Aperçu local :

```bash
python3 -m http.server 8767 --directory .
```

## Pages

| Fichier | Contenu |
|---|---|
| `index.html` | Accueil (repris de la landing Trame), formulaire d'inscription, mentions légales et confidentialité. |
| `cas-usage.html` | Cas d'usage : six moments de l'arrivant (Inès, alternante, personne inventée) et six situations d'entreprise, chacune avec ce que fait Trame et d'où il le sait. Ajoutée le 24 novembre 2026 après l'analyse de Weloom. |
| `tarifs.html` | Trois formules, estimation selon le nombre d'arrivées, questions fréquentes, bandeau démo. |
| `site.css`, `site.js` | Styles et comportements communs (menu des petits écrans, mesure, formulaire, estimation, démo, frappe de la bulle du hero). |

## Mise en page

Sur ordinateur, la scène du hero tient dans la hauteur de l'écran (tailles en `svh`, contrôlé à 1440×800, 1280×720 et 1024×768). Le tableau des intégrations est construit en HTML (`.konnect`) : six outils de chaque côté du symbole sur ordinateur, le symbole en haut et quatre colonnes sur mobile et tablette. Les logos viennent de « trame konnect » (`python3 outils/logos.py`).

## Direction « Canevas » (30 novembre 2026, branche `canevas`)

Le néo-brutalisme et le pixel du renard partagent une seule grille de 4 px. Le détail est dans `DESIGN.md`.

- **Une feuille de style** : `site.css`, réécrite. `pixel.css` et les perles de `assets/pixels/` ont disparu (il reste `drapeau.svg`, `bord-braise.svg` et quatre coins redessinés sur la grille).
- **Polices** : Archivo (variable, graisse et largeur) et Jersey 10 (police pixel, grasse), dans `assets/fonts/`, sous licence OFL (`assets/fonts/LICENCES.md`). DM Sans n'est plus chargée.
- **Pixels de bord** : trois sections ont un ou deux coins qui se défont en points (`assets/pixels/coin-*.svg`, `python3 outils/coins.py`), et le haut des clôtures en braise se défait en points (`assets/pixels/bord-braise.svg`, repris de la première maquette).
- **Hero** : la scène est construite en HTML (fenêtre « Ma première semaine », question, renard, bulle). L'illustration de l'ordinateur reste dans `assets/illustrations/` mais n'est plus affichée.
- **Illustrations et pictogrammes en pixel art** (1er décembre 2026) : dessinés avec ChatGPT à partir de `PROMPTS-VISUELS.md`, recalés sur leur grille par `outils/recaler.py`. `assets/illustrations/canevas/` contient les étapes 1 et 3 et « Quand quelqu'un part » ; `assets/pictogrammes/pixel/` les neuf pictogrammes (planche C). Les images sources sont à côté du dépôt, dans `../identite-et-design/illustrations-chatgpt/`. Les dessins au trait d'avant n'ont pas bougé.
- **Renard** : quatre poses de plus dans `assets/renard/` (`pointe`, `loupe`, `fiche`, `salue`), tirées de la seconde planche par `outils/poses.py`. Seule `salue` est affichée : le renard du formulaire se réveille quand l'inscription est envoyée.
- **Image de partage** : `assets/partage.png` (balises `og:image` des trois pages), refaite par `node outils/partage.mjs http://127.0.0.1:8767/`. Son adresse est celle du site en ligne : elle ne répond que lorsque cette version est publiée, et les aperçus de lien déjà mis en cache ailleurs peuvent mettre du temps à changer.
- **Le renard** : sprites inchangés dans `assets/renard/`. Sa taille se règle par `--rs` (voir `DESIGN.md`).

## Deux versions du site

Le site existe en deux versions complètes. Une seule est en ligne à la fois.

| Version | Ce que c'est | Où elle est |
|---|---|---|
| **Néo-brutaliste de base** | Direction « Classeur » : traits d'encre, ombres franches, illustrations au trait. Ni pixels ni renard. | branche `sans-pixels`, étiquette `version-sans-pixels` |
| **Pixel et renard** | Direction « Canevas » : la même base tissée avec le pixel art, le renard en mascotte. | branche `canevas` |

**Laquelle est en ligne ?** Celle que nomme le dernier commit « En ligne : … » de `main` (`git fetch && git log -1 --grep='^En ligne' origin/main`). La version pixel et renard a été en ligne quelques heures le 1er décembre 2026 ; la version néo-brutaliste a été remise en ligne le même jour.

La branche `renard-pixels` garde le tout premier essai au renard (archive, remplacé par `canevas`).

GitHub Pages publie la branche `main`, qui ne sert qu'à cela : on travaille sur `canevas` ou sur `sans-pixels`, jamais sur `main`. Une correction de texte faite directement sur `main` disparaît du site à la bascule suivante : il faut la faire sur les deux branches de version. Changer de version en ligne, c'est donner à `main` le contenu de l'autre version, par un commit ordinaire (rien n'est effacé, l'historique garde tout). Depuis ce dossier :

```bash
# revenir à la version néo-brutaliste de base
git fetch && git checkout main && git pull && git read-tree -u --reset origin/sans-pixels && git commit -m "En ligne : version néo-brutaliste de base" && git push && git checkout canevas
```

```bash
# remettre en ligne la version pixel et renard (avec les derniers changements poussés sur canevas)
git fetch && git checkout main && git pull && git read-tree -u --reset origin/canevas && git commit -m "En ligne : version pixel et renard" && git push && git checkout canevas
```

L'étiquette `version-renard-pixel` marque le premier état complet de Canevas (30 novembre 2026), `version-sans-pixels` l'état figé de la version de base.

Le site se met à jour en une à deux minutes. Les deux étiquettes et la branche `canevas` ne se suppriment jamais.

## Sections ajoutées après l'analyse de Weloom (17 novembre 2026)

- **Vos données**, sous le hero : hébergement à Paris (Supabase et Vercel) et aucun entraînement d'IA sur les contenus, confirmés par l'équipe.
- **Comparatif** (`#comparatif`) : trois objections (« On a déjà ChatGPT / Notion / un LMS ») et un tableau ChatGPT, Notion, LMS, Trame. Les cases de Trame ne reprennent que ce que le site affirme déjà ; sur mobile, le tableau défile dans son cadre.
- **L'offre gratuite** dans la section Commencer : parti pris (le temps investi fait la qualité, pas la vitesse), ce que vous obtenez, ce que nous demandons, pour qui.

## Vérifier

Avec le site servi en local (`python3 -m http.server 8767 --directory .`) :

```bash
node outils/verifier.mjs http://127.0.0.1:8767/
node outils/mesurer.mjs http://127.0.0.1:8767/
```

Après toute modification de `site.css` ou de `site.js`, lancer `python3 outils/versionner.py` : il met dans les trois pages l'empreinte du contenu (`site.css?v=…`). Sans elle, un navigateur qui a gardé l'ancienne feuille de style l'applique à la nouvelle page, en particulier après une bascule entre les versions du site (c'est arrivé le 1er décembre 2026).

`verifier.mjs` contrôle, sur les trois pages, le débordement, la scène du hero, les visuels, le comparatif, le formulaire, l'absence de requête externe et d'erreur ; `mesurer.mjs` donne la hauteur de chaque section face à l'écran (Chrome requis).

## À renseigner (en haut de `site.js`)

- `ENDPOINT` : identifiant Formspree du formulaire d'inscription. Tant que `VOTRE_ID` reste en place, le formulaire affiche un message d'aperçu et n'envoie rien.
- `DEMO_URL` : lien de prise de rendez-vous (Calendly, Cal.com, Google Agenda…). Vide, les boutons « Réserver une démo » mènent au bandeau Démo, qui invite à écrire à l'adresse de contact.
- `PRICE_PER_ARRIVAL` : prix par recrue accueillie, en euros HT. `null` : l'estimation affiche « N × prix par recrue ». Remplacer aussi « XX € » dans la formule Équipe de `tarifs.html`.
- `FREE_ARRIVALS` : nombre d'arrivées offertes (2).

## Tarifs : choix à valider

Le modèle retenu : à l'usage, par recrue accueillie, les deux premières offertes, plus une démo. Le reste a été décidé pour le prototype et reste à confirmer :

- prix affichés hors taxes, TVA en sus (usage B2B) ;
- facturation mensuelle selon les arrivées du mois, « un mois sans arrivée ne coûte rien » (pas d'abonnement fixe) ;
- une arrivée compte une fois, quelle que soit la durée de son parcours ; stagiaires, alternants, CDD et CDI comptent pareil ;
- formule Entreprise sur devis : prix adapté au volume, facturation annuelle possible, déploiement préparé avec le client ;
- au-delà de 60 arrivées par an, l'estimation oriente vers la formule Entreprise.

## Mesure

Mêmes points d'intégration que la landing : chaque événement est poussé dans `window.dataLayer` s'il existe, diffusé en `CustomEvent('landing:track')` et gardé dans `window.__landingEvents`. Chaque événement porte `site: 'trame'` et `page` (`accueil`, `tarifs`). Ajouter `?debug-track` à l'URL pour les voir dans la console.

| Événement | Quand | Paramètres |
|---|---|---|
| `page_view` | chargement d'une page | — |
| `signup_cta_click` | clic sur « Commencer gratuitement » | `placement` : `nav`, `hero`, `integrations`, `footer`, `tarifs-haut`, `tarifs-bas`, `cas-usage-bas`, `cas-usage-intercalaire` |
| `plan_cta_click` | clic sur le bouton d'une formule | `plan` : `decouverte`, `equipe`, `entreprise` |
| `demo_click` | clic sur « Réserver une démo » | `placement`, `configured` (lien renseigné ou non) |
| `estimator_use` | première utilisation de l'estimation | — |
| `estimator_value` | valeur choisie, au relâchement | `arrivals` |
| `signup_form_start` | première saisie dans le formulaire | — |
| `signup_form_error` | erreur | `error_type` : `invalid_email`, `missing_consent`, `endpoint_not_configured`, `server` (+ `http_status`), `network` |
| `signup_form_success` | envoi accepté | — |

## Encore à compléter

- Mentions légales : identité de l'éditeur (retirée pour l'instant, obligatoire avant une diffusion publique), adresse, directeur de la publication, hébergeur (GitHub, Inc. pour GitHub Pages).
- Confidentialité : identité du responsable du traitement (retirée pour l'instant, exigée par le RGPD).
- Confidentialité : date, prestataires et transferts hors UE.
- Adresse de contact : `contact@votre-domaine.fr` partout.
- Promesses à confirmer côté produit : « Vos compétences et vos données restent chez vous », les intégrations du visuel, les chiffres de l'accueil (sources à préciser).

## Publication

Dépôt public `balthaduchaffaut-dotcom/trame-site`, publié par GitHub Pages depuis `main` (racine). Chaque poussée sur `main` met le site à jour en une à deux minutes.
