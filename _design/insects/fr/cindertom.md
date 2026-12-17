# Cindertom
_FEU · Magique · Les Attiseurs · Été · Espèce réelle : coccinelle à sept points (*Coccinella septempunctata*) · Modèle : FAIT (nadir/tripo_export/cindertom/)_
<!-- model: done -->

> **Verbe :** fait pleuvoir le feu de loin avec son sceptre.
> **Pitch :** un petit lanceur de feu lumineux qui n'a jamais dormi un seul hiver.

Note (2026-11) : l'équipe a remis Cindertom comme coccinelle mage de feu (« Mage Ardent »), avec son ancien kit et *Météore* en dernière compétence. Le kit ci-dessous est celui des données du jeu.

## Histoire
- **Personnalité (3 mots) :** lumineux, volontaire, agité.
- **Qui est-il :** le petit préféré des Attiseurs. Cindertom est rouge comme un avertissement et joyeux comme une lanterne, et les enfants de la route
  lui demandent d'allumer leurs feux du soir. Cindertom porte un sceptre de foyer surmonté d'un orbe : une tradition des Attiseurs, où une braise de la route de la Fournaise
  est gardée vivante dans l'orbe, pour que chaque campement du chemin s'allume à la même flamme. Cindertom en détache des braises en arcs hauts et jolis
  et compte combien tombent là où c'était prévu.
- **Motivation :** être utile aux grands Attiseurs et garder chaque foyer allumé. **Peur :** être celui dont le feu s'éteint. Cindertom ne s'accorde jamais assez de repos pour le découvrir.
- **Relations :**
  - **Pyrotom :** le grand frère qui marche devant pour que Cindertom puisse lancer depuis l'arrière.
  - **Bombardotom :** le bricoleur de la route, qui entretient son sceptre et jure que chaque réparation le rend « plus bruyant ».
  - **Jabatom :** la grande coccinelle venue de loin. Cindertom est la native de cette route, et traite le nouveau venu comme de la famille ; Jabatom est étrangement prudent avec Cindertom.
  - **Le Chœur :** le chant du soir des cigales fatiguées donne à Cindertom une drôle de somnolence, sans qu'il comprenne pourquoi.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les vraies coccinelles passent l'hiver endormies en grappes, rassemblées par une odeur commune. Les coccinelles de Cindertom ne le font plus depuis des siècles : le miel des Invités
les garde éveillées et nourries, si bien qu'elles brûlent d'une petite fièvre constante. Cindertom est trop jeune pour savoir que le sommeil leur a jamais appartenu. La fatigue lui est inconnue : Cindertom a oublié ce qu'est le repos.
Son rouge vif est une couleur d'avertissement, et l'avertissement a été pris pour une fanfaronnade. La braise du sceptre est la même fièvre, dans un orbe : il faut la nourrir, et c'est du même miel.

**Si l'Année tourne :** la chaleur qui réveille le printemps. Cindertom allume les premiers feux du matin puis, enfin, dort.

## Modèle (approuvé : nadir/tripo_export/cindertom/)
Décrit d'après les notes d'intégration de l'équipe (commit b812c91e et suivants) ; **vérifié sur toutes les vues** de `nadir/tripo_export/` (face le 2026-11-07 ; dos, côtés et accessoires le 2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Un petit lanceur de sorts volontaire ; une lanterne qu'on veut protéger |
| Silhouette | Petite et fine ; élytres rouges rigides ; un sceptre tenu dans le poing droit, au milieu du manche |
| 3 marqueurs d'espèce | Élytres rouges à points noirs ; antennes courtes ; petite calotte noire sur un visage clair |
| Organe ou objet emblématique | Un sceptre séparé surmonté d'un orbe (le point de lancer, `Socket_Orb`) |
| Geste de personnalité | Au repos : tient le sceptre droit, réchauffe sa main libre près de l'orbe. Petit geste : incline la tête vers les bruits lointains |
| Palette | Dominante rouge et noir (élytres, calotte) / secondaire crème (visage, manchons des bras) / accent ambre-feu (orbe) |
| Vue de face (2026-11-07) | Conforme : élytres rouges à points ouverts autour du corps, accents dorés, visage et membres crème. Sceptre (`nadir/tripo_export/cindertom/sceptre/`) : un orbe ambre tenu par des pétales de flamme rouges et des griffes dorées, un manche brun, une pointe dorée au pied |
| Comment l'histoire l'explique | Le sceptre est le sceptre de foyer des Attiseurs et son orbe la braise gardée ; les élytres restent entrouverts pour laisser sortir la chaleur |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Ember Flick / Pichenette de braise *(nom proposé)* | Niv. 1 | Une petite étincelle lancée du sceptre | 17 dégâts, portée 1–2, marque les cases touchées |
| 1 | Fireball / Boule de feu | Niv. 1 | Une boule de feu lobée depuis l'orbe | 13 dégâts, portée 1–3, Brûlure 2, marque les cases touchées |
| 2 | Kindling / Embrasement | Niv. 10 · recharge 1 | Choisit une cible et l'enflamme, doucement, obstinément | 23 dégâts, zone en croix, portée 1–3, marque les cases touchées |
| 3 | Meteor / Météore | Niv. 20 · recharge 2 | Un après-midi gardé en réserve, qui tombe en étoile brûlante loin de ses pieds | 23 dégâts, zone 3×3, portée 2–4, Brûlure 2, +25 % contre Brûlure, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Sept points : un à la jonction des élytres, trois de chaque côté. Le motif noir et orange voyant est une couleur d'avertissement (aposématique). Les adultes se rassemblent en groupes pour hiverner, attirés par une phéromone. Source : Wikipédia (en), *Coccinella septempunctata* (consultée le 2026-11-01, fiche retirée).
  - Écarté : détails des ailes postérieures (non vérifiés).
- **Mise à jour de l'équipe (2026-11) :** Coccimage (nom de travail) devient officiellement Cindertom, titre « Mage Ardent », nouveau modèle Tripo au sceptre (l'ancien modèle de crabe de lave passe au monstre PvE `monster_cindertom`).
  La vue `nadir/tripo_export/cocci_mage/` est remplacée par `nadir/tripo_export/cindertom/`. Le kit est celui de Cindertom V5, avec Météore repris à Bombardotom. Notre ancienne proposition de SA3 (Éclat d'avertissement) est abandonnée.
- **Modèle vs DA v0.3 (pour mémoire) :** le sceptre est un outil séparé (autorisé). Élytres et manchons crème : à vérifier sur les vues. La disposition des points n'a pas été comparée au vrai motif 3 + 3 + 1.
- **Pistes de synergie (Phase 3, voir 04-synergies) :** la croix de marques de Feu de Boule de feu prépare la chaîne de même élément FEU (Pyrotom, Jabatom) et Vapeur pour les alliés Eau et Vent ; Pyromane prolonge Combustion.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C1) : « Compte chaque braise lancée. N'a jamais raté un compte. »
  - Texte de carte (C2) : « C'était comment, dormir ? »
  - Relique (C5, ≤140) : « Une petite carapace rouge, pressée entre deux pages. Repliée, comme pour le froid. »
- **Questions ouvertes :** l'acte de Glace doit-il montrer Cindertom face à une grappe de coccinelles endormies (événement unique) ? Jabatom apprend-il un jour que sa lignée a remplacé celle de Cindertom ?
