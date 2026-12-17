# Herbatom
_PLANTE · Contrôleur · Les Marais · Printemps · Espèce réelle : charançon (Curculionidae) · Modèle : FAIT (nadir/tripo_export/herbatom/)_
<!-- model: done -->

> **Verbe :** brasse la rage pour ses amis, le poison pour ses ennemis.
> **Pitch :** l'herboriste dont les remèdes rendent les amis furieux et les ennemis malades.

## Histoire
- **Personnalité (3 mots) :** pointilleux, généreux, cachottier.
- **Qui est-il :** l'Herboriste de la Fiole Verte : un charançon feuillu, vert et crème, au long museau recourbé, aux antennes
  terminées par des feuilles et à la grande fiole de verre vert sur le dos, toujours en train de bouillonner. Des sacoches d'herbes
  séchées et une rangée de petites fioles pendent à son côté. Il prépare pour qui le demande, et chaque remède est un peu plus fort
  que prévu. Les amis repartent pleins de hargne. Les ennemis repartent verts. Il dit au revoir avec une feuille.
- **Motivation :** trouver le remède qui répare tout. **Peur :** un patient qui ne revient jamais ; une fiole vide.
- **Relations :**
  - **Lustratom :** le seul qu'il ne puisse empoisonner, et celui qui nettoie discrètement après ses mixtures.
  - **Spinotom :** un buisson qui n'en est pas un ; Herbatom essaie d'en prendre une bouture depuis des années.
  - **Phyllatom :** la mante-feuille emploie sa sève collante. Herbatom la vend et ne pose pas de questions.
  - **Les Invités :** ses meilleurs clients. Ils apportent du miel « pour le goût ».

## Vérité cachée (secret : jamais montrée directement aux joueurs)
L'élixir de fureur d'Herbatom contient quelque chose de sucré. Un Invité lui en a offert la recette : ajouter une goutte de miel, et
le buveur ne ressent ni peur ni fatigue, un temps. Ça marche. Mais cela presse celui qui boit, et il ne s'arrête plus vraiment.
Herbatom n'a jamais goûté sa propre préparation, et ignore que cette douceur est la raison pour laquelle ses amis reviennent.

**Si l'Année tourne :** il n'y a plus de miel sur l'étagère. Herbatom apprend des remèdes qui ne font que soigner, préparés à la bonne saison.

## Modèle (approuvé : nadir/tripo_export/herbatom/)
| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Un herboriste de village aimable, un peu tatillon |
| Silhouette | Rond et droit, surmonté d'une grande fiole bombée derrière la tête et de deux antennes à feuilles ; le long museau balaie vers le bas comme un crochet |
| 3 marqueurs d'espèce | Long rostre (museau) recourbé ; antennes qui partent du museau et se terminent par des feuilles ; corps rond de charançon, dos à plaques |
| Organe ou objet emblématique | La grande fiole de verre vert sur le dos ; fioles de potion (vert et rouge) sur le côté et sacoches dans le dos |
| Geste de personnalité | Repos : la fiole bouillonne et les feuilles des antennes frémissent. Petit geste : il cogne une fiole contre son oreille et hoche la tête |
| Palette | Dominante vert feuille, secondaire crème et liserés dorés, accent cuir brun et lueur vive rouge et verte des fioles |
| Comment l'histoire l'explique | Le museau est le vrai outil du charançon : il goûte et perce. La fiole est son alambic. Sacoches et fioles sont son métier, gardées au côté pour avoir les herbes sous la main |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Snout Knock / Coup de rostre *(nom proposé)* | Niv. 1 | Un petit coup du long rostre | 13 dégâts, portée 1–2, marque les cases touchées |
| 1 | Fury Elixir / Élixir de fureur | Niv. 1 · recharge 1 | Une fiole de fureur tendue à qui en a besoin | Portée 0–3, Rage 1 |
| 2 | Toxic Decoction / Décoction toxique | Niv. 10 · recharge 1 | Une mixture verte lancée sur un ennemi | 17 dégâts, zone en croix, portée 1–3, Poison 2, marque les cases touchées |
| 3 | Pollen Swarm / Nuée de pollen | Niv. 20 · recharge 2 | La fiole s'ouvre et le pollen s'échappe | 13 dégâts, zone 3×3, portée 1–3, Poison 2, Fragilisé 1, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les charançons (Curculionidae) ont un long rostre dont l'extrémité porte les pièces buccales ; les femelles s'en servent pour percer plantes, graines et noix afin d'y pondre ; les larves se nourrissent à l'intérieur. Les antennes sont coudées et à massue, fixées sur le rostre. Source : [Wikipedia, Weevil](https://en.wikipedia.org/wiki/Weevil).
  - Famille d'insectes parmi les plus nombreuses ; beaucoup sont spécialisés sur des plantes (accroche « herboriste »).
- **Modèle vs DA v0.3 :** ceinture, sacoches et fioles = accessoires qui se lisent comme du pseudo-vêtement ; le feuillage se lit en partie comme une cape de feuilles ; la fiole est soudée au dos (non séparée) ; le long museau cache toute bouche (OK). Noté, modèle approuvé, rien à corriger.
- **Repris de l'ancienne fiche Phytotom :** seulement le rôle de contrôleur plante des Marais et un lien de poison avec Lustratom. Tout le reste est nouveau.
- **Pistes de synergie (Phase 3) :** Rage sur un gros frappeur (Jabatom, Pyrotom) avec Curée ; Poison et Affaibli préparent l'équipe physique ; la purification de Lustratom retire les maux des alliés après la compétence 3.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C4) : « Son meilleur remède demande une goutte de sucré. Il n'a jamais demandé pourquoi. »
  - Texte de carte (C2) : « Un peu sucré. Un peu violent. »
- **Questions ouvertes :** sens exact de Rage (action forcée) et de Fureur : confirmer la formulation avec le responsable du code avant tout texte joueur.
