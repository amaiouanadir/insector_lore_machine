# Phyllatom
_PLANTE · Assassin · Les Marais · Printemps · Espèce réelle : mante fantôme (*Phyllocrania paradoxa*) · Modèle : FAIT (nadir/tripo_export/phyllatom/)_
<!-- model: done -->

> **Verbe :** frappe deux fois et empoisonne.
> **Pitch :** la feuille morte qui valse : on ne la voit jamais bouger.

## Histoire
- **Personnalité (3 mots) :** silencieuse, précise, affamée.
- **Qui est-elle :** la Faucheuse des Lames-Feuilles : une mante verte et mince, ventre crème, jambes fines et deux longues
  antennes courbes comme des cheveux. Ses bras sont de grandes lames en forme de feuille bordées de rouge, et d'autres lames-feuilles
  pendent à ses côtés comme des ailes repliées. Elle reste si immobile parmi les feuilles que les éclaireurs passent deux fois devant elle.
  Puis elle est derrière toi. Elle n'élève jamais la voix, et remercie toujours ceux qu'elle épargne.
- **Motivation :** bien manger, une fois, et se reposer. **Peur :** être vue en plein pas ; le jour où elle pondra enfin.
- **Relations :**
  - **Spinotom :** l'autre guetteur de la prairie. Ils ne se battent jamais ; chacun prend l'autre pour une plante.
  - **Herbatom :** fournit le poison dont s'enduisent ses lames. Ils n'en parlent jamais.
  - **Sillatom :** un duelliste de l'étang ; Phyllatom admire son jeu de jambes et le lui dit, une fois par saison.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Une mante de son espèce naît au printemps, chasse tout l'été, pond sa coque d'œufs aux premières gelées et meurt. La gelée n'est jamais
venue. Ses semblables pondent désormais en pleine chaleur, et les petits éclosent aussitôt, hors saison, dans le même été. Phyllatom est celle
qui a refusé : elle porte sa coque en elle, en attendant une gelée, et elle a déjà vécu plus longtemps qu'une mante ne le devrait. Le rouge de ses lames n'est ni du
sang ni de la peinture : c'est la couleur de l'automne qu'elle aurait dû avoir. Sa faim n'est pas celle de la nourriture. C'est celle de la fin de la saison.

**Si l'Année tourne :** elle ne chasse que ce dont elle a besoin. Le gel vient, elle pond enfin sa coque, et le rouge de ses lames vire au roux.

## Modèle (approuvé : nadir/tripo_export/phyllatom/)
| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Chasseuse élégante et patiente ; le calme avant la coupe |
| Silhouette | Grande et mince ; petite tête avec deux longues antennes fines ; deux immenses lames-feuilles aux bras, écartées comme les lames d'un éventail ; plaques en feuille le long des jambes |
| 3 marqueurs d'espèce | Bras-faux en forme de feuille bordés de rouge ; lobes en feuille sur le corps et les jambes ; antennes longues et fines |
| Organe ou objet emblématique | Les bras-faux en feuille bordés de rouge (organiques, aucun outil séparé) |
| Geste de personnalité | Repos : elle oscille très lentement, comme une feuille au bout d'un fil. Petit geste : une lame se lève d'un cheveu puis retombe |
| Palette | Dominante vert feuille, secondaire plaques crème, accent bordure rouge ; pieds griffus sombres |
| Comment l'histoire l'explique | Elle ressemble à une feuille parce qu'elle est née pour qu'on la prenne pour une feuille ; les lames sont ses bras devenus feuilles. Le bord rouge est la couleur d'automne qu'elle n'a jamais pu montrer |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Blade Stroke / Coup de lame | Niv. 1 | Une coupe nette | 17 dégâts, au contact, marque les cases touchées |
| 1 | Sticky Sap / Sève collante | Niv. 1 | Les lames ressortent humides de sève | 13 dégâts, au contact, Poison 2, marque les cases touchées |
| 2 | Double Reap / Double fauche | Niv. 10 · recharge 1 | Les deux bras, l'un après l'autre | 2 coups de 13, au contact, +50 % contre Poison, marque les cases touchées |
| 3 | Leaf-Blade Waltz / Valse des lames-feuilles | Niv. 20 · recharge 2 | Elle tournoie ; chaque lame-feuille coupe | 20 dégâts, les 8 cases autour, sur soi, Poison 2, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - *Phyllocrania paradoxa* (mante fantôme, mante-feuille) imite une feuille morte, avec un cône sur la tête et des lobes en feuille aux pattes et au corps ; elle se balance comme une feuille au vent. Source : [Wikipedia, Phyllocrania](https://en.wikipedia.org/wiki/Phyllocrania).
  - Les mantes pondent dans une oothèque ; chez les espèces tempérées les adultes meurent aux premières gelées après la ponte (biologie générale des mantes, Wikipedia, Mantis). La mante fantôme est tropicale et ne meurt peut-être pas au gel : la mort d'automne est une hypothèse de lore.
  - Les mantes sont des prédateurs à l'affût aux pattes ravisseuses (les bras-lames).
- **Modèle vs DA v0.3 :** les ailes/lames pendantes sur les côtés se lisent comme une cape ou des feuilles ouvertes (DA : ailes simples, pas de cape) : noté, modèle approuvé. Conforme pour le reste ; jambes fines.
- **Repris des anciennes fiches :** le motif « ressemble à une plante » et l'amitié avec Spinotom (de Phyllotom). L'espèce est un autre insecte. La vérité cachée est nouvelle (la coque d'œufs jamais pondue).
- **Pistes de synergie (Phase 3) :** avec le Poison et Fragilisé de Spinotom, les attaques dans le dos font mal ; Affaibli d'Herbatom réduit les dégâts de riposte.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C4) : « Jamais pressée. Jamais reposée. Attend un gel qu'elle n'a jamais vu. »
  - Texte de carte (C1) : « Juste une feuille qui tourne dans la brise. N'est-ce pas ? »
- **Questions ouvertes :** garder le bord rouge comme « couleur d'automne » ou comme indice de poison ? Le Tome évoque-t-il la coque d'œufs avant le Tournant ?
