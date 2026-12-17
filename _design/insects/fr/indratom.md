# Indratom
_FOUDRE · Physique · Les Attiseurs · Été · Espèce réelle : lucane doré (*Lamprima aurata*) · Modèle : FAIT (nadir/tripo_export/indratom/)_
<!-- model: done -->

> **Verbe :** désigne ses ennemis comme paratonnerres, puis appelle le tonnerre.
> **Pitch :** les cornes dorées qui attirent l'orage sur ses ennemis.

## Histoire
- **Personnalité (3 mots) :** fier, grandiose, posé.
- **Qui est-il :** un champion noir et or, avec deux énormes cornes recourbées qui se dressent au-dessus de sa tête comme une couronne. Quand les orages d'été roulent
  sur la Prairie, Indratom sort à découvert et attend. Le premier éclair trouve toujours ses cornes, et les Attiseurs applaudissent. Hors du terrain, il est doux,
  lent à se fâcher et plus lent encore à pardonner. L'or de sa carapace brille même les jours gris, et il aime qu'on le remarque.
- **Motivation :** abattre l'orage sur ceux qui menacent la route, et qu'on le voie le faire. **Peur :** un ciel sans plus d'orage dedans.
- **Relations :**
  - **Lignotom :** un cousin de la même vieille lignée des Profonds. Les Attiseurs ont emmené Indratom à la Fournaise ; Lignotom est resté dans le bois. Rivaux des anciens Tournois, ils se disputent encore pour savoir qui est le vrai champion : Lignotom protège, Indratom frappe.
  - **Capacitom et Fulgitom :** ses camarades dans l'orage ; Capacitom stocke le soleil, Fulgitom emprunte le tonnerre.
  - **Pyrotom :** un ami de première ligne qui ne craint pas de se tenir près d'un paratonnerre.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les lucanes luttent sur les troncs pour jeter leurs rivaux à terre ; les Tournois ont été faits pour eux. Quand les Tournois sont devenus des guerres, les Attiseurs ont emmené la lignée d'Indratom des troncs des Profonds
jusqu'à la Fournaise et l'ont nourrie de miel d'Invité, qui a rendu sa carapace dorée et ses cornes immenses. Ces cornes attirent désormais chaque orage, même sur lui-même.
Indratom appelle cela un cadeau. Il ne dort plus sous la pluie, et ne se rappelle plus le tronc où il était larve.

**Si l'Année tourne :** un orage d'été qui finit. Le tonnerre roule une fois, la pluie tombe, et les cornes s'éteignent, calmes.

## Modèle (approuvé : nadir/tripo_export/indratom/)
| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Un champion noble et imposant ; une couronne dorée dont on ne détache pas les yeux |
| Silhouette | Large et anguleux ; deux énormes cornes recourbées au-dessus de la tête ; larges épaules ; mains à griffes tenues bas ; plaques superposées aiguës rejetées en arrière depuis les épaules ; debout sur des pieds à griffes |
| 3 marqueurs d'espèce | Paire de très grandes cornes recourbées vers le haut avec des pointes latérales (les mandibules du lucane, montrées comme des cornes au-dessus de la tête) ; carapace dorée métallique brillante ; tête noire au visage étroit et pointu |
| Organe ou objet emblématique | Les cornes, avec des veines lumineuses en forme d'éclairs. Pas d'arme séparée |
| Geste de personnalité | Au repos : se tient haut, griffes pendantes, les cornes captant la lumière. Petit geste : lève la tête vers le ciel |
| Palette | Dominante noir et or / secondaire chevron crème sur le torse et le ventre / accent veines d'or lumineuses et yeux orange-rouge |
| Comment l'histoire l'explique | Les cornes sont les paratonnerres pour lesquels il a été fait ; l'or est ce que le miel d'Invité et des milliers d'orages ont fait de sa carapace ; les plaques aiguës sont l'armure de l'ancien lutteur des troncs |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Horn Strike / Coup de corne *(nom proposé)* | Niv. 1 | Un coup court du plat d'une corne | 20 dégâts, au contact, marque les cases touchées |
| 1 | Lightning-Rod Pincer / Pince-paratonnerre | Niv. 1 | Il saisit l'ennemi entre ses cornes ; le ciel s'en aperçoit | 17 dégâts, au contact, Paratonnerre 2, éclair 7, marque les cases touchées |
| 2 | Storm Swarm / Nuée d'orage | Niv. 10 · recharge 1 | Un nuage de petites étincelles d'orage s'abat sur un groupe et marque chacun | 13 dégâts, zone en croix, portée 1–3, Paratonnerre 2, éclair 7, marque les cases touchées |
| 3 | Splitting Thunder / Tonnerre fendeur | Niv. 20 · recharge 2 | Chaque ennemi marqué est frappé d'un coup | 17 dégâts, zone en croix, portée 1–3, fait éclater Paratonnerre, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :** *Lamprima aurata* est originaire d'Australie (Tasmanie et sud-est), en forêt sclérophylle sèche ; les mâles sont d'un doré-vert ou jaune métallique et ont de grandes mandibules dirigées vers l'avant, utilisées pour se battre ; les mâles défendent un territoire sur des troncs pourris ; les larves mangent du bois pourri (environ deux ans) ; les adultes volent, marchent de jour et visitent les fleurs, surtout celles d'eucalyptus. Source : Wikipédia (en), *Lamprima aurata* (consultée le 2026-11-01). Les mâles de *Lucanus cervus* (Lignotom) luttent aussi sur les troncs et leurs larves mangent du bois mort (3 à 7 ans), d'après sa propre fiche : c'est le vrai lien entre les deux.
- **Choix de l'espèce :** *Lamprima aurata* gardé (comme dans le roster v0.2). Alternative si le groupe veut des cornes plus recourbées vers le haut : *Cyclommatus metallifer* (mâle métallique, longues mandibules). Les énormes cornes recourbées du modèle sont une licence artistique dans les deux cas.
- **Modèle vs DA v0.3 (pour mémoire) :** les cornes sont des mandibules dans la nature ; ici montrées comme des cornes au-dessus de la tête, sans bouche visible : accepté. Les plaques superposées rejetées en arrière dans le dos font penser, de profil et de dos, à une paire d'ailes en feuille ou à une cape ; le nombre d'ailes n'a pas été vérifié. Visage étroit, en bec. Modèle approuvé, rien à corriger.
- **Vérification du kit vs données V6 :** PV 125, MV 2. Les valeurs de palier des éclairs et les règles exactes du paratonnerre ont été lues uniquement dans l'extrait de données. Conflit de noms signalé : la SA3 de Capacitom s'appelle aussi Surtension.
- **Pistes de synergie (Phase 3) :** Paratonnerre puis arcs en chaîne de Capacitom ; remboursement de mana pour équipes foudre ; Ralenti de Nuée d'orage avec le contrôle de Tectotom.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C1) : « Reste à découvert quand l'orage gronde. Dit que le ciel ne l'a jamais manqué. »
  - Texte de carte (C2) : « Évite les troncs morts. Les regarde quand même. »
  - Entrée du Tome (C3, 2026-11-22) : « Garde un éclat d'écorce sous son élytre. Dit que c'est du bois mort. » (le lien avec Lignotom, B-01)
  - Relique (C5, ≤140) : « Un bout de corne dorée, encore tiède. Trouvé sur un tronc des Profonds, où deux lucanes se sont un jour disputés. »
- **Questions ouvertes :** cousins et rivaux de Lignotom (même lignée, séparés par les Attiseurs) ; les deux doivent-ils apparaître ensemble dans un événement de Tournoi ?
