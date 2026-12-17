# Aerotom → Aerotomex

_VENT · Assassin · Les Derniers du Givre · Automne · Espèce réelle : aeschne, libellule chasseuse (*Aeshna*) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** intercepte depuis les airs.
> **Pitch :** le chasseur qui ne rate jamais, porté par le vent d'automne.

## Histoire
- **Personnalité (3 mots) :** vif, agité, franc.
- **Qui est-ce :** un chasseur mince, vert sauge, qui ne semble jamais se poser. Aerotom est le plus rapide du ciel et le sait, mais il ne se vante pas : il ne rate jamais,
  et le dit. Il tourne au-dessus des prés et des mares sur un circuit qu'aucun autre insecte n'a jamais égalé. On dit les Derniers du Givre sombres, et lui
  plus que les autres, parce qu'il fixe l'horizon comme s'il attendait qu'on l'appelle.
- **Désir :** suivre le vent là où il va. **Peur :** un ciel sans vent.
- **Relations :**
  - **Noctutom :** un autre migrateur. Tous deux suivent les mêmes routes et n'ont jamais parlé de leur destination.
  - **La Libellule des Marais** (BAM de la Prairie) : une cousine plus âgée, dont la nymphe a vécu des années sous l'eau. Aerotom évite sa mare.
  - **Sillatom :** un cousin des Marais (demoiselle azurée, duelliste des reflets) : demoiselle et libellule, le même sang vif.
  - **Fulgitom :** l'autre frappeur solitaire. Ils se respectent et ne chassent pas ensemble.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les vraies libellules migrent sur le vent d'automne. Le Long Été n'a pas de vent d'automne, alors les semblables d'Aerotom tournent depuis des siècles dans les mêmes prés,
chassant bien, sans aller nulle part. Aerotom ne sait pas qu'il attend l'automne. Il sait seulement que chaque matin il se tourne vers le sud, et que chaque matin le ciel est immobile.

## Évolution : Aerotomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée lui donne un corps de chasseur sans saison pour se reposer. Il ne peut plus se poser ; il vole jusqu'à tomber.
  - *Après le Tournant :* le vent d'automne revient, et Aerotomex suit enfin la migration, vers là où il allait depuis toujours.
- **Changement visuel :**
  - Majeur : les ailes s'allongent et portent des nervures peintes plus marquées ; le thorax s'affine en une posture de vol plus élancée et plus droite.
  - Secondaires : la lance a un manche plus long avec une encoche de vent sculptée ; le bout de la queue (cerques) est plus fin, en miroir.
- **Changement de kit :** Compétence 3 *Bourrasque finale* : le vent qu'il attendait, appelé une seule fois et lancé droit devant.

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

La forme évoluée emprunte le modèle de base (`model_from` dans les données) ; pas encore de modèle évolué à part.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Spear Jab / Coup de lance | Niv. 1 | Une poussée courte et exacte | 13 dégâts, au contact, diagonales permises, marque la case |
| 1 | Gust Strike / Rafale | Niv. 1 | Une rafale qui frappe et repousse la cible | 17 dégâts, au contact, diagonales permises, Poussée |
| 2 | Interception / Interception | Niv. 10 · recharge 1 | Il vole vers l'endroit où sera la proie, pas où elle est | 20 dégâts, portée 1–3, en ligne droite, charge d'1 case |
| 3 | Last Gale / Bourrasque finale | Niv. 20 (évolué) · recharge 1 | Le vent qu'il attendait | 20 dégâts, portée 1–3, diagonales permises, Poussée, +25 % contre Ralenti |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les libellules attrapent jusqu'à 95 % des proies qu'elles poursuivent (mesuré chez la libellule bleuissante, *Libellula cyanea*, pas chez *Aeshna* ; écrire « jusqu'à », sans l'attribuer à l'espèce).
  - Elles chassent par embuscade aérienne avec un camouflage de mouvement, en gardant leur trajectoire alignée sur la cible. L'« interception prédictive » est du lore ; l'article ne confirme pas de mécanisme de prédiction.
  - Plusieurs espèces migrent en grands groupes (*Pantala flavescens*, *Anax junius*) ; chez les grandes espèces, les larves vivent sous l'eau jusqu'à 5 ans.
  - Source : Wikipédia (en), *Dragonfly* (consultée le 2026-11-01).
- **Pistes de synergie (Phase 3) :** avec l'échange et le demi-tour de Noctutom (préparer une attaque de dos) ; Aile légère va avec les équipes de Poussée et de sortie de terrain.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (L2) : « N'a jamais manqué sa cible. N'est jamais arrivé nulle part, non plus. »
  - Texte de carte (L2) : « Chaque matin, il se tourne vers le sud. »
- **Questions ouvertes :** le VENT est la voix de l'automne (les migrations) ; le Long Été n'a pas de vent : le kit d'Aerotom n'a-t-il un effet de vent que dans les régions de la Glace et du Feu ?
