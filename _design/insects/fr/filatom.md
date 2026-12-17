# Filatom
_FOUDRE · Contrôleur · Les Profonds · Été · Espèce réelle : araignée naine (*Erigone atra*), une linyphie qui voyage au bout d'un fil · Titre : *Tisseuse d'Orage* · Modèle : FAIT (2026-11-17) · **Nouveau (2026-11-10), accepté par l'équipe le 2026-11-21 (revue R3)**_
<!-- model: done -->

> **Verbe :** attache l'ennemi à ses propres pas, et le paralyse d'orage.
> **Pitch :** la petite tisseuse qui vole sur l'orage, et qui ne lâche jamais personne.

## Histoire
- **Personnalité (3 mots) :** curieuse, collante, intrépide.
- **Qui est-elle :** la plus petite des Profonds, et la seule qui ait volé. Filatom grimpe sur une tige d'herbe, lève son
  corps vers le ciel et laisse partir un fil : l'air chargé de l'orage l'emporte. Elle revient toujours, et elle attache toujours
  un fil à ceux qui sont avec elle, « pour que personne ne se perde ». En combat, ses fils entraînent l'ennemi partout où elle va.
  Elle croit que c'est un jeu. La plupart du temps, ça l'est.
- **Motivation :** garder tout le monde ensemble, attaché et retrouvé. **Peur :** un fil qui se relâche ; quelqu'un qui s'envole et ne se pose jamais.
- **Relations :**
  - **Cryotom :** l'autre tisserand. Cryotom tisse pour garder le froid ; Filatom tisse pour garder ses amis. Elles se disputent sur la soie comme deux vieilles tantes.
  - **Tectotom :** elle voyage sur son dos dans les tunnels ; elle attache l'équipe des tunnels pour que personne ne reste en arrière.
  - **Le Seigneur de l'Orage :** ses orages sans fin sont ce qui la soulève. Elle aime l'orage et ne sait pas ce qu'il coûte.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les jeunes araignées s'envolaient une seule fois, en automne, par temps clair, quand l'air était juste assez chargé. Sous le Long Été,
les orages ne s'arrêtent jamais : chaque jeune araignée qui grimpe sur une tige est emportée, et aucune ne redescend là où elle est partie.
Filatom a vu partir tous ses frères et sœurs. Les araignées ont huit pattes : les scribes du Tome ne leur ont jamais donné de page,
et personne n'a écrit leurs noms. Elle attache tout le monde parce que personne ne l'a jamais attachée.

**Si l'Année tourne :** le vol d'automne, en saison : un jour clair, un fil, et un atterrissage qu'elle a choisi.

## Modèle (validé : nadir/tripo_export/filatom/)
Vérifié sur les vues de face, de dos, de gauche et la pose (2026-11-21). Dans le jeu depuis le 2026-11-17 (riggé, 8 clips, VFX peints).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Fine et droite ; un très gros abdomen rond, bas derrière les hanches ; quatre pattes en plus, déployées depuis le dos comme des griffes courbes à pointe dorée |
| Marqueurs d'espèce | Huit membres (2 bras, 2 jambes, 4 pattes dorsales) ; pas d'antennes ; filières lumineuses au bout de l'abdomen |
| Organe ou objet emblématique | L'abdomen et son motif de toile doré, et les filières lumineuses ; les fils sont des VFX. Pas d'outil séparé |
| Palette | Violet profond et or, avec une lueur rose-violet : conforme au brief |
| Écarts au brief | **Gardés tels quels par l'équipe (réunion du 2026-11-21) :** les pattes dorsales restent déployées avec leurs griffes (pas de piquants repliés), les pieds à talon se lisent comme une pièce d'armure, les proportions sont marquées. Le papillon n'est que dans l'illustration de pose : en jeu, ses mains reposent sur l'abdomen |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Thread Tap / Fil d'appel | Niv. 1 | Une petite tape ; un fil reste sur la marque | 13 dégâts, au contact, marque les cases touchées |
| 1 | Dragline / Fil de traîne | Niv. 1 | Elle lance un fil, garde le bout et ramène la cible | 10 dégâts, portée 1–3, Traction 1, marque les cases touchées |
| 2 | Static Snap / Claquement statique | Niv. 10 · recharge 1 | L'orage court le long du fil et claque | 20 dégâts, portée 1–3, Paralysie 1, +25 % contre Ralenti, marque les cases touchées |
| 3 | Gossamer Storm / Pluie de fils | Niv. 20 · recharge 2 | Toute une toile de fils d'orage tombe sur tout le monde | 13 dégâts, zone 3×3, portée 1–3, Ralenti 2, Attaché 1, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les araignées « voyagent en ballon » : elles grimpent sur un point haut, lèvent l'abdomen (pointe des pieds) et lâchent des fils de soie qui les soulèvent (Wikipédia *Ballooning (spider)*).
  - Elles sentent le champ électrique de l'atmosphère avec leurs poils sensoriels (trichobothries), et un champ électrique seul peut les faire décoller, sans vent (Morley et Robert, *Current Biology*, 2018). C'est la base réelle d'une araignée FOUDRE.
  - Les linyphies (Linyphiidae, par ex. *Erigone atra*) sont de petites araignées du sol et les voyageuses les plus courantes ; leurs envols en masse à l'automne couvrent les champs de « fils de la Vierge » (Wikipédia *Linyphiidae*, *Fils de la Vierge*). Accroche : les Profonds (le sol) et le souvenir de l'automne.
  - Les araignées sont des arachnides (8 pattes, pas d'antennes, des pédipalpes), pas des insectes.
- **Points DA pour l'équipe (revue F6, F7) :** 8 membres face à la règle du bipède : proposition 2 bras + 2 jambes + 4 épines dorsales repliées (comme l'exception des quatre ailes de Lustratom) ; pas d'antennes (pédipalpes à la place).
- **Nom :** *Filatom*, du latin *filum* / français *fil*. Variantes : *Aranetom*, *Erigotom*.
- **Faction :** les Profonds (5 membres, la plus petite ; murs, poussée et contres vont avec le « déplacement forcé »). Variante : les Attiseurs (avec les autres insectes FOUDRE).
- **Pistes de synergie (phase 3) :** fils + poussée (Tectotom, Geotom) : l'ennemi attaché est entraîné dans la poussée ; fils + contres (Arenatom). Idée de lien : Filatom et Cryotom, « les deux tisserands ».
- **Idées de fragments (phase 5) :**
  - Entrée du Tome (C3) : « Il n'y a pas de page pour les huit-pattes. Quelqu'un a attaché un fil à celle-ci, pour qu'elle ne se perde pas. »
  - Texte de carte (C2) : « Elle te lâchera quand tu seras rentré. Pas avant. »
- **Questions ouvertes :** le nouvel état « Attaché » (ou un état existant) ; la faction ; le nom.
