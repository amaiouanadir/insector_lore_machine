# Cindertom → Cindertomex

_FEU · Magique · Les Attiseurs · Été · Espèce réelle : coccinelle à sept points (*Coccinella septempunctata*) · Modèle : FAIT (tripo_export/cindertom/)_
<!-- model: done -->

> **Verbe :** fait pleuvoir le feu de loin avec son sceptre.
> **Pitch :** un petit lanceur de feu lumineux qui n'a jamais dormi un seul hiver.

Note (2026-11) : l'équipe a remis Cindertom comme coccinelle mage de feu (« Mage Ardent »), avec son ancien kit et *Météore* en SA3. Le kit ci-dessous est celui des données du jeu.

## Histoire
- **Personnalité (3 mots) :** lumineux, volontaire, agité.
- **Qui est-ce (≤80 mots) :** le petit préféré des Attiseurs. Cindertom est rouge comme un avertissement et joyeux comme une lanterne, et les enfants de la route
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

## Évolution : Cindertomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée. Une fièvre qui ne tombe jamais ; un feu assez grand pour appeler une étoile filante, sans repos pour le refroidir.
  - *Après le Tournant :* la chaleur qui réveille le printemps. Cindertomex allume les premiers feux du matin puis, enfin, dort.
- **Changement visuel :** à partir du modèle approuvé (aujourd'hui, Cindertomex emprunte le modèle de base dans le jeu, `model_from`).
  - Majeur : l'orbe du sceptre se couronne d'un anneau de pétales de braise.
  - Secondaires : les sept points des élytres brillent doucement comme des braises ; deux antennes plus longues et plus fines.
  - Conservé : le visage et les yeux, les élytres rouges, la famille de palette.
- **Changement de kit :** SA3 *Météore* : le sceptre se lève et tout un après-midi d'été en réserve tombe du ciel d'un coup.

## Modèle (approuvé : tripo_export/cindertom/)
Décrit d'après les notes d'intégration de l'équipe (commit b812c91e et suivants) ; **vérifié sur toutes les vues** de `tripo_export/` (face le 2026-11-07 ; dos, côtés et accessoires le 2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Un petit lanceur de sorts volontaire ; une lanterne qu'on veut protéger |
| Silhouette | Petite et fine ; élytres rouges rigides ; un sceptre tenu dans le poing droit, au milieu du manche |
| 3 marqueurs d'espèce | Élytres rouges à points noirs ; antennes courtes ; petite calotte noire sur un visage clair |
| Organe ou objet emblématique | Un sceptre séparé surmonté d'un orbe (le point de lancer, `Socket_Orb`) |
| Geste de personnalité | Au repos : tient le sceptre droit, réchauffe sa main libre près de l'orbe. Petit geste : incline la tête vers les bruits lointains |
| Palette | Dominante rouge et noir (élytres, calotte) / secondaire crème (visage, manchons des bras) / accent ambre-feu (orbe) |
| Vue de face (2026-11-07) | Conforme : élytres rouges à points ouverts autour du corps, accents dorés, visage et membres crème. Sceptre (`tripo_export/cindertom/sceptre/`) : un orbe ambre tenu par des pétales de flamme rouges et des griffes dorées, un manche brun, une pointe dorée au pied |
| Comment l'histoire l'explique | Le sceptre est le sceptre de foyer des Attiseurs et son orbe la braise gardée ; les élytres restent entrouverts pour laisser sortir la chaleur |

## Attaques
Données du jeu (`mage_fire` / `mage_fire_ex`, Mage Ardent). Les noms déjà donnés par l'équipe sont gardés ; l'attaque de base générique reçoit une proposition de nom. Aucun chiffre ne change.

| Emplacement | Actuel (données) | Nom (EN / FR) | Dans l'histoire | Mécanique |
|---|---|---|---|---|
| Base | Attaque de base (13 dég.) | Ember Flick / Pichenette de braise (nom proposé) | Une petite étincelle lancée du sceptre | Portée 1–2, diagonale autorisée |
| SA1 | Boule de feu (16 dég.) | Fireball / Boule de feu | Une boule de feu lobée depuis l'orbe | Zone (croix de 5 cases), portée 1–3 ; marque les 5 cases de Feu |
| SA2 | Embrasement (24 dég.) | Kindling / Embrasement | Choisit une cible et l'enflamme, doucement, obstinément | Cible libre, portée 1–3, Brûlure (3 tours) |
| SA3 (évoluée) | Météore (34 dég.) | Meteor / Météore | Un après-midi gardé en réserve, qui tombe en étoile brûlante loin de ses pieds | Zone, portée 2–4 |
| Passif | Pyromane | Fever / Fièvre (nom proposé ; nom des données : Pyromane) | Son feu ne refroidit pas ; Cindertom n'a jamais appris | Les Brûlures infligées durent 1 tour de plus (aussi celle de la réaction Combustion) |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Sept points : un à la jonction des élytres, trois de chaque côté. Le motif noir et orange voyant est une couleur d'avertissement (aposématique). Les adultes se rassemblent en groupes pour hiverner, attirés par une phéromone. Source : Wikipédia (en), *Coccinella septempunctata* (consultée le 2026-11-01, fiche retirée).
  - Écarté : détails des ailes postérieures (non vérifiés).
- **Mise à jour de l'équipe (2026-11) :** Coccimage (nom de travail) devient officiellement Cindertom, titre « Mage Ardent », nouveau modèle Tripo au sceptre (l'ancien modèle de crabe de lave passe au monstre PvE `monster_cindertom`).
  La vue `tripo_export/cocci_mage/` est remplacée par `tripo_export/cindertom/`. Le kit est celui de Cindertom V5, avec Météore repris à Bombardotom. Notre ancienne proposition de SA3 (Éclat d'avertissement) est abandonnée.
- **Modèle vs DA v0.3 (pour mémoire) :** le sceptre est un outil séparé (autorisé). Élytres et manchons crème : à vérifier sur les vues. La disposition des points n'a pas été comparée au vrai motif 3 + 3 + 1.
- **Pistes de synergie (Phase 3, voir 04-synergies) :** la croix de marques de Feu de Boule de feu prépare la chaîne de même élément FEU (Pyrotom, Jabatom) et Vapeur pour les alliés Eau et Vent ; Pyromane prolonge Combustion.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (N1) : « Compte chaque braise lancée. N'a jamais raté un compte. »
  - Texte de carte (N2) : « C'était comment, dormir ? »
  - Relique (N5, ≤140) : « Une petite carapace rouge, pressée entre deux pages. Repliée, comme pour le froid. »
- **Questions ouvertes :** l'acte de Glace doit-il montrer Cindertom face à une grappe de coccinelles endormies (événement unique) ? Jabatom apprend-il un jour que sa lignée a remplacé celle de Cindertom ?
