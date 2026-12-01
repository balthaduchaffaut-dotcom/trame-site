# Trame — contexte produit (site)

Rédigé à partir des deux briefs du commanditaire (premier draft V2, puis passage à Trame). Aucune interview supplémentaire : le commanditaire a demandé d'avancer sans nouvelle validation.

## Produit
Trame est une plateforme professionnelle de préparation des arrivées, d'accompagnement des recrues et de transmission des connaissances. Elle part des outils et documents de l'équipe, complète par un entretien guidé avec le manager, prépare avec l'IA un parcours d'arrivée, puis accompagne la recrue sur ses vraies tâches. Quand quelqu'un part, un entretien guidé verse son savoir dans la base de l'équipe.

Nom retenu pour ce draft. Disponibilité juridique, marque et domaines non vérifiés : ne rien affirmer à ce sujet.

## Publics
- Manager qui accueille (souvent dans une startup ou une PME qui recrute souvent, ou une équipe qui accueille stagiaires et alternants).
- Nouvel arrivant.
- Entreprise (RH, direction).

## Surface
Site marketing (accueil, tarifs), mode Persuade. Action principale : commencer gratuitement, deux arrivées offertes (formulaire e-mail + consentement) ; action secondaire : réserver une démo. Un clic sur un CTA n'est pas une inscription.

Le site est séparé de l'application : on ne s'y connecte pas. Aucun nom de membre de l'équipe ne doit apparaître pour l'instant (on dit « notre équipe »).

## Vérités à respecter
- Données (confirmé par l'équipe le 17 novembre 2026) : base et fichiers hébergés en France, sur des serveurs à Paris (Supabase et Vercel) ; les modèles d'IA utilisés ne s'entraînent pas sur les contenus des clients. Rien d'autre (chiffrement, RGPD outillé, SSO…) n'est affirmé.
- Offre gratuite : deux arrivées offertes. Ce qu'on demande : autant de documents que possible, et deux échanges de 30 minutes avec le manager (lancement, bilan). Parti pris : on ne promet pas la vitesse ; le temps investi se retrouve dans la qualité de l'accueil.
- Une mascotte, le renard (décision du 30 novembre 2026, qui remplace « pas de mascotte ») : il est l'assistant et parle pour le produit, dans des bulles. Il donne une réponse et sa source, ou dit à qui demander ; il ne promet rien que le produit ne fait pas. Les personnes restent le manager, la recrue, les collègues.
- Aucune fonctionnalité, preuve, client, chiffre ou promesse ajoutés. Les chiffres et promesses repris de la première landing ne sont pas vérifiés.
- Points, niveaux et durée ne prouvent pas l'autonomie réelle.
- Ton : chaleureux, concret, simple. Vouvoiement.

## Contraintes de marque
- Direction « Canevas » (voir DESIGN.md) : papier #FFFCF6, encre #232323, pêche #F6C3A7, abricot #FFF0E5, braise #A44023, secondaire #625B54. La palette ne change pas.
- Archivo pour les titres et le texte, Jersey 10 pour la voix pixel (30 novembre 2026 ; DM Sans, imposée par le premier brief, est abandonnée). Logo Trame validé (symbole T en relief + signature), dossier `trame-identite-retenue 2`, inchangé.
- Hero : une maquette du produit construite en HTML (la fenêtre « Ma première semaine » et le renard qui répond), à la place de l'illustration de l'ordinateur. Les exemples qu'elle montre (Camille, le modèle de compte rendu, le guide d'accueil) sont inventés pour l'illustration. Illustrations des étapes 1 et 3, de « Quand quelqu'un part » et neuf pictogrammes : en pixel art depuis le 1er décembre 2026, dessins au trait conservés. Le tableau des intégrations est construit en HTML, avec les logos des outils tels quels.
