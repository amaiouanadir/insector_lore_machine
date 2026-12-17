# Frimatom
_GLACE · Contrôleur · Les Hors-Saison · Hiver · Espèce réelle : cigale périodique (*Magicicada*) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** ralentit tout le combat avec son chant.
> **Pitch :** le chanteur en fuite du Chœur, qui gèle au bord de l'hiver.

## Histoire
- **Personnalité (3 mots) :** timide, hanté, doux.
- **Qui est-elle :** une cigale pâle qui vit seule au bord de la glace. Elle ne chante que la nuit, très bas, pour personne.
  Les autres insectes la trouvent sombre et un peu étrange : les cigales appartiennent à l'été, alors pourquoi celle-ci se cache-t-elle dans le froid ?
  Elle répond aux questions par des questions et écoute plus qu'elle ne parle. Quand le chant du soir du Chœur dérive vers le nord,
  Frimatom s'arrête et reste très immobile.
- **Désir :** être pardonnée, et voir le chant finir. **Peur :** être retrouvée par le Chœur, et chanter de nouveau.
- **Relations :**
  - **Le Chœur :** son propre chœur, qu'elle a abandonné.
  - **Givrotom :** la chenille qui l'a abritée dans la neige. Sa seule amie.
  - **Le Gardien de l'Hiver** (boss de la Glace) : Frimatom le connaît et se cache de lui.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Frimatom chantait dans le Chœur qui a arrêté l'année. Elle était de la couvée du Pacte et a chanté dès le premier soir : cent mille soirs. Puis, un soir, elle s'est tue. C'est la seule chanteuse
qui se soit jamais enfuie, et la seule à savoir encore ce que le Pacte a coûté : ses sœurs chantent toujours, mais ne gardent que le geste du chant. Chaque soir, Frimatom se répète l'histoire à voix basse, pour ne pas la perdre ; c'est le geste que son corps a gardé, jusqu'à ce qu'un nom le lui garde mieux. Elle a fui vers le froid, car c'est le seul endroit
où les Invités ne la suivront pas. Elle est le témoin clé de la Révélation (région de la Glace).

**Si l'Année tourne :** le chant peut enfin finir. Frimatom chante le dernier chant du Chœur, achevé, et n'a plus peur de lui.

## Modèle (approuvé : nadir/tripo_export/frimatom/)
Décrit d'après les notes d'intégration de l'équipe (commits d6d5fd0c, dc6ce623, b0f720c3 et le guide Tripo §13) ; **vérifié sur toutes les vues** de `nadir/tripo_export/` (face le 2026-11-07 ; dos, côtés et accessoires le 2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Cigale humanoïde qui tient un sceptre ; deux ailes rapprochées sur le dos |
| Marqueurs d'espèce | Deux ailes peintes d'un motif de givre (version « exacte » opaque, avec du volume) ; vue de face : tête large, plaques des cymbales côtelées et lumineuses sur les côtés de l'abdomen |
| Organe ou objet emblématique | Un sceptre séparé (`nadir/tripo_export/frimatom/sceptre/`) : un **diapason** de glace bleue, deux branches bordées de cristaux, un manche fin et une pointe au pied |
| Palette | Bleu et blanc avec un cyan lumineux (yeux, poitrine, cymbales) : conforme au brief (bleu ardoise / ivoire / cyan pâle) |
| Mouvement | Les ailes bougent au repos et dans chaque action (demande du propriétaire) |
| Par rapport au brief | Ailes réduites et rapprochées du dos après le retour du propriétaire, plus proches de « repliées en toit » |

Nouveau titre : **Mage du Givre** (avant : *Cigale du Givre*). Le titre ne nomme plus la cigale ; l'espèce reste dans la fiche. Modèle vs DA v0.3 (pour mémoire) : les notes de rig citent des épaulières ; sur les vues de dos et de côté, ce sont des plaques blanches pointues d'un seul tenant avec le corps, symétriques : elles se lisent comme sa chitine, pas comme une armure. L'aile est une pièce séparée à motif de givre (`Aile_Givre_*`), absente des vues du corps.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Tymbal Click / Claquement de cymbale *(nom proposé)* | Niv. 1 | Un claquement sec de ses tymbals | 13 dégâts, portée 1–2, marque les cases touchées |
| 1 | Rime Song / Chant du frimas | Niv. 1 | Une seule note glacée | 10 dégâts, portée 1–3, Engourdi 1, taxe de mana +1, marque les cases touchées |
| 2 | Winter Hush / Souffle polaire | Niv. 10 · recharge 1 | Une note si grave que l'air gèle. Renommée : « souffle » suggère une bouche | 17 dégâts, zone en croix, portée 1–3, Ralenti 2, marque les cases touchées |
| 3 | Winter Held Long / Hiver prolongé | Niv. 20 · recharge 3 | Le chant d'hiver que le Chœur n'a jamais chanté | 13 dégâts, zone 3×3, portée 1–3, Ralenti 2, gèle les Ralentis, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés :**
  - Les cigales périodiques vivent 13 ou 17 ans sous terre à l'état de larve, sortent toutes ensemble, et ne vivent que quelques semaines à l'âge adulte.
  - Les mâles chantent avec leurs cymbales, des membranes côtelées sur les côtés de l'abdomen, pas avec la bouche.
  - Sources : Williams et Simon 1995, *Annual Review of Entomology* ; ouvrages de référence courants.
- **Pistes de synergie (Phase 3) :**
  - Un contrôleur de Ralenti et de retard ; va avec les marques de glace durables de Cryotom.
  - Son passif « rester immobile » récompense une ligne arrière protégée (les cocons de Givrotom).
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C4) : « A chanté cent mille soirs. Puis, un soir, s'est tue. »
  - Texte de carte (C2) : « Elle ne chante jamais quand les autres chantent. »
- **Moment narratif :** sa capture est un moment de l'histoire dans la région de la Glace (bible §5).
