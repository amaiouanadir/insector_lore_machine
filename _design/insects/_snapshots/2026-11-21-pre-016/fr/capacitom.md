# Capacitom → Capacitomex

_FOUDRE · Contrôleur · Les Attiseurs · Été · Espèce réelle : frelon oriental (*Vespa orientalis*) · Modèle : FAIT (nadir/tripo_export/capacitom/)_
<!-- model: done -->

> **Verbe :** stocke l'orage et le libère en paralysie.
> **Pitch :** un frelon qui boit le soleil et le rend en éclairs.

## Histoire
- **Personnalité (3 mots) :** patient, vigilant, précis.
- **Qui est-il (≤80 mots) :** le silencieux, en bordure du camp, face au soleil de midi pendant que les autres se cachent de la chaleur. Capacitom reste immobile et « se charge » ;
  quand quelque chose menace la route, il lève son sceptre et l'après-midi répond. Les Attiseurs lui confient le travail délicat : arrêter les combats avant qu'ils commencent.
  Il parle peu et n'élève jamais la voix.
- **Motivation :** garder la paix en étant assez fort pour que personne ne le teste. **Peur :** une charge qu'il ne peut pas poser.
- **Relations :**
  - **Fulgitom :** un ami dont Capacitom prend soin ; il garde les outils du criquet solitaire chargés.
  - **Le Frelon-Foudre et la Guêpe-Foudre :** les éclaireurs du Seigneur de l'Orage. Ce sont ses semblables, et il n'en parle pas.
  - **Pyrotom et Cindertom :** ses camarades de camp ; il tempère leurs feux quand ils flambent trop haut.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les colonies de frelons orientaux sont saisonnières : une reine fonde un nid au printemps et la colonie s'éteint à l'automne. Sous le Long Été, rien ne finit. Son nid grandit depuis des siècles,
et sa reine n'a jamais cédé la place. Les frelons partis servir le Seigneur de l'Orage étaient les sœurs de Capacitom, celles qui ne supportaient plus un nid sans fin.
Capacitom est resté, et continue de boire le soleil parce que c'est la seule chose qui lui reste à faire.

## Évolution : Capacitomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée. Une charge qu'il ne pourra jamais poser ; chaque nuit, il bourdonne encore.
  - *Après le Tournant :* une batterie qui se vide enfin. Capacitomex rend les derniers rayons du soleil et se repose en sa saison.
- **Changement visuel :**
  - Majeur : les larges bandes jaunes de l'abdomen deviennent de larges plaques polies qui captent la lumière, avec de fines lignes de laiton.
  - Secondaires : le cristal du sceptre gagne une seconde couronne de griffes d'or ; les antennes s'allongent.
- **Changement de kit :** Compétence 3 *Surtension* : il laisse partir tout le soleil d'une journée en un large éclat qui affaiblit tout ce qui est proche.

## Modèle (approuvé : nadir/tripo_export/capacitom/)
Décrit d'après les vues de `nadir/tripo_export/capacitom/` (face, dos, deux profils, pose, ailes, sceptre ; vérifié le 2026-11-15).

| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Un gardien calme et élégant qu'il ne faut pas contrarier |
| Silhouette | Grand et mince, taille pincée ; un long abdomen rayé à l'arrière, qui finit en pointe d'or ; un grand sceptre tenu droit à son côté |
| 3 marqueurs d'espèce | Corps brun-roux avec de larges bandes d'or sur l'abdomen ; longues antennes segmentées au bout doré ; la taille fine du frelon |
| Organe ou objet emblématique | Un sceptre séparé (`sceptre/`) : un cristal ambre tenu par des griffes d'or, une hampe brune à anneaux dorés, un pied doré pointu |
| Ailes | Quatre ailes translucides veinées d'or (`ailes.png`), deux par côté, à plat le long du dos : une exception aux « ailes simples », comme Lustratom |
| Geste de personnalité | Au repos : droit, sceptre posé au sol. Petit geste : incline la tête pour suivre un nuage |
| Palette | Dominante brun-roux / secondaire or et crème (poitrine, plaques) / accent ambre (yeux, cristal) |
| Comment l'histoire l'explique | Le sceptre est un sceptre de foyer des Attiseurs, et son cristal garde l'après-midi en réserve. Les plaques d'or sont sa propre chitine, polie par le soleil |
| Décision DA (Hamza, 2026-11-21, D2) | Les **quatre ailes sont gardées** (une exception, comme Lustratom). Les plaques des hanches et les pieds en talon restent, à condition de se lire comme de la chitine et pas comme une jupe ou des chaussures |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Scepter Tap / Touche du sceptre (nom proposé) | Niv. 1 | Un léger contact du cristal du sceptre | 13 dégâts, portée 1–2, diagonales permises, marque la case |
| 1 | Chain Arc / Arc en chaîne | Niv. 1 | Une étincelle en réserve saute d'un ennemi au suivant, trois fois | 3 coups de 7, portée 1–3 |
| 2 | Paralysing Discharge / Décharge paralysante | Niv. 10 · recharge 1 | Tout l'après-midi dans un seul contact : la cible s'arrête | 17 dégâts, portée 1–3, Paralysie 1 |
| 3 | Surge / Surtension | Niv. 20 (évolué) · recharge 1 | Tout ce qu'il avait mis de côté est dépensé en un large éclat | 17 dégâts, zone en croix, portée 1–3, Affaibli 2, +25 % contre Paralysie |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Le frelon oriental est le plus actif à midi, et son creusement suit le niveau d'ensoleillement. Sa bande jaune contient de la xanthoptérine ; la cuticule *pourrait* convertir la lumière absorbée en un petit potentiel électrique. Les ouvrières sont les filles de la reine ; les colonies sont saisonnières : une reine fécondée fonde un nouveau nid chaque printemps et la colonie culmine à la fin de l'été ou au début de l'automne. Brun-roux avec de larges bandes jaunes sur l'abdomen et des taches jaunes entre les yeux ; deux paires d'ailes. Source : Wikipédia (en), *Oriental hornet* (consultée le 2026-11-01).
  - L'idée de « stocker la charge » n'est que de la saveur : la conversion lumière-électricité est une hypothèse de recherche, le texte visible par le joueur doit donc rester prudent (« certains disent »).
  - Il n'existe pas d'insectes à foudre réels ; la foudre est la voix de l'orage d'été.
- **Vérification du kit vs données V6 :** conforme (PV 100, MV 2). Les anciens noms proposés « Décharge d'immobilité » et « Overcharge » sont remplacés par les noms V6 de l'équipe (Décharge paralysante, Surtension). Remarque : la passive d'Indratom s'appelle aussi Surtension dans les données : conflit de noms possible, à signaler à l'équipe.
- **Pistes de synergie (Phase 3) :** paralysie et remboursement de mana pour decks à enchaînements ; prépare les frappes de Fulgitom ; les éclairs d'Indratom puis l'arc en chaîne de Capacitom.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (N1) : « Se tient exprès au soleil de midi. Dit que le calme y est stocké. »
  - Texte de carte (N2) : « L'après-midi est long. Il est toujours long. »
- **Questions ouvertes :** Capacitom doit-il réagir aux monstres Frelon-Foudre de la Prairie (scène ou ligne du Tome) ?
