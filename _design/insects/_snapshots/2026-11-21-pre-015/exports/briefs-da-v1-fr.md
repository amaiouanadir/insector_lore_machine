# Insector — Briefs DA v1

_Pour Hamza et l'équipe artistique · 2026-11-15 · Proposition à discuter. Seule source de vérité des modèles : les vues de `nadir/tripo_export/`._

> **En bref :** 21 modèles sont faits, 6 restent à guider. Ce document regroupe, sans ouvrir les 72 pages des fiches : les règles de la DA en une page, l'état des 27 Insectors avec les points à vérifier, puis les 6 briefs à guider. Chaque brief vient de la fiche de l'insecte (PDF des fiches, version FR).

## 1. Les règles de la DA en une page
_Résumé de `Insector_DA_Cadrage_V03_HollowKnight.md` (DA v0.3). En cas de doute, ce document fait foi._

- **Anatomy Lock :** une fiche anatomique est validée avant toute génération. Un bipède a **exactement 2 bras et 2 jambes** ; pas de paire de pattes en plus. Antennes, ailes et abdomen (toujours à l'arrière) sont fixés dans la fiche.
- **Symmetry Lock :** corps, chitine, motifs et couleurs en **miroir 1:1**. Seule exception : **une arme, un bouclier ou un outil séparé et amovible**.
- **Wings Lite :** zéro aile pour une espèce sans ailes ; sinon **une aile simple par côté**, en miroir, une racine visible, peu de nervures. Deux paires seulement si l'espèce l'exige et que la fiche le dit. **Jamais d'ailes en cape.**
- **Mouthless :** aucune bouche, aucun sourire, aucune mandibule, aucune dent. L'expression passe par les yeux, la tête, les antennes et la posture.
- **Organic Chitin First :** un Insector n'est pas un humanoïde habillé. **Aucun vêtement ni pseudo-vêtement** : cape, jupe, écharpe, ceinture, sacoche, chapeau, casque porté, tissu. La protection est de la chitine intégrée au corps.
- **Matières et couleurs :** une couleur dominante, une secondaire, un accent de l'élément ; les masses se lisent en niveaux de gris.
- **Armes :** une arme principale séparée seulement si elle rend le rôle lisible, avec un point de prise stable.
- **Livraison :** quatre vues orthographiques de la même géométrie (avant, gauche, dos, droite), plus les accessoires seuls, dans `nadir/tripo_export/<nom>/`.
- **Règles venues du lore :** les Invités sont lisses, ronds et couleur miel ; **aucun Insector ne doit leur ressembler** (chenilles comprises). Pas de miel ni d'ambre dans la sphère de Bullatom.

## 2. État des 27 Insectors

| Insector · modèle | Élément · rôle | Espèce | Vues dans `nadir/tripo_export/` | À vérifier |
|---|---|---|---|---|
| **Pyrotom** · FAIT | FEU · Physique | fourmi de feu rouge (*Solenopsis invicta*) | 4 vues + pose |  |
| **Jabatom** · FAIT | FEU · Physique (bagarreur) | coccinelle asiatique (*Harmonia axyridis*) | 4 vues |  |
| **Cindertom** · FAIT | FEU · Magique | coccinelle à sept points (*Coccinella septempunctata*) | 4 vues + pose, sceptre |  |
| **Bombardotom** · À GUIDER | FEU · Contrôleur | coléoptère bombardier africain (*Stenaptinus insignis*) | — | Anciennes vues retirées de `nadir/tripo_export/` |
| **Fulgitom** · FAIT | FOUDRE · Assassin | criquet pèlerin, phase solitaire (*Schistocerca gregaria*) | 4 vues + pose, ailes | **Ceinture de tissu avec un pan devant, et sacoche à la hanche (pose)** : objets portés, contraires à « Organic Chitin First ». Proposition : bande de chitine, pas de sacoche |
| **Capacitom** · FAIT | FOUDRE · Contrôleur | frelon oriental (*Vespa orientalis*) | 4 vues + pose, ailes, sceptre | 4 ailes (exception, comme Lustratom) ; plaques de hanches évasées en jupe et pieds en pointe de talon : à vérifier face à « pas de pseudo-vêtement » |
| **Indratom** · FAIT | FOUDRE · Physique | lucane doré (*Lamprima aurata*) | 4 vues |  |
| **Geotom** · FAIT | TERRE · Tank | byrrhe, ou coléoptère-pilule (Byrrhidae, p. ex. *Byrrhus pilula*) | 4 vues | Modèle à refaire (Hamza, revue E4) ; la fiche reste valable jusqu'aux nouvelles vues |
| **Tectotom** · FAIT | TERRE · Contrôleur | courtilière (*Gryllotalpa*), proposée d'après les vues (avant : fourmi magnan (*Dorylus*)) | 4 vues + pose | Espèce à confirmer : les vues montrent une courtilière, la bible dit encore fourmi légionnaire (revue B10) |
| **Arenatom** · À GUIDER | TERRE · Physique | scorpion à queue épaisse (*Androctonus*), un scorpion du désert d'Afrique du Nord | 4 vues | Les vues actuelles (larve de fourmilion) passent à Termitom ; le scorpion est à modéliser |
| **Termitom** · À GUIDER | TERRE · Contrôleur | termite champignonniste (*Macrotermes*) | — | Pas encore de dossier `termitom/` |
| **Lignotom** · FAIT | PLANTE · Tank | lucane cerf-volant (*Lucanus cervus*) | 4 vues + pose |  |
| **Bullatom** · FAIT | EAU · Contrôleuse (soigneuse jusqu'à la V8) | fourmi pot-de-miel (*Myrmecocystus*), caste des repletes | 4 vues | Sphère transparente : écart à la DA pilote, gardé (le modèle l'emporte) |
| **Pelagotom** · FAIT | EAU · Tank | grand dytique (*Dytiscus marginalis*) | 4 vues + bouclier, épée | Épée et bouclier : deux objets séparés (la DA en prévoit un seul, arme ou bouclier) |
| **Sillatom** · FAIT | EAU · Physique | agrion jouvencelle (*Coenagrion puella*) | 4 vues |  |
| **Lustratom** · FAIT | EAU · Soutien | éphémère (Ephemeroptera) | 4 vues + pose, sceptre, ailes | 4 ailes : exception déjà validée |
| **Herbatom** · FAIT | PLANTE · Contrôleur | charançon (Curculionidae) | 4 vues |  |
| **Spinotom** · FAIT | PLANTE · Physique | phasme feuille épineux (*Extatosoma tiaratum*) | 4 vues | Le dossier s'appelle `spinatom/` (faute de frappe ?) |
| **Phyllatom** · FAIT | PLANTE · Assassin | mante fantôme (*Phyllocrania paradoxa*) | 4 vues |  |
| **Frimatom** · FAIT | GLACE · Contrôleur | cigale périodique (*Magicicada*) | 4 vues + pose, sceptre |  |
| **Cryotom** · FAIT | GLACE · Magique | embie, ou tisseuse de soie (Embioptera) | 4 vues + pose |  |
| **Givrotom** · FAIT | GLACE · Soutien | chenille ours laineux arctique (*Gynaephora groenlandica*) | 4 vues + pose |  |
| **Aerotom** · FAIT | VENT · Assassin | aeschne, libellule chasseuse (*Aeshna*) | 4 vues + pose, ailes, sceptre |  |
| **Noctutom** · FAIT | VENT · Contrôleur | papillon bogong (*Agrotis infusa*) | 4 vues + pose |  |
| **Vespatom** · À GUIDER | VENT · Tank | Espèce réelle **[PROPOSITION]** : poliste gaulois (*Polistes dominula*) | — | Pas encore de vues |
| **Filatom** · À GUIDER | FOUDRE · Contrôleur | araignée naine (*Erigone atra*), une linyphie qui voyage au bout d'un fil | — | Pas encore de vues |
| **Sanguitom** · À GUIDER | VENT · Physique | moustique commun (*Culex pipiens*), femelle | — | Pas encore de vues |

## 3. Points à trancher sur les modèles faits
- **Fulgitom :** la ceinture de tissu et la sacoche vont contre la règle « pas de vêtement ». Proposition : une bande de chitine à la taille (comme pour Bombardotom v2), pas de sacoche.
- **Capacitom :** quatre ailes, comme Lustratom. On garde l'exception ? Les plaques des hanches et les pieds en talon se lisent-ils bien comme de la chitine ?
- **Pelagotom :** épée et bouclier, deux objets séparés. On garde les deux ?
- **Tectotom :** courtilière (vues) ou fourmi légionnaire (bible) ? (revue B10)
- **Dossier `spinatom/` :** le renommer en `spinotom/` ?

<!-- pagebreak -->

## 4. Bombardotom : nouveau modèle demandé (revue E8) : brief v2 sans objets portés

<!-- stamp|guide|À GUIDER|Brief : fiche Bombardotom| -->

_FEU · Contrôleur · Les Attiseurs · coléoptère bombardier africain (*Stenaptinus insignis*)_

> **Verbe :** ébouillante, fend les carapaces et étouffe sous la cendre.
> **Pitch :** l'artificier joyeux dont le ventre est une petite fournaise.

Modèle = À GUIDER (DA v0.3). **Un nouveau modèle est demandé (Hamza, 2026-11-10, revue E8) :** le premier modèle (vues dans `nadir/tripo_export/bombardotom/`, 2026-11-08) est trop loin de la DA générale du jeu : un humanoïde fin avec des lunettes, une ceinture de cuir, une sacoche et une écharpe rouge à flammes. Ce brief garde ce qui marchait (palette, taches crème, l'abdomen lumineux et sa double buse) et fait passer le « bricoleur » dans le corps et les effets.

| Champ | Proposition |
|---|---|
| Promesse émotionnelle | Artisan joueur ; l'ami à qui on demande de réparer les choses |
| Silhouette | Compact et lourd du bas : un gros abdomen arrondi sous des élytres fermés, des épaules étroites, de courtes jambes arquées. Lisible en ombre pleine : un petit corps sur une grosse « chaudière » ronde |
| 3 marqueurs d'espèce | Élytres sombres et brillants fermés sur l'abdomen, avec des taches crème en paires symétriques ; un bout d'abdomen ambre lumineux avec une **double buse** ; de longues pattes fines et des antennes filiformes |
| Organe ou objet emblématique | La double buse (organe, pas d'outil). La chaleur qu'elle relâche est un **VFX** : de courts panaches de vapeur qui traînent derrière lui comme une écharpe, jamais du tissu |
| Geste de personnalité | Au repos : tapote son abdomen d'une phalange et écoute. Petit geste : se penche loin de sa propre chaleur, puis regarde en arrière, les yeux brillants et contents |
| Palette | Bleu-noir / taches crème / lueur ambre (comme sur le premier modèle, qui était conforme) |
| Promesse d'évolution | Deux petits orifices fermés au bout de l'abdomen sur la forme de base |
| Modèle approuvé le plus proche | **Pyrotom** pour l'abdomen segmenté lumineux et le fini des Attiseurs ; **Cindertom** pour les élytres fermés autour du corps et l'échelle |

**Ce que le bricoleur garde, sans objets portés**
- Les lunettes deviennent de **grands yeux ronds ambre** à l'éclat de verre (ses propres yeux).
- La ceinture devient une **bande de chitine crème** autour de la taille, qui fait partie du corps.
- La sacoche, les outils et les fioles deviennent des **accessoires VFX** dans ses attaques (ferraille, étincelles), jamais portés.
- L'écharpe devient le **panache de vapeur** de la buse (VFX).

**Verrou d'anatomie**
| Champ | Base | Évolué |
|---|---|---|
| Type de corps | Bipède | Bipède |
| Bras / jambes | 2 / 2 | 2 / 2 |
| Antennes | 2, longues et fines, droites | 2, pareil |
| Ailes | 1 par côté : élytre simple, fermé sur l'abdomen | 1 par côté, pareil, un peu évasé à l'arrière |
| Abdomen | Arrière, arrondi, joints lumineux, double buse au bout | Arrière, même forme, buses orientables plus larges |
| Arme ou outil (séparé) | Aucun : l'abdomen est l'instrument | Aucun |
| Interdits spécifiques | Ni lunettes, ni ceinture, ni sacoche, ni écharpe, ni aucun objet porté ; ni bouche ni mandibules ; pas de taches asymétriques ; les élytres ne doivent pas se lire comme une cape | Pas de buse d'un seul côté ; pas de membres en plus |

**Vues à livrer** (comme dans `nadir/tripo_export/`) : face (avant), dos (dos), gauche (gauche), droite (droite). Pas d'outil séparé.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtements ni de pseudo-vêtements ; symétrie gauche/droite parfaite ; ailes simples.

<!-- pagebreak -->

## 5. Arenatom : l'espèce change : un scorpion (revue F1)

<!-- stamp|guide|À GUIDER|Brief : fiche Arenatom| -->

_TERRE · Physique · Les Profonds · scorpion à queue épaisse (*Androctonus*), un scorpion du désert d'Afrique du Nord_

> **Verbe :** attend en garde, répond et pique.
> **Pitch :** le duelliste patient du sable : celui qui frappe en second, et ne pique que s'il le faut.

Modèle = À GUIDER (DA v0.3). **Espèce changée par l'équipe (Hamza, 2026-11-10) :** Arenatom devait être un scorpion dès le départ, « le roi des contres et du poison ».
Le modèle actuel (la larve de fourmilion de `nadir/tripo_export/arenatom/`) passe à **Termitom**, avec ou sans modifications.

| Champ | Proposition |
|---|---|
| Promesse émotionnelle | Un duelliste fier et calme ; un défi poli, avec un dard à la fin |
| Silhouette | Stance basse et large ; lourdes pinces levées en garde devant la poitrine ; une queue épaisse et segmentée qui s'enroule au-dessus du dos et finit par un dard rond. Lisible en ombre pleine : deux pinces levées et une queue en crochet |
| 3 marqueurs d'espèce | Les pinces (les pédipalpes) en guise de mains ; la grosse queue segmentée avec sa vésicule à venin et son dard ; une petite paire d'organes en peigne (peignes) sous les hanches |
| Organe ou objet emblématique | La queue et son dard (organe, pas d'arme séparée) |
| Geste de personnalité | Au repos : en garde, pinces levées, la queue qui se balance lentement. Petit geste : croise les pinces et salue l'adversaire avant et après un combat |
| Palette | Dominante ocre sable ; secondaire brun sombre (bout des pinces, derniers anneaux de la queue) ; accent lueur bleu-vert douce sur le dard (la fluorescence des vrais scorpions) |
| Promesse d'évolution | Une légère ligne bleu-vert le long du dard sur la forme de base |
| Modèle approuvé le plus proche | **Tectotom** pour les membres avant lourds, la stance basse et le fini terre ; **Pyrotom** pour l'arrière segmenté et l'échelle |

**Verrou d'anatomie**
| Champ | Base | Évolué |
|---|---|---|
| Type de corps | Bipède | Bipède |
| Bras / jambes | 2 / 2 (les bras finissent en pinces) | 2 / 2 |
| Antennes | 0 : les scorpions n'en ont pas (des yeux sur le dessus de la tête à la place) | 0, pareil |
| Ailes | 0 | 0 |
| Abdomen | Arrière : la queue (métasome), enroulée au-dessus du dos, dard au bout | Arrière, plus longue et plus lourde, dard lumineux |
| Arme ou outil (séparé) | Aucun : la queue est l'arme | Aucun |
| Interdits spécifiques | Ni chélicères ni bouche ; pas de pattes de marche en plus ; les pinces doivent se lire comme ses propres mains, pas comme des gants ; le dard ne doit pas goutter | Pas de pinces asymétriques ; pas de deuxième queue |

**Vues à livrer** (comme dans `nadir/tripo_export/`) : face (avant), dos (dos), gauche (gauche), droite (droite). Pas d'outil séparé.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtements ni de pseudo-vêtements ; symétrie gauche/droite parfaite ; ailes simples.

<!-- pagebreak -->

## 6. Termitom : recevra le modèle actuel d'Arenatom, avec ou sans retouches (revue F2)

<!-- stamp|guide|À GUIDER|Brief : fiche Termitom| -->

_TERRE · Contrôleur · Les Profonds · termite champignonniste (*Macrotermes*)_

> **Verbe :** construit des murs et les traverse.
> **Pitch :** l'architecte qui bâtit des termitières fraîches dans un monde qui a oublié le froid.

**Modèle (Hamza, 2026-11-10) :** Termitom recevra le modèle actuel d'Arenatom (la larve de fourmilion de `nadir/tripo_export/arenatom/` : un énorme abdomen rond et crème, des boucliers d'avant-bras en écailles de pierre, des membres brun-orangé), avec ou sans modifications. Un corps pâle et renflé va bien à un termite. Cette fiche le décrira quand ses vues seront dans `nadir/tripo_export/termitom/` ; d'ici là, le brief ci-dessous reste.

**Note :** l'ancien modèle de Termitom dans le jeu n'est pas conforme à la DA (il ne respecte pas le contrat 2 bras / 2 jambes). Un **nouveau modèle sera réalisé** à partir de ce brief ; ne pas réutiliser l'ancien.

| Champ | Proposition |
|---|---|
| Promesse émotionnelle | Hôtesse douce et attentive ; une bâtisseuse en qui on a confiance |
| Silhouette | Droite et aux contours doux : tête arrondie, torse trapu, long abdomen pâle derrière qui pend bas ; une petite truelle dans une main. Lisible comme une poire surmontée d'une tête |
| 3 marqueurs d'espèce | Antennes droites, en perles ; tête arrondie roux ; abdomen pâle, mou et segmenté |
| Organe ou objet emblématique | Une petite truelle de maçon séparée (rigide, détachable) tenue dans une main |
| Geste de personnalité | Au repos : tapote le sol à plat avec la truelle. Petit geste : tape un mur, écoute, hoche la tête |
| Palette | Dominante roux / ocre (tête, membres) ; secondaire crème (abdomen) ; accent brun argile |
| Promesse d'évolution | Deux petites bosses sur les épaules de la forme de base qui deviendront les tours |
| Modèle approuvé le plus proche | **Arenatom** pour l'échelle, le fini et l'abdomen pâle annelé contre une tête et des membres roux (garder l'abdomen de Termitom long et bas, pas une grosse boule ronde) ; **Sillatom** pour un fin outil séparé tenu en main (ici une truelle) |

**Fiche anatomique**
| Champ | Base | Évoluée |
|---|---|---|
| Type de corps | Bipède | Bipède |
| Bras / jambes | **2 / 2** (contraignant : DA §3, §8) | 2 / 2 |
| Antennes | 2, simples, droites, en perles | 2, simples, identiques, un peu plus longues |
| Ailes | **0** | 0 (une forme ailée d'imago n'est pas utilisée) |
| Abdomen | **1 abdomen pâle segmenté à l'arrière** ; pas de pattes en plus dessous | 1, identique, bandé |
| Arme ou outil (séparé) | Truelle de maçon | Truelle plus grande |
| Interdits spécifiques | **Pas de version 4 pattes ou 2 bras / 4 pattes (NON CONFORME)** ; pas de mandibules (mâchoires de soldat, rostre des nasutes) ; pas d'ailes | Pas de pattes en plus sous l'abdomen ; pas de tours asymétriques |

**Vues à livrer** (comme dans `nadir/tripo_export/`) : face (avant), dos, gauche, droite, plus la truelle seule.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtement ni de pseudo-vêtement ; symétrie gauche/droite parfaite ; ailes simples.

<!-- pagebreak -->

## 7. Vespatom : fiche de concept n°5 de l'équipe, pas encore de vues

<!-- stamp|guide|À GUIDER|Brief : fiche Vespatom| -->

_VENT · Tank · Les Derniers du Givre **[PROPOSITION]** · Espèce réelle **[PROPOSITION]** : poliste gaulois (*Polistes dominula*)_

> **Verbe :** tient la ligne derrière une bulle d'air.
> **Pitch :** la dernière garde d'un nid qui devait se vider à chaque automne.

Modèle = À GUIDER (DA v0.3). La planche « flottant » de Hamza (2026-11-04) montre cinq essais ; l'équipe (Saad) a retenu le **n°5** : fin plutôt que massif, ce qui va avec la légèreté de l'air.
Un tank n'a pas besoin d'être lourd : son poids est dans le bouclier, pas dans le corps.

| Champ | Proposition |
|---|---|
| Promesse émotionnelle | La garde calme derrière laquelle on se cache ; légère, mais elle ne cède pas |
| Silhouette | Grande, élancée, légèrement flottante ; longues ailes étroites levées derrière ; la lance tenue droite sur le côté (concept n°5) |
| 3 marqueurs d'espèce | « Taille de guêpe » étroite entre thorax et abdomen ; chevrons noirs sur un abdomen pâle ; longues ailes étroites repliées dans la longueur |
| Organe ou objet emblématique | Une lance séparée à lame sarcelle pâle |
| Geste de personnalité | Au repos : lance au sol, la tête tourne lentement pour surveiller les deux côtés. Petit geste : un bref battement d'ailes qui chasse la poussière |
| Palette | Dominante blanc crème / secondaire or-brun et chevrons noirs / accent sarcelle pâle (volutes de vent, lame), comme sur le concept n°5 |
| Promesse d'évolution | Deux bandes sombres discrètes déjà sur l'abdomen ; l'amorce d'un second tranchant sur la lance |
| Modèle approuvé le plus proche | **Aerotom** pour la finition aérienne et légère (même élément) ; **Pelagotom** pour un tank qui garde avec une arme et une compétence de bouclier |

**Verrou d'anatomie**
| Champ | Base | Évoluée |
|---|---|---|
| Type de corps | Bipède (posture flottante permise) | Bipède |
| Bras / jambes | 2 / 2 | 2 / 2 |
| Antennes | 2, longues, légèrement courbes | 2, plus longues, bouts enroulés |
| Ailes | 1 par côté, longues et étroites, translucides | 2 par côté (en lames), translucides |
| Abdomen | Arrière, pointu, chevrons noirs, pas de dard visible | Arrière, idem, bandes plus franches |
| Arme ou outil (séparé) | Lance | Lance à seconde lame |
| Interdits spécifiques | Pas de bouche ni de mandibules ; pas de dard visible (elle garde, elle ne pique pas) ; la fourrure et les rubans de vent ne doivent pas se lire comme une jupe ou une cape | Idem |

**Effet visuel du bouclier (idée de Saad, pour *Bouclier alvéolaire*) :** une bulle d'air se referme autour de Vespatom **et** de chaque allié protégé, avec un léger motif hexagonal en surface, comme les alvéoles d'un nid de papier.
La bulle éclate dans une bouffée de vent quand le bouclier casse.

**Vues à livrer** (comme `nadir/tripo_export/`) : avant, dos, gauche, droite, plus la lance seule.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtements ni de pseudo-vêtements ; symétrie gauche/droite parfaite ; ailes simples.

<!-- pagebreak -->

## 8. Filatom : nouvel Insector proposé : araignée FOUDRE (revue F4)

<!-- stamp|guide|À GUIDER|Brief : fiche Filatom| -->

_FOUDRE · Contrôleur · Les Profonds · araignée naine (*Erigone atra*), une linyphie qui voyage au bout d'un fil_

> **Verbe :** attache l'ennemi à ses propres pas.
> **Pitch :** la petite tisseuse qui vole sur l'orage, et qui ne lâche jamais personne.

Modèle = À GUIDER (DA v0.3). Nouvel insecte demandé par l'équipe (Hamza, 2026-11-10) : une araignée dont les fils forcent les cibles à bouger avec elle.

| Champ | Proposition |
|---|---|
| Promesse émotionnelle | Une petite amie vive et sans peur ; celle qui vous tient la main dans la foule |
| Silhouette | Petite et légère, droite ; un grand abdomen rond derrière ; quatre fines épines repliées le long du dos comme des doigts fermés. Lisible en ombre pleine : une petite silhouette au dos rond et à la couronne d'épines |
| 3 marqueurs d'espèce | Abdomen rond et brillant avec des filières au bout ; les quatre pattes en plus repliées en épines dorsales (8 membres en tout) ; deux courts pédipalpes près du visage (pas d'antennes : les araignées n'en ont pas) |
| Organe ou objet emblématique | Les filières et le fil qu'elles laissent partir (organe, pas d'outil séparé) : un fil lumineux qui traîne depuis le bout de l'abdomen |
| Geste de personnalité | Au repos : tire doucement sur un fil invisible et sourit des yeux. Petit geste : lève l'abdomen vers le ciel pour tâter l'air (la « pointe des pieds » du voyage) |
| Palette | Dominante noir-brun brillant ; secondaire gris soie pâle (marques de l'abdomen) ; accent blanc-violet d'orage sur les fils et les filières |
| Promesse d'évolution | Le bout des quatre épines dorsales porte de minuscules perles lumineuses, le début de la voile |
| Modèle approuvé le plus proche | **Cryotom** pour les organes de soie lus comme le corps (pas des outils) ; **Cindertom** pour la petite silhouette vive au dos rond et l'échelle |

**Verrou d'anatomie**
| Champ | Base | Évolué |
|---|---|---|
| Type de corps | Bipède | Bipède |
| Bras / jambes | 2 / 2, plus 4 épines dorsales repliées (les autres pattes) | 2 / 2, les 4 épines ouvertes |
| Antennes | 0 : deux courts pédipalpes près du visage à la place | 0, pareil |
| Ailes | 0 | 0 (la voile de fils est un VFX) |
| Abdomen | Arrière, grand et rond, filières au bout | Arrière, pareil, filières plus lumineuses |
| Arme ou outil (séparé) | Aucun : le fil est l'instrument | Aucun |
| Interdits spécifiques | Pas de crochets, pas de chélicères, pas de bouche ; pas d'aspect poilu « mygale » ; les épines dorsales ne doivent pas se lire comme des bras en plus ; pas de toile portée comme une cape | Pas d'épines asymétriques ; la voile reste un VFX, pas une aile |

**Vues à livrer** (comme dans `nadir/tripo_export/`) : face (avant), dos (dos), gauche (gauche), droite (droite). Pas d'outil séparé.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtements ni de pseudo-vêtements ; symétrie gauche/droite parfaite ; ailes simples.

<!-- pagebreak -->

## 9. Sanguitom : nouvel Insector proposé : moustique VENT (revue F4)

<!-- stamp|guide|À GUIDER|Brief : fiche Sanguitom| -->

_VENT · Physique · Les Marais · moustique commun (*Culex pipiens*), femelle_

> **Verbe :** reprend en vie ce qu'elle donne en coups.
> **Pitch :** la danseuse du soir sur l'étang, qui emprunte toujours un peu plus qu'elle ne rend.

Modèle = À GUIDER (DA v0.3). Nouvel insecte demandé par l'équipe (Hamza, 2026-11-10) : un moustique avec une mécanique de vol de vie.

| Champ | Proposition |
|---|---|
| Promesse émotionnelle | Une danseuse charmante et dangereuse ; l'amie qui prend toujours la dernière bouchée |
| Silhouette | Très fine et grande, sur de longues pattes fines rayées ; corps étroit ; deux longues ailes étroites ; un abdomen fin. Lisible en ombre pleine : une danseuse mince avec une longue aiguille |
| 3 marqueurs d'espèce | Deux ailes étroites à écailles et deux petits balanciers derrière elles (haltères) ; de longues pattes fines à bandes pâles ; des antennes légèrement plumeuses (les fines de la femelle, pas les grands plumets du mâle) |
| Organe ou objet emblématique | Une **rapière-aiguille** séparée, tenue à la main : la trompe devenue outil, pour que le visage n'ait pas de pièce buccale (DA). L'abdomen brille rubis quand elle boit |
| Geste de personnalité | Au repos : flotte un peu, ailes qui bourdonnent, passe d'un pied à l'autre comme une danseuse. Petit geste : fait tourner la rapière et salue, puis fait un clin d'œil |
| Palette | Dominante brun-beige de crépuscule ; secondaire bandes crème pâle (pattes, abdomen) ; accent lueur rubis douce (abdomen quand elle boit), jamais de gouttes rouge sang |
| Promesse d'évolution | Une fine ligne rubis le long de l'abdomen sur la forme de base |
| Modèle approuvé le plus proche | **Sillatom** pour la duelliste fine et légère sur de longues pattes (la demoiselle) ; **Aerotom** pour le fini VENT, les ailes étroites et l'arme tenue |

**Verrou d'anatomie**
| Champ | Base | Évolué |
|---|---|---|
| Type de corps | Bipède | Bipède |
| Bras / jambes | 2 / 2 | 2 / 2 |
| Antennes | 2, fines, légèrement plumeuses | 2, pareil |
| Ailes | 1 par côté, étroite et écailleuse (les vraies mouches ont 2 ailes), plus 2 petits haltères | 1 par côté, plus longue, frange d'écailles pâles |
| Abdomen | Arrière, fin, à bandes | Arrière, pareil, lueur rubis |
| Arme ou outil (séparé) | Rapière-aiguille (la trompe devenue outil) | Pareil, plus longue et plus fine |
| Interdits spécifiques | **Pas de trompe sur le visage** (pas de bouche, DA) ; pas de gouttes de sang, rien de gore ; pas d'antennes plumeuses de mâle ; la rapière ne doit pas se lire comme une seringue | Pas d'ailes en plus ; pas de sang |

**Vues à livrer** (comme dans `nadir/tripo_export/`) : face (avant), dos (dos), gauche (gauche), droite (droite), plus la rapière-aiguille seule.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtements ni de pseudo-vêtements ; symétrie gauche/droite parfaite ; ailes simples.
