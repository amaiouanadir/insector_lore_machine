# Ambersong — Revue d'équipe v0.7 : les décisions de la réunion et la suite

_Réunion du 2026-11-21. Ce qui a été décidé, ce que la mise à jour V8 a déjà réglé, les choix de lore à valider, et ce qu'il reste à faire._

> **En bref :** le jeu s'appelle **Ambersong – The Long Summer**, ses personnages sont des **insectoms**. **Plus d'évolution** : les insectoms montent de niveau sans changer de forme. Les concepts de Filatom et Sanguitom sont gardés tels quels. Les kits sont finaux ; il reste à donner un vrai nom aux 20 attaques de base (§3). Côté lore, **cinq décisions sont à valider** (§4.1) ; le reste est déjà appliqué dans la bible, les fiches et les fragments. Le travail de design se fait désormais en français.

## 1. Les décisions de la réunion
| # | Point | Décision |
|---|---|---|
| M1 | Nom du jeu | **Ambersong – The Long Summer**, des **insectoms**. Aucun conflit trouvé sur le web (jeux, Steam, itch.io, marques américaines) ; une vérification officielle (EUIPO, INPI, USPTO, domaine) reste à faire avant un dépôt |
| N1 | Qu'est-ce qu'un insectom ? | **Validé :** un insecte dont le nom est écrit dans le Tome. Les autres insectes du monde (faune, cigales du Chœur, monstres) n'ont pas de nom |
| N2 | Les huit-pattes | **Validé :** notre Scribe est le premier à écrire le nom d'une araignée et d'un scorpion. L'histoire de Filatom est écrite (§4.2) |
| M2, M3 | Proportions et talons | **Les concepts restent tels quels**, on s'adapte : les talons se lisent comme une pièce d'armure |
| M4 | Concept de Sanguitom | **Gardé sans retouche** |
| M5 | Le « Contre » d'Arenatom | **Réglé par les kits finaux :** *Frappe en garde* lui donne **Urticant** (qui le frappe au contact prend 6 dégâts) |
| M7 | Vol de vie | **Seule Sanguitom l'a**, et il se peut qu'aucun autre ne l'ait |
| K6 | Noms des attaques de base | **Un nom propre à chaque espèce** : la liste est au §3 |
| M8 | Ateliers | **Cette semaine, les compétences ; ensuite les cartes** (qui se débloquent au fur et à mesure) ; **puis les synergies** |
| M9 | Dossier `spinatom/` | **Spinotom validé** : le dossier est à renommer |
| M10 | La carte | **On suit le jeu :** la Cité Vide au centre. La **mare noire** peut cacher un secret (un clic) ; la procession rouge est un choix de design ; les noms sont provisoires |
| N3 | **Évolutions** | **Retirées :** l'équipe aime les designs actuels. Les insectoms montent de niveau sans changer de forme ; plus de ‑tomex |
| N4 | **Œufs de la Reine** | Déjà dans le jeu (spec 12.10). Le lore est proposé au §4.2 |
| — | Questionnaires | Les autres répondront aux prochains questionnaires |

## 2. Ce que la mise à jour V8 du jour a déjà réglé
- **Les kits finaux** des 27 insectoms (appliqués par l'équipe) : quatre compétences, recharges 0 / 0 / 1 / 2, un statut par élément, un mot-clé défensif par tank (Geotom Provocation, Lignotom Urticant, Vespatom Élytre, Pelagotom Inamovible). Les fiches suivent maintenant ces kits ; mes propositions de kits pour Geotom, Termitom, Arenatom et Filatom sont retirées.
- **Filatom et Sanguitom** sont dans le jeu, riggés et animés : leurs modèles passent à FAIT. **Modèles : 22 faits, 5 à guider** (Geotom, Bombardotom, Arenatom, Termitom, Vespatom).
- **La carte du Tome** a déjà la Cité Vide au centre, la rose des saisons bloquée sur l'été et les terres fermées en esquisse : la bible s'aligne.
- **Les lignes de lore des quêtes de la Reine** reprennent notre bible (un indice, jamais la vérité cachée).
- **Mise à jour du 2026-11-22 :** le mot-clé **Dispersion** (après la compétence, les ennemis autour de la cible sont repoussés d'1 case) remplace la poussée de cinq compétences (Bullatom, Tectotom, Spinotom, Pelagotom, Vespatom), et les cartes de poussée et d'attraction agissent sur la prochaine compétence ; la Prairie devient une **prairie tutoriel** (une leçon par monstre, trois Pucerons au premier combat, 1 œuf en acte 1 et 2 en acte 2) ; **Arenatom** a son nouveau modèle de scorpion en jeu et Termitom reçoit l'ancien. Les fiches sont à jour (les vues d'Arenatom restent à mettre dans `nadir/tripo_export/`).

## 3. Les 20 noms d'attaque de base (K6)
Ces insectoms ont encore « Attaque de base » dans les données. Un nom par espèce, tiré de son corps ou de son arme. Les 7 autres ont déjà un nom dans le jeu (Jabatom, Pelagotom, Sillatom, Phyllatom, Vespatom, Filatom, Sanguitom).

| Insectom | Espèce | Nom (FR / EN) | Dans l'histoire |
|---|---|---|---|
| **Aerotom** | aeschne, libellule chasseuse (*Aeshna*) | **Estoc ailé** / Wingbeat Thrust | Un estoc court, porté par le battement d'ailes |
| **Arenatom** | scorpion à queue épaisse (*Androctonus*) | **Coup de pince** / Pincer Snap | La réponse à un défi, brève et nette |
| **Bombardotom** | coléoptère bombardier africain (*Stenaptinus insignis*) | **Bouffée de vapeur** / Steam Puff | Une petite bouffée brûlante du mélange |
| **Bullatom** | fourmi pot-de-miel (*Myrmecocystus*) | **Éclaboussure** / Splash | Un jet d'eau tiré de la sphère |
| **Capacitom** | frelon oriental (*Vespa orientalis*) | **Étincelle d'ambre** / Amber Spark | Une étincelle jaillie du cristal d'ambre du sceptre |
| **Cindertom** | coccinelle à sept points (*Coccinella septempunctata*) | **Pichenette de braise** / Ember Flick | Une petite étincelle lancée du sceptre |
| **Cryotom** | embie, ou tisseuse de soie (Embioptera) | **Trait de soie** / Silk Flick | Un claquement rapide de fil, parti de ses pattes avant |
| **Frimatom** | cigale périodique (*Magicicada*) | **Claquement de cymbale** / Tymbal Click | Un claquement sec de ses tymbals |
| **Fulgitom** | criquet pèlerin, phase solitaire (*Schistocerca gregaria*) | **Entaille du croissant** / Crescent Cut | Une entaille du croissant d'or, avant que quiconque la voie |
| **Geotom** | bousier rouleur (*Scarabaeus*) | **Choc de la boule** / Ball Bump | Une poussée de la boule |
| **Givrotom** | chenille ours laineux arctique (*Gynaephora groenlandica*) | **Coup de poil** / Bristle Flick | Une secousse de son manteau givré |
| **Herbatom** | charançon (Curculionidae) | **Coup de rostre** / Snout Knock | Un petit coup du long rostre |
| **Indratom** | lucane doré (*Lamprima aurata*) | **Coup de corne** / Horn Strike | Un coup court du plat d'une corne |
| **Lignotom** | lucane cerf-volant (*Lucanus cervus*) | **Coup de ramure** / Antler Knock | Un coup des grandes ramures |
| **Lustratom** | éphémère (Ephemeroptera) | **Touche du roseau** / Reed Tap | Un léger contact du roseau |
| **Noctutom** | papillon bogong (*Agrotis infusa*) | **Poudre d'aile** / Dust Flick | Un battement d'aile, et un nuage d'écailles |
| **Pyrotom** | fourmi de feu rouge (*Solenopsis invicta*) | **Coup de gantelet** / Gauntlet Jab | Un coup court et brûlant |
| **Spinotom** | phasme feuille épineux (*Extatosoma tiaratum*) | **Coup d'épine** / Thorn Strike | Un court balancement de l'avant-bras épineux |
| **Tectotom** | courtilière (*Gryllotalpa*) | **Coup de pelle** / Shovel Jab | Un coup rapide de la main-pelle |
| **Termitom** | termite champignonniste (*Macrotermes*) | **Coup de terre** / Earth Rap | Un coup d'avant-bras de terre tassée |


## 4. Le lore

### 4.1 Les décisions à valider
| # | Question | Proposition | Autres choix possibles |
|---|---|---|---|
| E1 | **Comment un insecte devient un insectom ?** (question de Saad) | **Le Chant éveille, le Tome garde.** Le chant du Chœur donne un esprit à chaque insecte ; sans nom écrit, il s'oublie chaque soir | Le nom seul éveille l'insecte ; ou le Chant seul |
| E2 | **Que garde un insecte sans nom ?** | **Son geste, pas son souvenir.** Vespatom se réveille chaque soir à son poste sans savoir pourquoi ; le Gardien vérifie d'abord la porte parce qu'elle ne se souvient pas de l'avoir fermée | Rien : il repart de zéro chaque soir (les longues gardes des fiches ne tiennent plus) |
| E3 | **Quel est le premier geste du joueur ?** | **Écrire le nom de la Reine**, le premier nom du Tome. Une scène d'ouverture possible | La Reine est déjà écrite au début du jeu |
| E4 | **Qui a gardé l'œuf de la Reine ?** | **La Dernière Scribe** (boss du Désert) : elle a sauvé trois œufs de la dernière reine de la Cité Vide (trois œufs pris dans l'ambre : la Reine, sa sœur au fond de la mare noire, et celui que le marchand garde), et les entrées anciennes du Tome sont de sa main. Révélé seulement après la Fournaise | Laisser la question ouverte |
| E5 | **Qui est la Reine ?** | **La née-tard reste au foyer ; un champion porte son titre.** Chez les fourmis, c'est l'odeur de la reine qui fait la colonie : avant chaque combat, elle donne son odeur au champion choisi. Cela explique qu'en jeu n'importe quel insectom puisse être Reine et qu'on en change au camp. Nom proposé : **Ambretom** : son œuf a été gardé dans l'ambre et le froid, et le nom relie la Reine au titre du jeu (*Ambersong* : l'ambre garde, le chant éveille) | Un 28e insectom jouable (kit et modèle à faire) ; ou une Reine sans nom ni visage. Autres noms : Primatom, Aubetom |

**Ce que E1 et E2 changent à la fin :** quand on laisse le Chœur s'arrêter, les insectes sans nom ne gardent que leurs gestes ; seuls les noms écrits gardent leur mémoire. Compléter le Tome devient l'enjeu de l'histoire.

### 4.2 Le lore des décisions de la réunion
- **Plus d'évolution : la page garde la forme, pas le cœur.** Quand le Scribe écrit un nom, l'encre garde l'insecte tel qu'il est, comme l'ambre (l'écho du nom *Ambersong*). Le miel ne change plus le corps d'un insectom, mais peut encore atteindre son esprit. Les mues précipitées par le miel, c'est ce qui arrive aux insectes sans nom : **les élites et les BAM** des Flèches. Chaque fiche garde une ligne « **Si l'Année tourne** » : ce que l'insecte deviendrait à la bonne saison.
- **Filatom, le premier nom d'un huit-pattes :** elle attache un fil à chacun « pour que personne ne se perde ». Sur la plus haute tige de la Prairie pendent des dizaines de fils qui ne redescendent pas : ses frères et sœurs, emportés par les orages sans fin. Le Scribe écrit son nom, et elle attache un fil au coin de sa page. Dans le Désert, une note de la Dernière Scribe à côté de huit nœuds de fil : « Huit pattes. Pas de page. Et pourtant, elle venait chaque soir. »
- **Les œufs de la Reine :**
  - *Pourquoi ils sont là :* les fourmis emportent leur couvain quand la colonie déménage. Les Invités se nourrissent des nurseries : la Reine refuse d'y laisser ses œufs.
  - *Pourquoi elle encaisse :* le Tome protège les noms écrits ; **un œuf n'a pas encore de nom**, alors sa mère en répond : chaque coup sur un œuf, elle le paie de sa force (un KO, jamais une mort). C'est aussi pourquoi ils ne cassent jamais.
  - *Pourquoi les monstres les visent :* ils servent les Invités, qui veulent la nurserie.
  - *Vérité cachée :* sous le Long Été, aucun œuf n'éclôt à sa saison ; ceux de la Reine seraient les premiers quand l'Année tournera.
- **La mare noire :** un clic sur la mare de la carte révèle quelque chose de rond qui attend au fond : l'œuf de la sœur de la Reine (voir E4).

### 4.3 Ce qui est corrigé pour la cohérence
- **Le temps** se compte en soirs (Frimatom a chanté cent mille soirs), plus en hivers.
- **Le Chœur** est une lignée de couvées, comme les vraies cigales périodiques ; la couvée du Dernier Automne a accepté le Pacte.
- **Les Invités ne mordent jamais :** les nourrices les nourrissent avant leur propre couvain (comme les fourmis avec la vraie chenille de l'Azuré de la croisette).
- **Les Hors-Saison** (ex-Derniers du Givre) : les exilés du froid et les migrants sans vent.
- **Les Flèches** portent la saison de leur terre ; le printemps et l'automne étaient les passages chantés entre elles.
- **Le nid gelé** était partagé par deux peuples : les embies de Cryotom et les chenilles du Gardien, la grande sœur de Givrotom.
- **Dans les fiches :** un genre par insectom, le « tu » partout ; Aerotom a son propre trait (il ne se pose jamais) ; Bombardotom et Indratom gagnent chacun une ligne qui les relie à l'histoire.

### 4.4 Nouveaux fragments
| ID | Où | Texte |
|---|---|---|
| P-25 | Première élite rencontrée | « Un nom l'attendait. Personne n'est venu l'écrire. » |
| P-26 | Puceron, premier combat | « Toutes pareilles, toutes nées sans œuf. Seul l'automne leur apprenait à pondre. » |
| P-43 | Les fils détendus (Filatom) | « Des dizaines de fils pendent de la plus haute tige, vers le haut. Aucun ne redescend. » |
| P-44 | La mare noire (clic sur la carte) | « Une eau sombre, très calme. Au fond, quelque chose de rond attend. » |
| P-46 | Le couvain, premier œuf touché | « Pas encore de nom. Elle en répond. » |
| P-47 | Le marchand, le soir | « L'étal ouvre à la première note du chant du soir. Jamais avant. » |
| P-48 | Première capture | « L'encre touche la page. Demain soir, ce nom se souviendra d'aujourd'hui. » |
| P-49 | Un insecte sans nom, au camp | « Il t'a salué ce matin. Il ne sait plus pourquoi. » |
| D-07 | Page scellée du Désert, lue après la Fournaise | « Dernière ponte : trois œufs, dans l'ambre. Un pour le froid, un pour l'eau, un pour la route. Aucun n'a de nom. » |

## 5. Pour l'équipe : à changer dans les données et le spec (circuit AGENTS.md)
1. **Plus d'évolution :** la 4e compétence est aujourd'hui portée par la forme évoluée (`…ex` dans `balance/insectors_v1.json`) ; elle doit se débloquer au niveau 20 sur la forme de base. Les formes évoluées, leurs titres « (évolué) » et les noms en ‑tomex sont à retirer du jeu.
2. **Les 20 noms d'attaque de base** du §3, à entrer dans les données (`display_name` de la compétence 0).
3. **La ligne de lore de la quête de Geotom** parle encore de l'ancienne espèce : « Au moindre parfum sucré, il se roule en boule. » Proposition pour le bousier : « Il roule sa boule un peu plus loin chaque soir. La terre n'est jamais assez fraîche pour l'enterrer. »
4. **Filatom n'empoisonne pas** dans son kit final (paralysie, ralenti, fils), alors que Hamza voulait du poison avec son violet. À trancher à l'atelier compétences.
5. **Le dossier `nadir/tripo_export/spinatom/`** est à renommer en `spinotom/`.
6. **Les fragments de la Prairie** (§4.4 : P-25, P-26, P-46 à P-49), à poser dans le jeu si l'équipe les veut : ce sont les indices qui préparent le Pacte et le prix de la fin.

## 6. Ce qui reste ouvert
- Valider les cinq décisions de lore (§4.1, E1 à E5) ; d'où vient le Scribe lui-même reste à écrire.
- **Ressemblances à surveiller en DA :** Geotom (un bousier tank avec sa boule) peut rappeler le Dung Defender de Hollow Knight, et la Fournaise la Première Flamme de Dark Souls. Les concepts restent ; leur image doit rester la leur.
- Les ateliers : compétences cette semaine, puis cartes, puis synergies. Les lignes de lore des cartes viendront à la fin. La ligne « attend la saison qui ne vient pas », qui revient dans une douzaine de fiches, sera variée à cette occasion.
- La vérification officielle du nom Ambersong avant un dépôt.
- Les prochains questionnaires pour le reste de l'équipe.
