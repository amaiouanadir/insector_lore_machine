# Aerotom
_VENT · Assassin · Les Hors-Saison · Automne · Espèce réelle : aeschne, libellule chasseuse (*Aeshna*) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** intercepte depuis les airs.
> **Pitch :** le chasseur qui ne rate jamais, porté par le vent d'automne.

## Histoire
- **Personnalité (3 mots) :** vif, agité, franc.
- **Qui est-il :** un chasseur mince, vert sauge, qui ne semble jamais se poser. Aerotom est le plus rapide du ciel et le sait, mais il ne se vante pas : il ne rate jamais,
  et le dit. Il tourne au-dessus des prés et des mares sur un circuit qu'aucun autre insecte n'a jamais égalé. On dit les Hors-Saison sombres, et lui
  plus que les autres, parce qu'il fixe l'horizon comme s'il attendait qu'on l'appelle.
- **Désir :** suivre le vent là où il va. **Peur :** un ciel sans vent.
- **Relations :**
  - **Noctutom :** un autre migrateur. Noctutom sait encore où est la maison ; Aerotom a oublié qu'il y en avait une.
  - **La Libellule des Marais** (BAM de la Prairie) : une cousine plus âgée, dont la nymphe a vécu des années sous l'eau. Aerotom évite sa mare.
  - **Sillatom :** un cousin des Marais (demoiselle azurée, duelliste des reflets) : demoiselle et libellule, le même sang vif.
  - **Fulgitom :** l'autre frappeur solitaire. Ils se respectent et ne chassent pas ensemble.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les vraies libellules migrent sur le vent d'automne. Le Long Été n'a pas de vent d'automne, alors les semblables d'Aerotom tournent depuis des siècles dans les mêmes prés,
chassant bien, sans aller nulle part. Aerotom ne sait pas qu'il attend l'automne. Il sait seulement qu'il ne se pose plus : il a oublié comment on atterrit quand on est arrivé quelque part.

**Si l'Année tourne :** le vent d'automne revient, et Aerotom suit enfin la migration, vers là où il allait depuis toujours.

## Modèle (approuvé : nadir/tripo_export/aerotom/)
Décrit d'après les notes d'intégration de l'équipe (commits b57d73d3, 32e6e513 et `nadir/tripo_export/aerotom/Lisez_moi.txt`) ; **vérifié sur toutes les vues** de `nadir/tripo_export/` (face le 2026-11-07 ; dos, côtés et accessoires le 2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Libellule humanoïde, jambes rapprochées, en suspension un peu au-dessus du sol (bassin relevé, repos lent) |
| Marqueurs d'espèce | Quatre ailes (deux paires), animées dans chaque clip ; long abdomen |
| Organe ou objet emblématique | Une **lance** séparée (`nadir/tripo_export/aerotom/sceptre/`) : lame de cristal vert entourée d'une spirale de cuivre, manche vert sombre, pointe de cuivre au pied. Elle va avec le titre *Lancier des Vents* |
| Palette | Ailes livrées en ailes plates peintes au bord cuivré, en version exacte et translucide ; corps vert sauge avec des plaques crème et cuivre et des yeux verts (vue de face) : conforme au brief |
| Effet signature | Un cercle de vent sous ses pieds : trois arcs qui tournent, éteint au KO |
| Par rapport au brief | Conforme : deux paires d'ailes, accent cuivre, la suspension au repos. Les quatre ailes sont des pièces plates séparées (deux horizontales, deux diagonales, `Insector_4_Ailes_Plates_Godot_GLBS/`), absentes des vues du corps. Vue de dos : des plaques crème en forme de feuille autour des hanches, lues comme ses propres plaques |

Nouveau titre : **Lancier des Vents** (avant : *Rôdeur des Vents*). Il va avec la lance du brief ; l'histoire ne change pas.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Wingbeat Thrust / Estoc ailé *(nom proposé)* | Niv. 1 | Un estoc court, porté par le battement d'ailes | 13 dégâts, au contact, marque les cases touchées |
| 1 | Gust Strike / Rafale | Niv. 1 | Une rafale qui frappe et repousse la cible | 10 dégâts, au contact, Poussée 1, lit une marque Vent, marque les cases touchées |
| 2 | Interception / Piqué | Niv. 10 · recharge 1 | Il vole vers l'endroit où sera la proie, pas où elle est | 20 dégâts, portée 1–3, charge, marque les cases touchées |
| 3 | Last Gale / Bourrasque finale | Niv. 20 · recharge 2 | Le vent qu'il attendait | 23 dégâts, ligne de 3, portée 1, puis 17 aux cases suivantes, Poussée 1, pousse toute la ligne, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les libellules attrapent jusqu'à 95 % des proies qu'elles poursuivent (mesuré chez la libellule bleuissante, *Libellula cyanea*, pas chez *Aeshna* ; écrire « jusqu'à », sans l'attribuer à l'espèce).
  - Elles chassent par embuscade aérienne avec un camouflage de mouvement, en gardant leur trajectoire alignée sur la cible. L'« interception prédictive » est du lore ; l'article ne confirme pas de mécanisme de prédiction.
  - Plusieurs espèces migrent en grands groupes (*Pantala flavescens*, *Anax junius*) ; chez les grandes espèces, les larves vivent sous l'eau jusqu'à 5 ans.
  - Source : Wikipédia (en), *Dragonfly* (consultée le 2026-11-01).
- **Pistes de synergie (Phase 3) :** avec l'échange et le demi-tour de Noctutom (préparer une attaque de dos) ; Aile légère va avec les équipes de Poussée et de sortie de terrain.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C2) : « N'a jamais manqué sa cible. N'est jamais arrivé nulle part, non plus. »
  - Texte de carte (C2) : « Ne se pose jamais. A oublié comment. »
- **Questions ouvertes :** le VENT est la voix de l'automne (les migrations) ; le Long Été n'a pas de vent : le kit d'Aerotom n'a-t-il un effet de vent que dans les régions de la Glace et du Feu ?
