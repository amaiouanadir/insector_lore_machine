# Frimatom → Frimatomex

_GLACE · Contrôleur · Les Derniers du Givre · Hiver · Espèce réelle : cigale périodique (*Magicicada*) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** ralentit tout le combat avec son chant.
> **Pitch :** le chanteur en fuite du Chœur, qui gèle au bord de l'hiver.

## Histoire
- **Personnalité (3 mots) :** timide, hanté, doux.
- **Qui est-ce :** une cigale pâle qui vit seule au bord de la glace. Elle ne chante que la nuit, très bas, pour personne.
  Les autres insectes la trouvent sombre et un peu étrange : les cigales appartiennent à l'été, alors pourquoi celle-ci se cache-t-elle dans le froid ?
  Elle répond aux questions par des questions et écoute plus qu'elle ne parle. Quand le chant du soir du Chœur dérive vers le nord,
  Frimatom s'arrête et reste très immobile.
- **Désir :** être pardonnée, et voir le chant finir. **Peur :** être retrouvée par le Chœur, et chanter de nouveau.
- **Relations :**
  - **Le Chœur :** son propre chœur, qu'elle a abandonné.
  - **Givrotom :** la chenille qui l'a abritée dans la neige. Sa seule amie.
  - **Le Gardien de l'Hiver** (boss de la Glace) : Frimatom le connaît et se cache de lui.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Frimatom chantait dans le Chœur qui a arrêté l'année. Elle a chanté neuf cents soirs. Puis, un soir, elle s'est tue. C'est la seule chanteuse
qui se soit jamais arrêtée, et la seule encore en vie à savoir exactement ce que le Pacte a coûté. Elle a fui vers le froid, car c'est le seul endroit
où les Invités ne la suivront pas. Elle est le témoin clé de la Révélation (région de la Glace).

## Évolution : Frimatomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée fêle sa voix. Son chant devient plus fort et plus froid, et chanter lui fait mal.
  - *Après le Tournant :* le chant peut enfin finir. Frimatomex chante le dernier chant du Chœur, achevé, et n'a plus peur de lui.
- **Changement visuel :**
  - Majeur : les ailes portent de grands motifs de givre, peints dans la texture (pas de géométrie ajoutée).
  - Secondaires : le bâton-diapason se ramifie en une fourche plus large ; la posture se redresse, plus assurée.
- **Changement de kit :** Compétence 3 *Hiver prolongé* : le chant d'hiver que le Chœur n'a jamais eu le droit de chanter.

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

La forme évoluée emprunte le modèle de base (`model_from` dans les données) ; pas encore de modèle évolué à part.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Tymbal Click / Claquement de cymbale | Niv. 1 | Un claquement sec de ses tymbals | 13 dégâts, portée 1–2, diagonales permises, marque la case |
| 1 | Rime Song / Chant du frimas | Niv. 1 | Une seule note glacée | 13 dégâts, portée 1–3, Ralenti 1, l'ennemi paie +1 mana (PvP) |
| 2 | Winter Hush / Silence d'hiver | Niv. 10 · recharge 1 | Une note si grave que l'air gèle. Renommée : « souffle » suggère une bouche | 17 dégâts, zone en croix, portée 1–3, Ralenti 1 |
| 3 | Winter Held Long / Hiver prolongé | Niv. 20 (évolué) · recharge 1 | Le chant d'hiver que le Chœur n'a jamais chanté | 13 dégâts, zone 3×3, portée 1–3, Ralenti 1, l'ennemi paie +1 mana (PvP) |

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
  - Entrée du Tome (L4) : « A chanté pendant neuf cents soirs. Puis, un soir, s'est tu. »
  - Texte de carte (L2) : « Il ne chante jamais quand les autres chantent. »
- **Moment narratif :** sa capture est un moment de l'histoire dans la région de la Glace (bible §5).
