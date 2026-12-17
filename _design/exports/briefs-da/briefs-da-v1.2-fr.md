# Ambersong (Insector) — Briefs DA v1.2

_Pour Hamza et l'équipe artistique · v1.2, 2026-11-21, avec les décisions de la réunion (plus d'évolution, concepts gardés). Seule source de vérité des modèles : les vues de `nadir/tripo_export/`._

> **En bref :** 22 modèles sont faits, 5 restent à guider. Ce document regroupe, sans ouvrir les 72 pages des fiches : les règles de la DA en une page, l'état des 27 Insectors avec les points à vérifier, puis les 5 briefs à guider. **Plus d'évolution** (réunion du 2026-11-21) : chaque insectom garde sa forme ; les lignes « forme évoluée » des briefs sont retirées. Chaque brief vient de la fiche de l'insecte (PDF des fiches, version FR).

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
| **Fulgitom** · FAIT | FOUDRE · Assassin | criquet pèlerin, phase solitaire (*Schistocerca gregaria*) | 4 vues + pose, ailes | **Décidé (D1)** : la ceinture de tissu devient une bande de chitine, la sacoche disparaît |
| **Capacitom** · FAIT | FOUDRE · Contrôleur | frelon oriental (*Vespa orientalis*) | 4 vues + pose, ailes, sceptre | **Décidé (D2)** : les 4 ailes restent ; hanches et pieds à garder lisibles comme de la chitine |
| **Indratom** · FAIT | FOUDRE · Physique | lucane doré (*Lamprima aurata*) | 4 vues |  |
| **Geotom** · À GUIDER | TERRE · Tank | bousier rouleur (*Scarabaeus*) | 4 vues | **Décidé (D9)** : devient un bousier ; les vues actuelles (byrrhe) restent pour mémoire |
| **Tectotom** · FAIT | TERRE · Contrôleur | courtilière (*Gryllotalpa*) (équipe, 2026-11-21, revue R6 ; c'était une fourmi magnan) | 4 vues + pose | **Décidé (R6)** : courtilière, comme les vues |
| **Arenatom** · À GUIDER | TERRE · Physique | scorpion à queue épaisse (*Androctonus*), un scorpion du désert d'Afrique du Nord | 4 vues | Les vues actuelles (larve de fourmilion) passent à Termitom ; le scorpion est à modéliser (D5 validé) |
| **Termitom** · À GUIDER | TERRE · Contrôleur (bâtisseur et cogneur hybride, proposition) | termite champignonniste (*Macrotermes*) | — | Pas encore de dossier `termitom/` |
| **Lignotom** · FAIT | PLANTE · Tank | lucane cerf-volant (*Lucanus cervus*) | 4 vues + pose |  |
| **Bullatom** · FAIT | EAU · Contrôleuse (soigneuse jusqu'à la V8) | fourmi pot-de-miel (*Myrmecocystus*), caste des repletes | 4 vues | Sphère transparente : écart à la DA pilote, gardé (le modèle l'emporte) |
| **Pelagotom** · FAIT | EAU · Tank | grand dytique (*Dytiscus marginalis*) | 4 vues + bouclier, épée | **Décidé (D3)** : épée et bouclier gardés |
| **Sillatom** · FAIT | EAU · Physique | agrion jouvencelle (*Coenagrion puella*) | 4 vues |  |
| **Lustratom** · FAIT | EAU · Soutien | éphémère (Ephemeroptera) | 4 vues + pose, sceptre, ailes | 4 ailes : exception déjà validée |
| **Herbatom** · FAIT | PLANTE · Contrôleur | charançon (Curculionidae) | 4 vues |  |
| **Spinotom** · FAIT | PLANTE · Physique | phasme feuille épineux (*Extatosoma tiaratum*) | 4 vues | **Décidé (D10)** : renommer le dossier `spinatom/` en `spinotom/` |
| **Phyllatom** · FAIT | PLANTE · Assassin | mante fantôme (*Phyllocrania paradoxa*) | 4 vues |  |
| **Frimatom** · FAIT | GLACE · Contrôleur | cigale périodique (*Magicicada*) | 4 vues + pose, sceptre |  |
| **Cryotom** · FAIT | GLACE · Magique | embie, ou tisseuse de soie (Embioptera) | 4 vues + pose |  |
| **Givrotom** · FAIT | GLACE · Soutien | chenille ours laineux arctique (*Gynaephora groenlandica*) | 4 vues + pose |  |
| **Aerotom** · FAIT | VENT · Assassin | aeschne, libellule chasseuse (*Aeshna*) | 4 vues + pose, ailes, sceptre |  |
| **Noctutom** · FAIT | VENT · Contrôleur | papillon bogong (*Agrotis infusa*) | 4 vues + pose |  |
| **Vespatom** · À GUIDER | VENT · Tank | Espèce réelle **[PROPOSITION]** : poliste gaulois (*Polistes dominula*) | — | Pas encore de vues |
| **Filatom** · FAIT | FOUDRE · Contrôleur | araignée naine (*Erigone atra*), une linyphie qui voyage au bout d'un fil | 4 vues + pose | **Gardé tel quel (réunion du 2026-11-21)** : pattes dorsales déployées, talons lus comme une pièce d'armure |
| **Sanguitom** · FAIT | VENT · Physique | moustique commun (*Culex pipiens*), femelle | 4 vues + pose, rapier | **Gardé tel quel (réunion du 2026-11-21)** : antennes plumeuses et trompe gardées, talons lus comme une pièce d'armure |

## 3. Décisions DA de l'équipe (Hamza, questionnaire du 2026-11-21)
- **Fulgitom (D1) :** la ceinture de tissu devient une bande de chitine, la sacoche disparaît.
- **Capacitom (D2) :** les quatre ailes restent (exception, comme Lustratom) ; hanches et pieds lisibles comme de la chitine.
- **Pelagotom (D3) :** épée et bouclier gardés.
- **Bombardotom (D4), Arenatom (D5), Vespatom (D8) :** briefs validés (voir plus bas). Filatom (D6) et Sanguitom (D7) sont faits.
- **Geotom (D9) :** devient un bousier avec sa boule, en tank ; nouveau modèle (son kit final garde Poussée, Provocation et Séisme).
- **Dossier `spinatom/` (D10) :** à renommer en `spinotom/`.
- **Illustrations aquarelle de la Collection (D11) :** mêmes règles que les modèles.
- **Tectotom (R6) :** courtilière, comme les vues.
- **Réunion du 2026-11-21 :** **plus d'évolution**, les insectoms gardent leur forme ; les concepts de **Filatom et Sanguitom sont gardés tels quels** (leurs modèles sont dans le jeu depuis le 2026-11-17) ; les **talons** sont acceptés et se lisent comme une pièce d'armure ; les **proportions** restent celles des concepts ; Spinotom validé (D10).

<!-- pagebreak -->

## 4. Geotom : devient un bousier avec sa boule, en tank (revue D9) : nouveau modèle (le kit final existe)

<!-- stamp|guide|À GUIDER|Brief : fiche Geotom| -->

_TERRE · Tank · Les Profonds · bousier rouleur (*Scarabaeus*)_

> **Verbe :** attire tous les coups sur sa boule, et repousse l'ennemi.
> **Pitch :** le mur vivant des Profonds, et la boule qu'il ne lâche jamais.

Modèle = À GUIDER (DA v0.3). **Un nouveau modèle est demandé (Hamza, 2026-11-21, revue D9) :** Geotom devient un bousier ; « avec sa boule, il serait bien en tank ».
Les vues actuelles de `nadir/tripo_export/geotom/` (le byrrhe) restent pour mémoire et ne sont pas reprises.

| Champ | Proposition |
|---|---|
| Promesse émotionnelle | Un gardien dévoué et inébranlable : un mur avec un cœur (la boule) |
| Silhouette | Large et bas : thorax large, pattes courtes et puissantes, et une boule ronde haute comme sa taille, tenue à son côté. Lisible en ombre pleine : un scarabée trapu à côté d'une sphère |
| 3 marqueurs d'espèce | Le bouclier de tête en pelle, au bord avant denté (clypéus) ; de larges pattes avant épineuses de fouisseur ; des antennes courtes finies par un petit éventail (massue lamellée) |
| Organe ou objet emblématique | **La boule : un seul accessoire séparé**, en terre tassée et pierre (jamais de bouse à l'écran), qui sert de bouclier et de rocher |
| Geste de personnalité | Au repos : pose une main sur la boule et la fait tourner un peu. Petit geste : grimpe sur la boule et lève les yeux vers le ciel |
| Palette | Dominante bronze sombre aux reflets métalliques (le scarabée) ; secondaire argile et sable (la boule) ; accent ocre chaud (Terre) |
| Modèle approuvé le plus proche | **Tectotom** pour les lourds membres avant de fouisseur et le fini terre ; **Lignotom** pour la masse du tank et la carapace de scarabée |

**Verrou d'anatomie**
| Champ | Base |
|---|---|
| Type de corps | Bipède |
| Bras / jambes | 2 / 2 |
| Antennes | 2, courtes, avec une petite massue en éventail |
| Ailes | 1 par côté : élytre fermé sur l'abdomen |
| Abdomen | Arrière, arrondi, sous les élytres |
| Arme ou outil (séparé) | La boule (terre tassée), tenue au côté ou roulée |
| Interdits spécifiques | Pas de texture de bouse ; ni bouche ni mandibules ; une seule corne centrale au plus ; la boule ne doit pas faire penser au miel ni à l'ambre (les Invités) |

**Vues à livrer** (comme dans `nadir/tripo_export/`) : face (avant), dos, gauche, droite, plus la boule seule.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtement ni de pseudo-vêtement ; symétrie gauche/droite parfaite ; ailes simples.

<!-- pagebreak -->

## 5. Bombardotom : nouveau modèle demandé (revue E8) : brief v2 sans objets portés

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
| Modèle approuvé le plus proche | **Pyrotom** pour l'abdomen segmenté lumineux et le fini des Attiseurs ; **Cindertom** pour les élytres fermés autour du corps et l'échelle |

**Ce que le bricoleur garde, sans objets portés**
- Les lunettes deviennent de **grands yeux ronds ambre** à l'éclat de verre (ses propres yeux).
- La ceinture devient une **bande de chitine crème** autour de la taille, qui fait partie du corps.
- La sacoche, les outils et les fioles deviennent des **accessoires VFX** dans ses attaques (ferraille, étincelles), jamais portés.
- L'écharpe devient le **panache de vapeur** de la buse (VFX).

**Verrou d'anatomie**
| Champ | Base |
|---|---|
| Type de corps | Bipède |
| Bras / jambes | 2 / 2 |
| Antennes | 2, longues et fines, droites |
| Ailes | 1 par côté : élytre simple, fermé sur l'abdomen |
| Abdomen | Arrière, arrondi, joints lumineux, double buse au bout |
| Arme ou outil (séparé) | Aucun : l'abdomen est l'instrument |
| Interdits spécifiques | Ni lunettes, ni ceinture, ni sacoche, ni écharpe, ni aucun objet porté ; ni bouche ni mandibules ; pas de taches asymétriques ; les élytres ne doivent pas se lire comme une cape |

**Vues à livrer** (comme dans `nadir/tripo_export/`) : face (avant), dos (dos), gauche (gauche), droite (droite). Pas d'outil séparé.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtements ni de pseudo-vêtements ; symétrie gauche/droite parfaite ; ailes simples.

<!-- pagebreak -->

## 6. Arenatom : l'espèce change : un scorpion (revue F1)

<!-- stamp|guide|À GUIDER|Brief : fiche Arenatom| -->

_TERRE · Physique · Les Profonds · scorpion à queue épaisse (*Androctonus*), un scorpion du désert d'Afrique du Nord_

> **Verbe :** attend en garde, pique qui le frappe, et affaiblit.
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
| Modèle approuvé le plus proche | **Tectotom** pour les membres avant lourds, la stance basse et le fini terre ; **Pyrotom** pour l'arrière segmenté et l'échelle |

**Verrou d'anatomie**
| Champ | Base |
|---|---|
| Type de corps | Bipède |
| Bras / jambes | 2 / 2 (les bras finissent en pinces) |
| Antennes | 0 : les scorpions n'en ont pas (des yeux sur le dessus de la tête à la place) |
| Ailes | 0 |
| Abdomen | Arrière : la queue (métasome), enroulée au-dessus du dos, dard au bout |
| Arme ou outil (séparé) | Aucun : la queue est l'arme |
| Interdits spécifiques | Ni chélicères ni bouche ; pas de pattes de marche en plus ; les pinces doivent se lire comme ses propres mains, pas comme des gants ; le dard ne doit pas goutter |

**Vues à livrer** (comme dans `nadir/tripo_export/`) : face (avant), dos (dos), gauche (gauche), droite (droite). Pas d'outil séparé.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtements ni de pseudo-vêtements ; symétrie gauche/droite parfaite ; ailes simples.

<!-- pagebreak -->

## 7. Termitom : reçoit le modèle actuel d'Arenatom, à adapter (revue R2)

<!-- stamp|guide|À GUIDER|Brief : fiche Termitom| -->

_TERRE · Contrôleur (bâtisseur et cogneur hybride, proposition) · Les Profonds · termite champignonniste (*Macrotermes*)_

> **Verbe :** bâtit des murs et les fait crouler sur l'ennemi.
> **Pitch :** l'architecte qui bâtit des termitières fraîches dans un monde qui a oublié le froid.

Modèle = À GUIDER. **Décidé (Hamza, 2026-11-21, revue R2) :** Termitom reçoit **le modèle actuel d'Arenatom** (la larve de fourmilion de `nadir/tripo_export/arenatom/`), avec des retouches si besoin.
La fiche le décrira comme FAIT quand ses vues seront dans `nadir/tripo_export/termitom/`. Ce que montre le modèle actuel, et ce qu'il faut adapter :

| Champ | Modèle actuel d'Arenatom | Pour Termitom |
|---|---|---|
| Silhouette | Petite tête et membres fins brun-orangé sous un énorme abdomen rond et crème, qui déborde derrière et sur les côtés ; posture large ; boucliers d'avant-bras en écailles de pierre tenus devant | À garder : un corps lourd et pâle se lit à la fois comme un ouvrier de termitière et comme un cogneur |
| Marqueurs d'espèce | Gros abdomen crème segmenté ; petite tête brun-orangé aux grands yeux ronds et deux longues antennes fines ; boucliers d'avant-bras en écailles de pierre | Antennes **droites et perlées** (termite) ; garder l'abdomen pâle segmenté |
| Organe emblématique | Les deux boucliers d'avant-bras en écailles de pierre (partie du corps) | Ils deviennent des **avant-bras de terre tassée** : ce avec quoi il bâtit et ce avec quoi il pousse. Plus de truelle |
| Palette | Brun-orangé / crème / gris pierre | Tête et membres roux, abdomen crème, accent argile |
| Ailes | Aucune | Aucune (pas de forme ailée) |

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtement ni de pseudo-vêtement ; symétrie gauche/droite parfaite.

<!-- pagebreak -->

## 8. Vespatom : fiche de concept n°5 de l'équipe, pas encore de vues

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
| Modèle approuvé le plus proche | **Aerotom** pour la finition aérienne et légère (même élément) ; **Pelagotom** pour un tank qui garde avec une arme et une compétence de bouclier |

**Verrou d'anatomie**
| Champ | Base |
|---|---|
| Type de corps | Bipède (posture flottante permise) |
| Bras / jambes | 2 / 2 |
| Antennes | 2, longues, légèrement courbes |
| Ailes | 1 par côté, longues et étroites, translucides |
| Abdomen | Arrière, pointu, chevrons noirs, pas de dard visible |
| Arme ou outil (séparé) | Lance |
| Interdits spécifiques | Pas de bouche ni de mandibules ; pas de dard visible (elle garde, elle ne pique pas) ; la fourrure et les rubans de vent ne doivent pas se lire comme une jupe ou une cape |

**Effet visuel du bouclier (idée de Saad, pour *Alvéole*, aujourd'hui Élytre sur soi ou un allié) :** une bulle d'air se referme autour de Vespatom **et** de chaque allié protégé, avec un léger motif hexagonal en surface, comme les alvéoles d'un nid de papier.
La bulle éclate dans une bouffée de vent quand le bouclier casse.

**Vues à livrer** (comme `nadir/tripo_export/`) : avant, dos, gauche, droite, plus la lance seule.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtements ni de pseudo-vêtements ; symétrie gauche/droite parfaite ; ailes simples.
