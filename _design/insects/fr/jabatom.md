# Jabatom
_FEU · Physique (bagarreur) · Les Attiseurs · Été · Espèce réelle : coccinelle asiatique (*Harmonia axyridis*) · Modèle : FAIT (nadir/tripo_export/jabatom/)_
<!-- model: done -->

> **Verbe :** frappe deux fois et repousse la ligne.
> **Pitch :** le champion de ring de la Fournaise, gants toujours levés.

## Histoire
- **Personnalité (3 mots) :** fanfaron, remuant, tendre.
- **Qui est-il :** le champion de ring de la Fournaise, et le chouchou de la foule. Les avant-bras de Jabatom se terminent par deux énormes gants à points,
  rouges et noirs comme sa carapace, et il ne les baisse jamais, même pour manger. Son ventre brille en orange comme la porte d'un poêle. Il est arrivé sur la route
  de très loin, il y a longtemps, et personne ne se rappelle avoir demandé d'où. Sur le ring, il rebondit sur ses talons, entrechoque ses gants et sourit des yeux,
  puisqu'il n'a pas de bouche pour sourire.
- **Motivation :** être le champion dont les Attiseurs sont fiers, pour qu'on ne le renvoie jamais. **Peur :** redevenir le nouveau venu, celui qui n'a pas sa place.
- **Relations :**
  - **Cindertom :** la petite coccinelle native de la route. Jabatom est doux avec elle, un peu intimidé, et ne sait pas pourquoi il se sent redevable.
  - **Pyrotom :** l'Attiseur de première ligne qui marche à ses côtés ; ils s'entraînent pour rire et aucun ne gagne.
  - **Les Invités :** ses plus grands fans à chaque combat, toujours les premiers avec un cadeau.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les coccinelles asiatiques ont été introduites en de nouvelles terres pour manger les nuisibles, puis elles ont supplanté les coccinelles natives et les ont dévorées. Les ancêtres de Jabatom
ont été amenés par les Invités pour garder leurs vergers de miel contre les pucerons, et nourris jusqu'à devenir féroces. Les coccinelles natives des Attiseurs se sont raréfiées.
Jabatom ignore qu'il a été un outil, et que les petites rouges auprès desquelles il fait tant attention sont celles que sa lignée a remplacées.

**Si l'Année tourne :** un champion qui sait s'arrêter. Jabatom gagne le combat, baisse ses gants et serre la main.

## Modèle (approuvé : nadir/tripo_export/jabatom/)
| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Un costaud fanfaron et attachant ; un champion pour qui on applaudit |
| Silhouette | Posture de boxeur large et basse ; deux énormes poings ronds sur les côtés ; jambes fines ; la carapace forme un dos bombé |
| 3 marqueurs d'espèce | Élytres rouges à points noirs ; courtes antennes en massue à bouts rouges ; corps rond et bombé avec une petite tête noire |
| Organe ou objet emblématique | Les deux gros poings à points (avant-bras en gants de boxe, partie du corps, pas un outil) |
| Geste de personnalité | Au repos : rebondit sur ses talons en garde. Petit geste : entrechoque ses gants |
| Palette | Dominante rouge et noir / secondaire chevrons crème sur le torse / accent dessous orange lumineux (motif en nid d'abeille) |
| Comment l'histoire l'explique | Les gants sont ce que le ring a fait de lui ; le ventre orange est la chaleur de la Fournaise dont on l'a nourri ; les points sont ceux que porte toute coccinelle, en plus grands sur les poings |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Punch / Coup de poing | Niv. 1 | Un direct depuis une garde qui ne tombe jamais | 20 dégâts, au contact, marque les cases touchées |
| 1 | One-Two / Un-deux | Niv. 1 · recharge 1 | Deux coups rapides ; le second retourne la cible | 2 coups de 10, au contact, tourne la cible, marque les cases touchées |
| 2 | Uppercut / Uppercut | Niv. 10 · recharge 1 | Un coup qui soulève, repousse la cible et secoue les cases autour | 23 dégâts, ligne de 2, portée 1, puis 17 aux cases suivantes, Poussée 1, marque les cases touchées |
| 3 | Volcano Fist / Poing du volcan | Niv. 20 · recharge 2 | Toute la lueur du ventre part dans un seul poing | 30 dégâts, ligne de 4, portée 1, puis 20 aux cases suivantes, Poussée 1, Brûlure 2, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :** *Harmonia axyridis* est invasive en Europe (Royaume-Uni : « espèce à l'invasion la plus rapide » en 2015) ; elle supplante les coccinelles natives, mange leurs œufs, et son sang contient de l'harmonine, toxique pour la plupart des natives ; elle hiverne en groupes ; forme courante orange-rouge avec 0 à 22 points, grande variété de couleurs. Source : Wikipédia (en), *Harmonia axyridis* (consultée le 2026-11-01). Son introduction comme auxiliaire de lutte contre les nuisibles est l'histoire réelle ; le rôle des Invités est du lore.
- **Modèle vs DA v0.3 :** rien de bloquant. Les gants sont à points comme des élytres, un bel écho de l'espèce ; la carapace ouverte dans le dos peut faire penser à une petite cape de profil (noté, modèle approuvé).
- **Pistes de synergie (Phase 3) :** immunisé à la Brûlure, il peut rester dans les marques de feu alliées (Pyrotom, Cindertom, Bombardotom) ; ignorer la Garde va bien avec une équipe qui casse déjà la Garde (decks Arenatom, Pelagotom).
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C1) : « Venu de loin, il y a longtemps. Personne n'a demandé comment. Très doué pour être aimé. »
  - Texte de carte (C2) : « Gants levés. Toujours levés. »
  - Relique (C5, ≤140) : « Une minuscule carapace rouge avec trop de points. Trouvée là où chantaient les petites rouges. »
- **Questions ouvertes :** dit-on au joueur que la lignée native de Cindertom s'est raréfiée à cause de celle de Jabatom, ou seulement dans un fragment du Tome ? Alternative si le groupe n'aime pas « invasive » : une coccinelle native à plus de points.
