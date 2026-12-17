# Lustratom → Lustratomex

_EAU · Soutien · Les Marais · Printemps · Espèce réelle : éphémère (Ephemeroptera) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** nettoie ce qui est empoisonné.
> **Pitch :** le purificateur : là où il vit, l'eau est claire.

## Histoire
- **Personnalité (3 mots) :** tendre, pressé, lumineux.
- **Qui ils sont (≤80 mots) :** le Purificateur des Eaux : un insecte mince et pâle, aux longs filaments de queue, toujours un peu trop
  affairé, comme s'il devait être quelque part avant ce soir. Il va d'étang en étang pour mettre de l'ordre : une flaque empoisonnée, une
  source souillée, la maladie d'un ami. Il ne mange ni ne boit, et personne ne l'a jamais vu se reposer. Les insectes des Marais lui font
  une confiance totale, et il ne dit jamais pourquoi il est si pressé. Là où Lustratom reste un moment, l'eau devient claire comme du verre.
- **Motivation :** laisser chaque eau propre avant la fin du jour. **Peur :** la journée qui finit avec quelque chose d'inachevé.
- **Relations :**
  - **Bullatom :** elle garde ce que Lustratom nettoie. Les deux moitiés d'une même coupe.
  - **Aerotom** (Vestige du Givre) : une libellule. Les années de nymphe de Lustratom se sont passées dans une eau que les nymphes de libellule chassent aussi : de vieux voisins méfiants.
  - **Sillatom :** l'autre volant de l'étang ; il danse au-dessus de l'eau que Lustratom nettoie, sans jamais se poser.
  - **Les Invités :** on n'a jamais offert de miel à Lustratom. Il n'a aucun moyen de le prendre.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Un éphémère adulte vit un jour, et toute son espèce s'envole le même soir pour que personne ne danse seul. Sous le Long Été, il n'y a
plus de tel soir : les nymphes attendent des années dans la vase sans saison pour monter. Lustratom est celui qui est monté quand même,
seul. Son eau claire n'est pas la santé. Rien n'y meurt, donc rien ne s'y décompose : elle est aussi immaculée que la Cité Vide. Il
n'est pas né pressé. Il a peur d'être le dernier à monter.

## Évolution : Lustratomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée étire le jour en quelque chose qui ne finit jamais. Sa vie d'adulte devrait s'achever au
    crépuscule, et il ne peut jamais se poser : toujours un autre étang, toujours un de plus.
  - *Après le Tournant :* un jour parfait, offert librement. Il monte avec tout l'essaim un soir de printemps et danse enfin.
- **Changement visuel :**
  - Majeur : les ailes grandissent et s'élargissent, avec de grandes nervures peintes en texture (pas de géométrie en plus).
  - Secondaires : les filaments de queue s'allongent en s'effilant proprement ; le sceptre de roseau reçoit une pointe taillée en perle.
- **Changement de kit :** Compétence 3 *Jet purifiant* : toute l'eau qu'il a jamais nettoyée, d'un seul coup.

## Modèle (approuvé : nadir/tripo_export/lustratom/)
Décrit d'après les notes d'intégration de l'équipe (commits f290f2d2, a1759850, c6bf2c41, 06a051c6, le guide Tripo §14 et `nadir/tripo_export/lustratom/INSTRUCTIONS_CLAUDE_CODE_4_AILES.md`) ; **vérifié sur toutes les vues** de `nadir/tripo_export/` (face le 2026-11-07 ; dos, côtés et accessoires le 2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Éphémère humanoïde, grande, avec un sceptre, jambes rapprochées, marche étroite ; taille 1,15 |
| Marqueurs d'espèce | **Quatre ailes** faites en code : deux grandes en haut, deux petites en bas, en miroir, attachées aux omoplates ; deux filaments de queue ; antennes |
| Organe ou objet emblématique | Un sceptre séparé (`nadir/tripo_export/lustratom/07_SCEPTRE_SEUL.png`) : manche pâle, tête en feuille crème et or avec un cristal cyan, un ruban cyan, un cristal au pied |
| Palette | Corps aux couleurs du concept : bleu royal assombri vers le marine, blancs plafonnés, cyan lumineux (yeux, poitrine, spirales, abdomen, cristaux), finition brillante. Ailes : nacre / glacier / turquoise, nervures peintes, fin contour noir |
| Par rapport au brief | **Quatre ailes au lieu d'une par côté** : la commande d'ailes de l'équipe le dit explicitement (elle prime sur la fiche). La palette est plus sombre que le brief (blanc nacré / aqua pâle) |

Modèle vs DA v0.3 (pour mémoire) : les notes de rig animent une **jupe**. La vue de côté confirme des plaques de hanche évasées sur un abdomen rond et annelé, pas une jupe ; deux longs filaments caudaux traînent derrière. Les quatre ailes sont une référence séparée (`lustratom_4_ailes_reference.png` : deux grandes en haut, deux petites en bas, bleu pâle à turquoise, nervures blanches). L'ancien modèle à huit pattes est gardé pour le PvE (`monster_lustratom`).

La forme évoluée emprunte le modèle de base (`model_from` dans les données) ; pas encore de modèle évolué à part.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Sceptre Tap / Tape du sceptre (nom proposé) | Niv. 1 | Un léger contact du roseau | 13 dégâts, portée 1–2, diagonales permises, marque la case |
| 1 | Clean Pour / Eau purifiante | Niv. 1 | Une coupe d'eau claire versée sur un ami : elle lave ses maux et l'affermit | Portée 0–3, Ténacité 1, retire les statuts négatifs |
| 2 | Rising Tide / Marée vive | Niv. 10 · recharge 1 | Une vague rapide qui pique les ennemis et les fatigue | 13 dégâts, zone en croix, portée 1–3, Affaibli 1 |
| 3 | Purifying Jet / Jet purifiant | Niv. 20 (évolué) · recharge 1 | Toute l'eau claire qu'il a jamais faite | 23 dégâts, portée 1–3, +25 % contre Affaibli |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les éphémères adultes ont des pièces buccales non fonctionnelles et ne se nourrissent pas ; leur vie d'adulte est très brève (certaines femelles moins de cinq minutes ; couramment quelques heures à deux jours). Source : [Wikipedia, Mayfly](https://en.wikipedia.org/wiki/Mayfly).
  - Le stade nymphal aquatique dure de quelques mois à plusieurs années ; la présence de nymphes indique une eau propre et bien oxygénée (biosurveillance) (même source).
  - Les populations émergent souvent toutes ensemble, et les mâles forment des essaims de danse nuptiale au-dessus de l'eau (même source).
  - Le stade ailé pré-adulte (subimago) est une vraie mue supplémentaire (même source) : lien possible pour une évolution (« la seconde peau »).
  - Les nymphes de libellule sont des prédateurs aquatiques d'autres larves d'insectes, dont les nymphes d'éphémères. Source : [Wikipedia, Dragonfly](https://en.wikipedia.org/wiki/Dragonfly).
  - **Écarté :** le nombre exact de filaments (2 ou 3 selon l'espèce) ; 2 est un choix de production pour la symétrie.
- **Repris de la fiche précédente :** tout le lore, la vérité cachée, l'évolution, le sens du kit. Mis à jour : noms retirés remplacés (Bullatom pour Hydratom), lien Libellule des marais remplacé par Aerotom, brief reformaté (modèle le plus proche, vues à livrer).
- **Pistes de synergie (Phase 3) :** purification et immunité au Poison : la réponse des Marais à la ligne de poison d'Herbatom ; partenaire des courants de Bullatom.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (N3) : « N'a pas de bouche. N'a jamais eu faim. Est toujours, on ne sait pourquoi, pressé. »
  - Flavor de carte (N2) : « Rien ne pourrit dans son eau. N'est-ce pas étrange ? »
- **Questions ouvertes :** utiliser l'émergence réelle « un soir, tous ensemble » comme scène d'essaim d'après l'histoire ? Sceptre en roseau ou en plume ?
