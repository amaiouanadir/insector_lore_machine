# Spinotom → Spinotomex

_PLANTE · Physique · Les Marais · Printemps · Espèce réelle : phasme feuille épineux (*Extatosoma tiaratum*) · Modèle : FAIT (nadir/tripo_export/spinatom/)_
<!-- model: done -->

> **Verbe :** se hérisse : empoisonne et fragilise qui s'approche.
> **Pitch :** ressemble à un buisson. N'en est pas un.

## Histoire
- **Personnalité (3 mots) :** immobile, patient, soudain.
- **Qui ils sont (≤80 mots) :** le Cuirassé des Frondaisons : un insecte vert, rond et trapu, couvert de plaques-feuilles terminées
  d'épines dorées, avec deux antennes en forme de feuille qui se balancent d'elles-mêmes dans la brise. À côté de lui, on le prend pour un
  arbuste. Il aime ça. Il ne commence jamais un combat ; il attend, et celui qui le frappe découvre pourquoi il y a des épines. Après, il
  se rassoit et se balance, comme si de rien n'était.
- **Motivation :** qu'on le laisse tranquille dans un coin calme, et garder ce coin sûr. **Peur :** être vu ; se tenir à découvert sans feuilles autour.
- **Relations :**
  - **Bullatom :** les fourmis ont porté les œufs de Spinotom jusqu'à leur nid comme des graines, et sa colonie en a gardé l'habitude.
  - **Phyllatom :** l'autre guetteur de la prairie. Ils ne se battent jamais ; chacun prend l'autre pour une plante.
  - **Herbatom :** le charançon lui réclame une bouture. Spinotom continue de faire la haie.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les Spinotom naissent pour ressembler aux feuilles mortes de l'automne : brunes, enroulées et tombées. Dans une année qui ne tourne
plus, aucune feuille ne tombe, et les insectes-feuilles se cachent depuis des siècles parmi des feuilles toujours vertes, sans jamais
avoir été bruns. Le corps de Spinotom attend une couleur qu'il n'a jamais vue. Son vert n'est pas un camouflage. C'est un souffle retenu.

## Évolution : Spinotomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée fait pousser plus d'épines et des plaques plus denses, qui ne cessent jamais de croître. Il est cuirassé contre une saison qui ne viendra pas.
  - *Après le Tournant :* les feuilles tombent et repoussent. Spinotomex devient roux pour la première fois, et perd une plaque en automne.
- **Changement visuel :**
  - Majeur : les plaques du dos s'empilent en une crête plus fournie, avec un second rang bien visible.
  - Secondaires : les épines dorées s'allongent ; les feuilles des antennes s'élargissent et gagnent des nervures ocre peintes.
- **Changement de kit :** Compétence 3 *Avalanche de feuilles* : une lourde pluie de feuilles et d'épines lancée de loin, vers l'extérieur.

## Modèle (approuvé : nadir/tripo_export/spinatom/)
| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Un guetteur tranquille ; un ami qui fait semblant d'être un meuble |
| Silhouette | Rond, trapu, pieds larges ; le dos est une pile de plaques-feuilles qui se chevauchent en forme de goutte ; tête ronde avec deux hautes antennes-feuilles ; gros avant-bras en artichaut tenus écartés |
| 3 marqueurs d'espèce | Plaques en forme de feuille étagées sur le dos et les flancs ; épines dorées aux épaules, au dos, aux avant-bras et aux pieds ; antennes en feuille |
| Organe ou objet emblématique | La carapace de plaques-feuilles épineuses et les poings d'artichaut (organiques, aucun outil séparé) |
| Geste de personnalité | Repos : il se balance doucement d'un côté à l'autre comme du feuillage au vent. Petit geste : les deux antennes-feuilles penchent du même côté, à l'écoute |
| Palette | Dominante vert feuille, secondaire ventre crème, accent épines dorées |
| Comment l'histoire l'explique | Les plaques sont à la fois son camouflage et sa garde, poussés ensemble. Les épines sont ce qui répond à un coup. Les poings d'artichaut sont la seule partie qu'il utilise exprès |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Thorn Strike / Coup d'épine (nom proposé) | Niv. 1 | Un court balancement de l'avant-bras épineux | 20 dégâts, au contact, diagonales permises, marque la case |
| 1 | Artichoke Claws / Griffes d'artichaut | Niv. 1 | Une lourde claque du poing d'artichaut | 27 dégâts, au contact, diagonales permises, Poussée |
| 2 | Bristling / Hérissement | Niv. 10 · recharge 1 | Chaque plaque se soulève, chaque épine pointe vers l'extérieur | Zone de 4 cases, sur soi, Poison 1, Fragilisé 1, sur soi : Inamovible 2, Ténacité 1 |
| 3 | Leaf Avalanche / Avalanche de feuilles | Niv. 20 (évolué) · recharge 1 | La carapace projette une pluie de feuilles | 23 dégâts, zone 3×3, portée 2–4, anneau 17, Poussée vers l'extérieur |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les adultes se suspendent au feuillage, l'abdomen enroulé sur le dos ; la couleur varie du brun au vert et au crème. Un adulte menacé prend la posture « scorpion », et les épines des pattes arrière peuvent percer la peau. Source : [Wikipedia, Extatosoma tiaratum](https://en.wikipedia.org/wiki/Extatosoma_tiaratum).
  - Il se balance quand on le dérange ou dans le vent (mimétisme du mouvement possible) ; les nymphes imitent des fourmis ; les œufs ont une couche lipidique que les fourmis traitent comme de la nourriture et portent dans leur nid (même source : lien avec Bullatom).
  - Les femelles sont lourdes, à ailes courtes qui ne volent pas (même source). Les antennes en feuille sont une licence artistique.
- **Modèle vs DA v0.3 :** conforme. Plaques en chitine, symétriques ; avant-bras et pieds en artichaut lourds mais 2 bras / 2 jambes. Le dossier s'appelle `spinatom` (faute de frappe).
- **Repris de l'ancienne fiche Phyllotom :** le lore (ressemble à un buisson, œufs portés par les fourmis, né brun, vérité cachée, sens de l'évolution, personnalité, gestes). Changé : kit V6 (épines qui blessent), nom, liens avec Bullatom et Herbatom ; le guetteur « mante des herbes » est désormais Phyllatom.
- **Pistes de synergie (Phase 3) :** immobilisable et Tenace en font un mur de première ligne qui punit ; Poison et Fragilisé d'Hérissement préparent les attaques dans le dos de Phyllatom ; la Garde de Pelagotom à côté.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (N5) : « Né pour être brun. N'a jamais été brun. »
  - Flavor de carte (N1) : « Ce buisson est là depuis l'été. N'est-ce pas ? »
- **Questions ouvertes :** variante de palette brune/automnale pour l'état d'après le Tournant ?
