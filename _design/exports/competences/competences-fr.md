# Insector — Compétences

_Un kit de 4 compétences par insectom, construit à partir de sa personnalité et du lore. Version 0.2 : chiffres fixes, cible obligatoire, nouvelles marques._

## Ce qui change depuis la v0.1
- **Plus de pourcentages dans les compétences.** Dégâts, boucliers, Fureur, vol de vie et dégâts de statut sont des chiffres fixes. Seuls Affaibli, Fragilisé, Rage et le coup de dos restent en %.
- **Nouveau barème :** des dégâts de 4, 6, 8 (et 10 pour quelques gros coups), +4 à chaque palier. Les PV sont recalculés en face.
- **Cible obligatoire ou non :** une nouvelle colonne pour chaque compétence.
- **Paratonnerre devient Électrisé.** Les marques ne se posent plus que sur les cases libres.
- **Kits retouchés :** Aerotom, Cindertom, Frimatom, Fulgitom, Geotom, Givrotom, Herbatom, Indratom, Jabatom, Lustratom, Noctutom, et des zones 3×3.

## Les règles communes
- **4 compétences :** 0 et 1 au niveau 1, 2 au niveau 10, 3 au niveau 20. Pas de mana, pas de passif, pas d'évolution.
- **Attaque de base (0) :** des dégâts seuls ; aucun autre effet.
- **Pas de soin :** aucune compétence ne rend de PV, sauf le vol de vie. On se protège par les boucliers, la Garde, Tenace et le placement.
- **Pas de diagonales** pour le déplacement, les portées, pousser, tirer et charger. Seule la zone **carré 3×3** couvre les diagonales autour de son centre.
- **Recharge :** 1 tour pour la compétence 2, 2 tours pour la 3 ; un tour de plus pour le contrôle dur (Étourdi, Gelé, Paralysie 2 tours). Une compétence 1 peut avoir sa propre recharge.

## Barème des dégâts et des PV (proposition, à fixer en réunion)
- **Dégâts au niveau 1 :** 4 (coup léger, coup multiple ou coup avec un gros effet), 6 (coup moyen, attaques à distance), 8 (coup lourd, attaques de base au corps à corps, compétences 3), 10 (rares gros coups : charges, coup final).
- **Paliers :** une seule règle (à décider) : **+4 aux dégâts** à chaque palier (niveaux 10, 20 et 30), ou +2 par coup pour une compétence à 2 coups ; **+2** pour les boucliers et le vol de vie ; **+1** pour les statuts (Brûlure, Poison, Électrisé, Urticant) et la collision ; +8 pour le plafond de bouclier. Une compétence débloquée plus tard démarre avec les paliers déjà franchis : la compétence 2, débloquée au niveau 10, commence à +4. Les valeurs de chaque insectom sont dans l'annexe.
- **Pourquoi baisser :** aujourd'hui un coup fait de 10 à 23 pour des PV de 40 à 70, soit 2 à 3 coups pour tuer. La cible proposée est **4 à 5 coups**.
- **PV proposés :** environ 60 % des PV actuels, arrondis à un nombre pair (de 24 pour les assassins à 42 pour Geotom). Pour garder 4 à 5 coups aux niveaux suivants, les PV montent d'environ **+16 à chaque palier**.
- **Calcul mental :** Affaibli (−25 %), Fragilisé (+50 %) et Dos (×1,5) s'arrondissent à l'entier inférieur. Avec des bases paires, Fragilisé et Dos tombent juste : 4 → 6, 6 → 9, 8 → 12.

## Ce que chaque compétence doit préciser
- **Nom** FR / EN, et le geste **dans l'histoire**.
- **Type :** corps à corps, distance, charge, saut, ou sans dégâts (soutien, contrôle).
- **Portée** min et max, **forme de zone** (case, ligne, croix, carré 3×3…).
- **Cible :** *unité* (il faut viser une unité), *libre* (on peut viser une case vide), *allié*, *soi*, ou *aucune*. D'autres caractéristiques pourront s'ajouter plus tard : tir en ligne seulement, ligne de vue, portée modifiable ; des cartes pourraient les changer.
- **Dégâts exacts**, ou à défaut **l'effet chiffré**, la **recharge**, et une **description** libre pour le joueur.

## La boîte à outils du jeu
- **Statuts :** Poison, Brûlure, Étourdi, Tenace, Affaibli, Fragilisé, Paralysie, Rage, Fureur X, Électrisé, Ralenti, Engourdi, Inamovible, Gelé, Élytre, Urticant, Attaché, Provocation.
- **Mouvements forcés :** pousser, tirer, charger, sauter, Dispersion.
- **Autres effets :** garde, bouclier, marques, murs, échange de place, action en plus, coups multiples, vol de vie.

## Règles de résolution
- **Zones.** *Case* : la case visée. *Croix* : la case visée et ses 4 voisines. *4 cases autour* : les 4 voisines, sans le centre. *Grande croix* : la case visée et 2 cases dans chaque direction (9 cases). *Carré 3×3* : la case visée et ses 8 voisines. *Ligne de N* : N cases droit devant, à partir de la case voisine du lanceur.
- **Cibles.** Une compétence *unité* doit viser une unité : pas de grosse zone lancée sur une case vide. Une zone touche les ennemis ; elle touche les alliés seulement quand c'est écrit (« alliés dans la zone »).
- **Provocation.** Toutes les compétences qui visent doivent viser l'insectom qui provoque, zones comprises ; la zone autour de lui peut toucher les autres. Une compétence *libre* doit inclure le provocateur dans sa zone s'il est à portée. S'il y a plusieurs provocateurs, on peut viser n'importe lequel d'entre eux à portée. Les compétences centrées sur soi ne sont pas concernées.
- **Charge.** Avance en ligne droite jusqu'à la première unité, dans la portée, et la frappe. Un mur ou un obstacle arrête la charge ; si la première unité est un allié, la charge s'arrête devant lui (à confirmer).
- **Saut** (Aerotom). Passe par-dessus la cible et se pose sur la case libre juste derrière elle ; sans case libre, le saut est impossible.
- **Pousser, tirer, Dispersion.** Un mur, un obstacle, une unité ou le bord arrêtent le mouvement. L'unité déplacée prend **2 dégâts par case qu'elle n'a pas pu parcourir** (pousser 2 contre un mur collé : 4). Inamovible et Gelé ne peuvent pas être déplacés. **Toute une ligne poussée** recule ensemble, de la plus lointaine à la plus proche : pas de collision entre elles ; si la plus lointaine est bloquée, toute la ligne l'est et chacune prend la collision. La **Dispersion** repousse d'une case les ennemis des 4 cases autour du centre ; l'unité au centre ne bouge pas.
- **Garde, dos.** L'insectom se met en Garde, comme avec l'action Garde du jeu. **De dos** : la cible tourne le dos au lanceur ; un coup de dos fait ×1,5. **Retourner** : la cible pivote de 180° ; elle reprend son orientation dès qu'elle se déplace ou agit.
- **Statuts à dégâts fixes.** Brûlure : 2 à la fin de chacun de ses tours. Poison : 2 à chacune de ses actions (rien si elle ne peut pas agir : Étourdi, Gelé). **Électrisé** (ex-Paratonnerre) : 4 à chaque coup direct reçu ; une attaque à 2 coups le déclenche 2 fois. Posé par une zone, Électrisé dure 1 tour. Poison, Brûlure et collisions ne le déclenchent pas. Urticant : qui frappe l'insectom au corps à corps prend 2.
- **Bonus.** **Fureur X** : +X dégâts sur toutes les compétences qui font des dégâts, une fois par compétence (sur le premier coup d'une attaque à plusieurs coups). « +X contre un statut » : +X dégâts si la cible l'a. Reposer un statut ajoute ses tours ; Étourdi et Gelé ne se cumulent jamais.
- **Ordre de calcul.** On additionne d'abord (base, palier, Fureur, « +X contre »), puis on applique les % (Dos +50 %, Fragilisé +50 %, Affaibli −25 %), qui **s'additionnent** entre eux (de dos sur une cible Fragilisée : ×2), et on arrondit à l'entier inférieur ; le bouclier absorbe ensuite ; Électrisé s'ajoute à part.
- **Boucliers.** Un nombre fixe de points qui encaissent les dégâts avant les PV. Ils s'additionnent, jusqu'à **16 au plus** (+8 par palier, à décider).
- **Vol de vie N.** Le lanceur récupère N PV, sans dépasser ses PV max.
- **Élytre.** Absorbe le prochain coup direct ; sa poussée et ses statuts s'appliquent quand même.
- **Murs.** Obstacles pour tout le monde, jusqu'à la fin du prochain tour adverse ; 3 murs au plus par équipe. **Reflet** (Sillatom) : le reflet d'eau du jeu actuel.

<!-- pagebreak -->

## Marques au sol (proposition à discuter)
Seules les compétences qui font des dégâts posent une marque, et seulement sur les **cases libres** de leur zone, jamais sous la cible : une compétence sur une seule case n'en pose pas. Une marque agit **à l'arrivée** (déplacement, poussée ou attraction) et **à la fin de chaque tour** si l'unité y est encore. Monstres et environnement peuvent aussi en poser. La résonance entre marques disparaît.

| Élément | À l'arrivée | En fin de tour, si elle y reste |
|---|---|---|
| Feu | 2 dégâts | Brûlure 2 tours |
| Glace (plus tard) | glisse d'une case de plus dans le même sens | Ralenti 1 tour |
| Foudre | Électrisé 1 tour | — |
| Plante | le déplacement s'arrête (ronces) | Poison 2 tours |
| Eau | retire Brûlure et Poison | — |
| Terre (plus tard) | — | Fragilisé 1 tour |
| Vent (plus tard) | pousse d'une case, dans le sens du coup qui l'a posée | — |

**Première version proposée : Feu, Foudre, Plante, Eau.** Glace et Vent enchaînent des mouvements forcés (risque de boucles, Dispersion qui renvoie dans une marque) ; Terre les rejoindrait plus tard. Dans cette première version, les compétences Vent, Glace et Terre ne posent pas de marque.

**Question ouverte :** chaque élément a sa marque (lisible : on sait ce qu'un insecte peut poser), ou seulement certains éléments en posent ?

## À décider
- **PV des assassins :** 24 (3 coups de 8, 2 de dos) ou 28 à 30 pour tenir 4 coups ? Recommandation : 28 pour Aerotom et Phyllatom.
- **Montée par palier :** la règle unique (+4 dégâts, +2 boucliers et vol de vie, +1 statuts et collision, +8 de plafond) convient-elle, ou les valeurs fixes restent-elles fixes ?
- **Plafond des boucliers :** 16 au niveau 1, ou on garde seulement le plus grand ?
- **Marques :** tous les éléments, ou d'abord Feu, Foudre, Plante et Eau ?
- **Écart des dégâts au niveau 30 :** les quatre compétences d'un insectom finissent entre 16 et 20 ; seuls les effets les distinguent. Faut-il un palier plus fort pour les compétences 2 et 3 ?
- **À confirmer dans le moteur :** charge arrêtée par un allié.

## Coût dans le moteur (du plus simple au plus lourd)
- **Simple :** renommer Électrisé, statuts et collision en chiffres fixes, zone 3×3 (déjà possible), prolonger un statut (Hiver prolongé de Frimatom).
- **Moyen :** colonne Cible, boucliers qui s'additionnent avec plafond.
- **Moyen à lourd :** saut d'Aerotom, bouclier qui se reforme (Givrotom), bouclier qui fond (Cindertom).
- **Lourd :** marques avec effet à l'arrivée et en fin de tour, Provocation sur les zones.

<!-- pagebreak -->

## Aerotom

_Vent · Assassin · Les Hors-Saison · Automne · aeschne, libellule chasseuse (*Aeshna*) · PV 24 · PM 4_

<!-- photo|D:/Repos/Insector/_design/exports/models/aerotom.jpg|62 -->

> **Verbe :** intercepte depuis les airs.
> **Personnalité :** vif, agité, franc.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Estoc ailé** / Wingbeat Thrust | Niv. 1 · — | Un estoc court, porté par le battement d'ailes |
| 1 | **Vent de travers** / Crosswind | Niv. 1 · — | Un coup de vent de côté, qui déporte la proie |
| 2 | **Looping** / Loop | Niv. 10 · recharge 1 | Un battement d'ailes, et l'aeschne repasse dans le dos de sa proie |
| 3 | **L'Appel du Sud** / South Wind | Niv. 20 · recharge 2 | Le vent du sud qu'il attendait arrive enfin, et jette tout ce qui est devant contre le décor |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Un estoc rapide. |
| 1 | CàC · 1 · case | unité | 6 · Pousser 1 | Frappe et déporte la cible d'une case. |
| 2 | Saut · 1–2 · ligne droite | unité | 6 à chaque ennemi survolé · les retourne · se pose sur la case libre derrière la cible | Passe par-dessus et se pose dans son dos : la cible montre son dos à tes alliés. |
| 3 | Distance · 1 · ligne de 4 | unité | 8 à chaque ennemi · Pousser 2 toute la ligne | Projette toute une ligne ; ce qui heurte un obstacle prend la collision. |

**Ce que le kit doit faire sentir :** Il ne se pose jamais : il arrive, frappe et repart. Les PM sont son arme.

<!-- pagebreak -->

## Arenatom

_Terre · Physique · Les Profonds · Automne · scorpion à queue épaisse (*Androctonus*), un scorpion du désert d'Afrique du Nord · PV 34 · PM 2_

_Modèle 3D à venir_

> **Verbe :** attend en garde, pique qui le frappe, et affaiblit.
> **Personnalité :** patient, courtois, exact.
> **Motivation :** répondre à chaque défi avec loyauté et le finir proprement. **Peur :** un duel qui ne commence jamais ; un ring sans plus personne à saluer.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de pince** / Pincer Snap | Niv. 1 · — | La réponse à un défi, brève et nette |
| 1 | **Pinces croisées** / Crossed Claws | Niv. 1 · — | Il plante ses pieds et croise les pinces, comme pour le salut |
| 2 | **Venin du désert** / Desert Venom | Niv. 10 · recharge 1 | Le dard, en dernier, pour qui a refusé le salut |
| 3 | **Champion de l'anneau** / Ring Champion | Niv. 20 · recharge 2 | L'ancien champion de l'anneau de sable salue : c'est lui qu'on doit battre |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Un coup de pince net. |
| 1 | CàC · 1 · case | unité | 4 · puis Garde · soi : Urticant 1 tour | Frappe, puis se met en garde : qui le touche se pique. |
| 2 | CàC · 1–2 · ligne droite | unité | 8 · Poison 2 tours · Affaibli 1 tour | La queue pique par-dessus les pinces : empoisonne et affaiblit. |
| 3 | Soi · 0 · 4 cases autour | soi | 8 à chaque ennemi · Affaibli 1 tour · soi : Provocation 1 tour, Urticant 1 tour | Frappe les 4 cases autour, attire les coups et les renvoie. |

**Ce que le kit doit faire sentir :** Il ne frappe jamais le premier. On l'attaque, et on le regrette.

<!-- pagebreak -->

## Bombardotom

_Feu · Contrôleur · Les Attiseurs · Été · coléoptère bombardier africain (*Stenaptinus insignis*) · PV 28 · PM 2_

_Modèle 3D à venir_

> **Verbe :** ébouillante, fend les carapaces et étouffe sous la cendre.
> **Personnalité :** joyeux, bricoleur, vantard.
> **Motivation :** construire une Fournaise plus grande, meilleure et plus sûre pour tous. **Peur :** une pression qu'il ne peut pas relâcher.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Bouffée de vapeur** / Steam Puff | Niv. 1 · — | Une petite bouffée brûlante du mélange |
| 1 | **Cent degrés** / Hundred Degrees | Niv. 1 · — | Deux produits simples, un déclic, et le jet sort bouillant |
| 2 | **Ouvre-boîte** / Can Opener | Niv. 10 · recharge 1 | Un petit outil de sa récup, glissé sous la carapace : elle s'ouvre |
| 3 | **Grand Final** / Grand Finale | Niv. 20 · recharge 2 | Il annonce le coup à tout le monde, puis vide toute la réserve |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | Distance · 1–2 · case | unité | 6 | Une bouffée brûlante. |
| 1 | Distance · 1–2 · ligne de 2 | unité | 4 · Brûlure 3 tours | Arrose deux cases en ligne et brûle. |
| 2 | CàC · 1 · case | unité | 8 · Fragilisé 1 tour · dépouille (retire les effets positifs) | Ouvre la carapace : retire ses effets positifs, le prochain coup fait plus mal. |
| 3 | Distance · 2–4 · carré 3×3 | unité | 6 · Brûlure 3 tours · Ralenti 1 tour | Un grand nuage de cendres brûlantes qui brûle et ralentit. |

**Ce que le kit doit faire sentir :** Un bricoleur qui fait bouillir le terrain, puis s'en vante.

<!-- pagebreak -->

## Bullatom

_Eau · Contrôleuse (soigneuse jusqu'à la V8) · Les Marais · Printemps · fourmi pot-de-miel (*Myrmecocystus*), caste des repletes · PV 30 · PM 3_

<!-- photo|D:/Repos/Insector/_design/exports/models/bullatom.jpg|62 -->

> **Verbe :** garde l'eau en mouvement : attire l'ennemi, le repousse, le retient.
> **Personnalité :** chaleureuse, posée, têtue.
> **Motivation :** garder l'eau de la colonie claire et en mouvement jusqu'au retour des pluies. **Peur :** être à sec ; être remplie de quelque chose de sucré.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Éclaboussure** / Splash | Niv. 1 · — | Un jet d'eau tiré de la sphère |
| 1 | **Ressac** / Undertow | Niv. 1 · — | L'eau se retire vers elle, et la cible avec |
| 2 | **Faites de la place** / Elbow Room | Niv. 10 · recharge 1 | Elle pousse les autres pour faire de la place, gentiment mais fermement |
| 3 | **Trop-plein** / Overflow | Niv. 20 · recharge 2 | La sphère déborde : tout ce qu'elle gardait part d'un coup |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | Distance · 1–2 · case | unité | 6 | Un jet d'eau. |
| 1 | Distance · 1–3 · ligne droite | unité | 4 · Tirer 2 | Attire la cible de deux cases. |
| 2 | Distance · 1–3 · croix | unité | 6 · Dispersion | Frappe en croix et écarte les ennemis du centre. |
| 3 | Soi · 0 · croix | soi | 8 · Pousser 1 vers l'extérieur · Ralenti 1 tour | Repousse tout autour d'elle et ralentit. |

**Ce que le kit doit faire sentir :** Elle ne frappe pas fort : elle décide où chacun se tient.

<!-- pagebreak -->

## Capacitom

_Foudre · Contrôleur · Les Attiseurs · Été · frelon oriental (*Vespa orientalis*) · PV 30 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/capacitom.jpg|62 -->

> **Verbe :** stocke l'orage et le libère en paralysie.
> **Personnalité :** patient, vigilant, précis.
> **Motivation :** garder la paix en étant assez fort pour que personne ne le teste. **Peur :** une charge qu'il ne peut pas poser.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Étincelle d'ambre** / Amber Spark | Niv. 1 · — | Une étincelle jaillie du cristal d'ambre du sceptre |
| 1 | **Double piqûre** / Double Sting | Niv. 1 · — | Le frelon pique deux fois, et la charge reste dans la cible |
| 2 | **Plein midi** / High Noon | Niv. 10 · recharge 2 | Tout le soleil de midi qu'il a gardé, dans un seul contact |
| 3 | **Orage sec** / Dry Storm | Niv. 20 · recharge 2 | Un orage sans pluie : tout ce qu'il avait mis de côté, en un large éclat |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | Distance · 1–2 · case | unité | 6 | Une étincelle. |
| 1 | CàC · 1 · case | unité | 2 coups de 4 · puis Électrisé 2 tours | Deux piqûres chargées : la cible garde l'orage pour les coups suivants. |
| 2 | Distance · 1–3 · case | unité | 8 · Paralysie 2 tours | La cible ne bouge plus. |
| 3 | Distance · 1–3 · croix | unité | 8 · Affaibli 1 tour · +4 contre Paralysie | Un éclat en croix, plus fort sur les paralysés. |

**Ce que le kit doit faire sentir :** Il se charge en silence, puis arrête le combat d'un seul contact.

<!-- pagebreak -->

## Cindertom

_Feu · Magique · Les Attiseurs · Été · coccinelle à sept points (*Coccinella septempunctata*) · PV 26 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/cindertom.jpg|62 -->

> **Verbe :** fait pleuvoir le feu de loin avec son sceptre.
> **Personnalité :** lumineux, volontaire, agité.
> **Motivation :** être utile aux grands Attiseurs et garder chaque foyer allumé. **Peur :** être celui dont le feu s'éteint. Cindertom ne s'accorde jamais assez de repos pour le découvrir.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Pichenette de braise** / Ember Flick | Niv. 1 · — | Une petite étincelle lancée du sceptre |
| 1 | **Sept points** / Seven Spots | Niv. 1 · — | Une braise pour chacun de ses sept points, lancée par-dessus les têtes |
| 2 | **Feux du soir** / Evening Fires | Niv. 10 · recharge 1 | Elle allume le sol comme les feux du soir des enfants de la route |
| 3 | **Étoile filante** / Shooting Star | Niv. 20 · recharge 2 | Une étoile brûlante qui tombe très loin, et l'on fait un vœu |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | Distance · 1–2 · case | unité | 6 | Une braise. |
| 1 | Distance · 2–4 · case | unité | 6 · Brûlure 3 tours | Lancée de loin, elle brûle. |
| 2 | Distance · 1–3 · croix | unité | fait fondre 4 de bouclier, puis 6 · Brûlure 3 tours | Fait fondre les boucliers, puis enflamme une croix. |
| 3 | Distance · 3–5 · carré 3×3 | libre | 8 · +4 contre Brûlure | Une étoile tombe très loin, même sur une case vide ; ce qui brûle déjà prend plus. |

**Ce que le kit doit faire sentir :** La flamme de loin : il faut l'approcher pour l'éteindre.

<!-- pagebreak -->

## Cryotom

_Glace · Magique · Les Hors-Saison · Hiver · embie, ou tisseuse de soie (Embioptera) · PV 28 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/cryotom.jpg|62 -->

> **Verbe :** tisse un givre qui s'attarde.
> **Personnalité :** patiente, soigneuse, discrète.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Trait de soie** / Silk Flick | Niv. 1 · — | Un claquement rapide de fil |
| 1 | **Frisson** / Shiver | Niv. 1 · — | Un fil glacé effleure la cible, qui frissonne et ralentit |
| 2 | **Point de croix** / Cross-Stitch | Niv. 10 · recharge 1 | Elle coud le terrain d'un point de soie en croix |
| 3 | **Nuit polaire** / Polar Night | Niv. 20 · recharge 3 | La longue nuit tombe sur ses galeries, et tout ce qui y traîne gèle |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | Distance · 1–2 · case | unité | 6 | Un fil qui claque. |
| 1 | Distance · 1–3 · ligne droite | unité | 6 · Ralenti 2 tours | Ralentit la cible. |
| 2 | Distance · 1–3 · croix | unité | 6 · Engourdi 1 tour | Toute une croix touche moins loin. |
| 3 | Distance · 1–3 · grande croix (9 cases) | unité | 6 · les cibles Ralenties sont Gelées 1 tour | Gèle tout ce qui était ralenti, sur une grande zone. |

**Ce que le kit doit faire sentir :** Ses fils restent : chaque tour, le terrain devient plus lent, puis il gèle.

<!-- pagebreak -->

## Filatom

_Foudre · Contrôleur · Les Profonds · Été · araignée naine (*Erigone atra*), une linyphie qui voyage au bout d'un fil · PV 30 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/filatom.jpg|62 -->

> **Verbe :** attache l'ennemi à ses propres pas, et le paralyse d'orage.
> **Personnalité :** curieuse, collante, intrépide.
> **Motivation :** garder tout le monde ensemble, attaché et retrouvé. **Peur :** un fil qui se relâche ; quelqu'un qui s'envole et ne se pose jamais.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Fil d'appel** / Thread Tap | Niv. 1 · — | Une petite tape ; un fil reste sur la marque |
| 1 | **Pot de colle** / Cling | Niv. 1 · — | Elle s'accroche à la cible et ne la lâche plus |
| 2 | **Électricité statique** / Static | Niv. 10 · recharge 1 | L'électricité de l'air, celle qui la porte en voyage, court le long du fil |
| 3 | **Envolée** / Ballooning | Niv. 20 · recharge 2 | Elle s'envole au bout d'un fil et laisse pleuvoir la soie en se posant |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 6 | Une tape qui laisse un fil. |
| 1 | Distance · 1–3 · ligne droite | unité | 4 · Tirer 1 · Attaché 2 tours | Ramène la cible et l'attache. |
| 2 | Distance · 1–3 · case | unité | 8 · Paralysie 1 tour · +4 contre Attaché | Paralyse, plus fort sur les attachés. |
| 3 | Distance · 1–3 · croix | unité | 6 · Attaché 2 tours · Ralenti 1 tour | Une pluie de soie attache et ralentit tout un groupe. |

**Ce que le kit doit faire sentir :** Elle s'accroche : sa cible ne peut plus s'éloigner, puis l'orage court le long du fil.

<!-- pagebreak -->

## Frimatom

_Glace · Contrôleur · Les Hors-Saison · Hiver · cigale périodique (*Magicicada*) · PV 28 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/frimatom.jpg|62 -->

> **Verbe :** ralentit tout le combat avec son chant.
> **Personnalité :** timide, hanté, doux.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Claquement de cymbale** / Tymbal Click | Niv. 1 · — | Un claquement sec de ses tymbales |
| 1 | **Fausse note** / Off Key | Niv. 1 · — | Une note timide et fausse, qui trouble l'oreille |
| 2 | **Dix-sept hivers** / Seventeen Winters | Niv. 10 · recharge 1 | Dix-sept hivers sous la terre, en une seule note grave |
| 3 | **Hiver prolongé** / Long Winter | Niv. 20 · recharge 2 | Le chant d'hiver que le Chœur n'a jamais chanté |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | Distance · 1–2 · case | unité | 6 | Un claquement sec. |
| 1 | Distance · 1 · ligne de 2 | unité | 4 · Engourdi 1 tour · Ralenti 1 tour | Les deux cases devant elle touchent moins loin et ralentissent. |
| 2 | Soi · 0 · 4 cases autour | soi | 6 · Ralenti 2 tours · Engourdi 1 tour | Tout ce qui l'entoure ralentit et touche moins loin. |
| 3 | Soi · 0 · grande croix (9 cases) | soi | 6 · prolonge de 2 tours le Ralenti des cibles (sinon Ralenti 1 tour) | L'hiver dure : ce qui était ralenti le reste longtemps. |

**Ce que le kit doit faire sentir :** Son chant ralentit tout : les ennemis bougent moins et touchent moins loin.

<!-- pagebreak -->

## Fulgitom

_Foudre · Assassin · Les Attiseurs · Été · criquet pèlerin, phase solitaire (*Schistocerca gregaria*) · PV 26 · PM 3_

<!-- photo|D:/Repos/Insector/_design/exports/models/fulgitom.jpg|62 -->

> **Verbe :** frappe vite, bondit, transperce.
> **Personnalité :** distant, rapide, têtu.
> **Motivation :** rester lui-même. **Peur :** la foule, et l'attirance qu'il ressent quand les autres s'approchent.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Entaille du croissant** / Crescent Cut | Niv. 1 · — | Une entaille du croissant d'or, avant que quiconque la voie |
| 1 | **Dans le dos** / Blindside | Niv. 1 · recharge 1 | Il arrive par où personne ne regarde |
| 2 | **Double détente** / Double Kick | Niv. 10 · recharge 1 | Les deux pattes arrière du criquet se détendent, l'une après l'autre |
| 3 | **Éclair de chaleur** / Heat Lightning | Niv. 20 · recharge 2 | L'éclair silencieux des nuits d'été, qui traverse tout |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Une entaille rapide. |
| 1 | CàC · 1 · case | unité | 6 · Électrisé 2 tours · de dos : Paralysie 1 tour | Électrise la cible ; de dos, la paralyse aussi. |
| 2 | Charge · 2–4 · ligne droite | unité | 2 coups de 4 | Bondit et frappe deux fois : chaque coup déclenche Électrisé. |
| 3 | Distance · 1 · ligne de 4 | unité | 8 à chaque ennemi · Électrisé 1 tour | Traverse toute une ligne et l'électrise. |

**Ce que le kit doit faire sentir :** Un éclair seul : il frappe, bondit, et traverse avant qu'on le voie.

<!-- pagebreak -->

## Geotom

_Terre · Tank · Les Profonds · Automne · bousier rouleur (*Scarabaeus*) · PV 42 · PM 1_

_Modèle 3D à venir_

> **Verbe :** attire tous les coups sur sa boule, et repousse l'ennemi.
> **Personnalité :** placide, têtu, dévoué.
> **Motivation :** garder la boule à l'abri, et être la porte que personne ne franchit. **Peur :** perdre la boule ; un ciel sans étoiles.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Choc de la boule** / Ball Bump | Niv. 1 · — | Une poussée de la boule |
| 1 | **Porte close** / Closed Door | Niv. 1 · recharge 1 | Il se cale derrière la boule : la porte est fermée, personne ne passe |
| 2 | **Rouleau compresseur** / Steamroller | Niv. 10 · recharge 1 | Il pousse la boule devant lui, et rien ne lui résiste |
| 3 | **Séisme** / Quake | Niv. 20 · recharge 2 | Il laisse tomber la boule : le sol résonne |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Une poussée de la boule. |
| 1 | Soi · 0 | soi | Garde · Provocation 1 tour · Inamovible 1 tour · Bouclier 8 (la boule) | Attire les coups et ne bouge plus : la boule encaisse le premier. |
| 2 | CàC · 1 · ligne de 3 | unité | 8 · Pousser 1 toute la ligne | Repousse toute une ligne d'un bloc. |
| 3 | Soi · 0 · carré 3×3 (8 cases autour) | soi | 8 · Fragilisé 1 tour · Ralenti 1 tour | Ébranle tout ce qui l'entoure, diagonales comprises. |

**Ce que le kit doit faire sentir :** Le mur qui marche : on le contourne, on ne le traverse pas.

<!-- pagebreak -->

## Givrotom

_Glace · Soutien · Les Hors-Saison · Hiver · chenille ours laineux arctique (*Gynaephora groenlandica*) · PV 30 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/givrotom.jpg|62 -->

> **Verbe :** abrite ses alliés dans des cocons de givre.
> **Personnalité :** chaleureuse, têtue, discrète.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de poil** / Bristle Flick | Niv. 1 · — | Une secousse de son manteau givré |
| 1 | **Cocon** / Cocoon | Niv. 1 · recharge 1 | Elle enveloppe un allié de soie, comme elle s'enveloppe chaque hiver |
| 2 | **Coin du feu** / Hearthside | Niv. 10 · recharge 1 | La chaleur qu'elle garde sous le givre, celle qui a fait éclore la Reine |
| 3 | **Tenir bon** / Hold Fast | Niv. 20 · recharge 2 | Elle a gelé sept hivers et s'est toujours réveillée : elle apprend aux autres à tenir |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | Distance · 1–2 · case | unité | 6 | Une secousse de poils givrés. |
| 1 | Allié ou soi · 0–3 · case | allié | Bouclier 8 · Inamovible 1 tour | Protège un allié et le fixe au sol. |
| 2 | Allié ou soi · 0–1 · case | allié | Purifie · Tenace 1 tour · Bouclier 4 | Réchauffe un allié : lave ses maux et le protège. |
| 3 | Alliés · 0–3 · croix | allié | Bouclier 6 · Inamovible 1 tour · +4 de bouclier à la fin de chaque tour, 2 tours | Les alliés tiennent bon, et leur abri se reforme. |

**Ce que le kit doit faire sentir :** Elle abrite : ses amis restent debout, à l'abri du froid comme des coups.

<!-- pagebreak -->

## Herbatom

_Plante · Contrôleur · Les Marais · Printemps · charançon (Curculionidae) · PV 34 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/herbatom.jpg|62 -->

> **Verbe :** brasse la fureur pour ses amis, le poison pour ses ennemis.
> **Personnalité :** pointilleux, généreux, cachottier.
> **Motivation :** trouver le remède qui répare tout. **Peur :** un patient qui ne revient jamais ; une fiole vide.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de rostre** / Snout Knock | Niv. 1 · — | Un petit coup du long rostre |
| 1 | **Remontant** / Pick-Me-Up | Niv. 1 · recharge 1 | Un petit remontant, un peu plus fort que prévu |
| 2 | **Belladone** / Nightshade | Niv. 10 · recharge 1 | Une décoction de belladone, lancée d'un geste précis |
| 3 | **Dose de cheval** / Horse Dose | Niv. 20 · recharge 2 | La grande fiole s'ouvre : chacun reçoit sa dose, et c'est beaucoup |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1–2 · ligne droite | unité | 6 | Un coup de rostre, de loin. |
| 1 | Allié ou soi · 0–3 · case | allié | Fureur 4 · 1 tour | L'allié frappe beaucoup plus fort pendant un tour. |
| 2 | Distance · 1–3 · croix | unité | 6 · Poison 2 tours | Empoisonne une croix. |
| 3 | Distance · 1–3 · croix | unité | Ennemis : 6, Poison 2 tours, Fragilisé 1 tour · alliés dans la zone : Fureur 2 · 2 tours | Empoisonne les ennemis ; les alliés de la zone frappent plus fort. |

**Ce que le kit doit faire sentir :** Ses remèdes sont toujours un peu trop forts : la fureur pour ses amis, le poison pour les autres.

<!-- pagebreak -->

## Indratom

_Foudre · Physique · Les Attiseurs · Été · lucane doré (*Lamprima aurata*) · PV 36 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/indratom.jpg|62 -->

> **Verbe :** électrise ses ennemis, puis appelle le tonnerre.
> **Personnalité :** fier, grandiose, posé.
> **Motivation :** abattre l'orage sur ceux qui menacent la route, et qu'on le voie le faire. **Peur :** un ciel sans plus d'orage dedans.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de corne** / Horn Strike | Niv. 1 · — | Un coup court du plat d'une corne |
| 1 | **Bras de fer** / Arm Wrestle | Niv. 1 · — | Il empoigne l'ennemi, et l'orage passe de l'un à l'autre |
| 2 | **Or massif** / Solid Gold | Niv. 10 · recharge 1 | L'or de sa carapace brille, et l'orage le remarque sur tout un groupe |
| 3 | **Le Ciel répond** / The Sky Answers | Niv. 20 · recharge 2 | Il lève les cornes, et le ciel répond sur chaque ennemi électrisé |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Un coup de corne. |
| 1 | CàC · 1 · case | unité | 6 · Électrisé 2 tours | Une prise au corps : la charge passe dans la cible. |
| 2 | Distance · 1–3 · croix | unité | 4 · Électrisé 1 tour | Électrise tout un groupe. |
| 3 | Tout le terrain · ennemis Électrisés | aucune | 8 à chacun, plus 4 d'Électrisé · retire Électrisé | La foudre frappe tous les ennemis électrisés. |

**Ce que le kit doit faire sentir :** Il désigne, puis le ciel frappe : un combat en deux temps.

<!-- pagebreak -->

## Jabatom

_Feu · Physique (bagarreur) · Les Attiseurs · Été · coccinelle asiatique (*Harmonia axyridis*) · PV 36 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/jabatom.jpg|62 -->

> **Verbe :** frappe deux fois et repousse la ligne.
> **Personnalité :** fanfaron, remuant, tendre.
> **Motivation :** être le champion dont les Attiseurs sont fiers, pour qu'on ne le renvoie jamais. **Peur :** redevenir le nouveau venu, celui qui n'a pas sa place.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de poing** / Punch | Niv. 1 · — | Un direct depuis une garde qui ne tombe jamais |
| 1 | **Un-deux** / One-Two | Niv. 1 · — | Un crochet qui fait pivoter, puis le direct dans le dos |
| 2 | **Sortie de ring** / Ring-Out | Niv. 10 · recharge 1 | Le coup qui envoie le challenger hors des cordes |
| 3 | **Poêle à bois** / Woodstove | Niv. 20 · recharge 2 | La porte du poêle s'ouvre : toute la lueur du ventre part dans un seul poing |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Un direct. |
| 1 | CàC · 1 · case | unité | 2 coups de 4 · le premier retourne la cible | Le premier coup la fait pivoter, le second frappe dans le dos (6). |
| 2 | CàC · 1 · case | unité | 8 · Pousser 2 | Envoie la cible deux cases plus loin. |
| 3 | CàC · 1 · ligne de 3 | unité | 10 puis 8 aux cases suivantes · Pousser 1 toute la ligne · Brûlure 3 tours | Un poing brûlant qui balaie une ligne. |

**Ce que le kit doit faire sentir :** Toujours en garde, toujours en mouvement : il frappe deux fois et repousse.

<!-- pagebreak -->

## Lignotom

_Plante · Tank · Les Profonds · Printemps · lucane cerf-volant (*Lucanus cervus*) · PV 40 · PM 1_

<!-- photo|D:/Repos/Insector/_design/exports/models/lignotom.jpg|62 -->

> **Verbe :** protège ses alliés, puis cloue l'ennemi.
> **Personnalité :** bourru, juste, usé par le temps.
> **Motivation :** garder le ring équitable et les faibles à couvert. **Peur :** un combat sans règles ; une bûche où plus rien de vivant ne reste.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de ramure** / Antler Knock | Niv. 1 · — | Un coup des grandes ramures |
| 1 | **Vieux chêne** / Old Oak | Niv. 1 · recharge 1 | L'écorce du chêne où il a grandi, posée sur un allié |
| 2 | **La Leçon** / The Lesson | Niv. 10 · recharge 1 | Il fait la leçon au jeune impatient, d'une seule prise |
| 3 | **Prison de ronces** / Bramble Prison | Niv. 20 · recharge 3 | La prise finale du ring : cloué, impuissant |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 6 | Un coup de ramure. |
| 1 | Allié ou soi · 0–2 · case | allié | Bouclier 8 · Urticant 1 tour | Protège un allié ; qui le frappe se pique. |
| 2 | CàC · 1 · case | unité | 6 · Pousser 1 · Affaibli 2 tours | Repousse la cible et la calme. |
| 3 | CàC · 1 · case | unité | 8 · Étourdi 1 tour · Affaibli 1 tour | Cloue la cible et l'affaiblit. |

**Ce que le kit doit faire sentir :** Il protège d'abord les faibles, puis s'occupe de celui qui est derrière.

<!-- pagebreak -->

## Lustratom

_Eau · Soutien · Les Marais · Printemps · éphémère (Ephemeroptera) · PV 34 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/lustratom.jpg|62 -->

> **Verbe :** nettoie ce qui est empoisonné.
> **Personnalité :** tendre, pressé, lumineux.
> **Motivation :** laisser chaque eau propre avant la fin du jour. **Peur :** la journée qui finit avec quelque chose d'inachevé.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Touche du roseau** / Reed Tap | Niv. 1 · — | Un léger contact du roseau |
| 1 | **Eau claire** / Clear Water | Niv. 1 · recharge 1 | Une coupe d'eau claire versée sur un ami |
| 2 | **Premier soleil** / First Light | Niv. 10 · recharge 1 | Le premier soleil de son seul jour, sur tout le groupe |
| 3 | **Un seul jour** / A Single Day | Niv. 20 · recharge 2 | Tout ce qu'il a, en une fois, avant ce soir |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | Distance · 1–2 · case | unité | 6 | Un contact du roseau. |
| 1 | Allié ou soi · 0–3 · case | allié | Purifie · Bouclier 6 | Lave les maux d'un allié et le protège. |
| 2 | Alliés · 0–3 · croix | allié | Tenace 1 tour · Bouclier 4 | Le premier soleil réchauffe la zone : les alliés sont protégés et ne peuvent plus être étourdis. |
| 3 | Alliés · 0–3 · croix | allié | Purifie · Tenace 2 tours · Bouclier 6 | Les alliés sont lavés, protégés et tiennent bon. |

**Ce que le kit doit faire sentir :** Il n'a qu'un jour : il donne tout, vite, à ceux qu'il aime.

<!-- pagebreak -->

## Noctutom

_Vent · Contrôleur · Les Hors-Saison · Automne · papillon bogong (*Agrotis infusa*) · PV 28 · PM 3_

<!-- photo|D:/Repos/Insector/_design/exports/models/noctutom.jpg|62 -->

> **Verbe :** aveugle et échange les places.
> **Personnalité :** rêveuse, douce, précise.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Poudre d'aile** / Dust Flick | Niv. 1 · — | Un battement d'aile, et un nuage d'écailles |
| 1 | **Clair de lune** / Moonlight | Niv. 1 · — | Ses ailes renvoient la lune dans les yeux : l'ennemi se détourne |
| 2 | **Chassé-croisé** / Crisscross | Niv. 10 · recharge 1 | Un battement d'aile, deux insectes ne sont plus où ils étaient, et elle repart déjà |
| 3 | **Somnambules** / Sleepwalkers | Niv. 20 · recharge 2 | Sa poudre endort à moitié : chacun marche dans un rêve |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | Distance · 1–2 · case | unité | 6 | Un nuage d'écailles. |
| 1 | Distance · 1–3 · case | unité | 4 · retourne la cible · Engourdi 1 tour | La cible se détourne et touche moins loin. |
| 2 | Allié · 1–4 · case | allié | Échange de place · puis action en plus (sauf Chassé-croisé) | Échange sa place avec un allié, puis rejoue. |
| 3 | Distance · 1–3 · croix | unité | 6 · retourne les cibles · Ralenti 2 tours | Le groupe se détourne et avance comme dans un rêve. |

**Ce que le kit doit faire sentir :** Elle trouble : les ennemis regardent ailleurs, et les places changent.

<!-- pagebreak -->

## Pelagotom

_Eau · Tank · Les Marais · Printemps · grand dytique (*Dytiscus marginalis*) · PV 38 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/pelagotom.jpg|62 -->

> **Verbe :** garde, puis consacre le sol autour de lui.
> **Personnalité :** patient, loyal, sans hâte.
> **Motivation :** garder l'étang calme et sûr un jour de plus. **Peur :** être retenu hors de l'eau ; un étang qui s'assèche par les bords.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de bouclier** / Shield Bash | Niv. 1 · — | Le bouclier lancé contre l'ennemi |
| 1 | **En garde** / En Garde | Niv. 1 · — | Un court estoc, puis le chevalier se remet en garde |
| 2 | **Cloche de plongée** / Diving Bell | Niv. 10 · recharge 1 | La bulle d'air qu'il garde sous ses élytres, partagée avec ses amis |
| 3 | **Consécration** / Consecration | Niv. 20 · recharge 2 | L'épée est plantée, le sol devient sûr |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 6 | Un coup de bouclier. |
| 1 | CàC · 1 · case | unité | 4 · Pousser 1 · puis Garde | Repousse et se met en garde. |
| 2 | Soi · 0 · croix | allié | Bouclier 6 | Il partage sa bulle d'air avec les alliés collés à lui. |
| 3 | Soi · 0 · croix | soi | 8 · Ralenti 1 tour · alliés dans la zone : Élytre 1 tour · soi : Inamovible 1 tour | Ralentit les ennemis autour, protège les alliés et tient sa place. |

**Ce que le kit doit faire sentir :** Il garde le bord de l'eau : rien ne passe, et le sol qu'il tient devient sûr.

<!-- pagebreak -->

## Phyllatom

_Plante · Assassin · Les Marais · Printemps · mante fantôme (*Phyllocrania paradoxa*) · PV 24 · PM 4_

<!-- photo|D:/Repos/Insector/_design/exports/models/phyllatom.jpg|62 -->

> **Verbe :** frappe deux fois et empoisonne.
> **Personnalité :** silencieuse, précise, affamée.
> **Motivation :** bien manger, une fois, et se reposer. **Peur :** être vue en plein pas ; le jour où elle pondra enfin.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de lame** / Blade Stroke | Niv. 1 · — | Une coupe nette |
| 1 | **Feuille morte** / Dead Leaf | Niv. 1 · — | Elle attend, immobile comme une feuille morte, puis la lame sort |
| 2 | **Mains jointes** / Folded Hands | Niv. 10 · recharge 1 | Les deux bras repliés comme pour prier, puis l'un après l'autre |
| 3 | **Bal des spectres** / Ghost Ball | Niv. 20 · recharge 2 | La mante fantôme tournoie, et chaque lame-feuille coupe |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Une coupe nette. |
| 1 | CàC · 1 · case | unité | 6 · Poison 2 tours · de dos : Fragilisé 1 tour | Empoisonne ; de dos, fragilise aussi. |
| 2 | CàC · 1 · case | unité | 2 coups de 4 · +2 par coup contre Poison | Deux coups, plus forts sur les empoisonnés. |
| 3 | Soi · 0 · 4 cases autour | soi | 8 · Poison 2 tours | Coupe et empoisonne tout autour d'elle. |

**Ce que le kit doit faire sentir :** Une feuille morte qui coupe deux fois.

<!-- pagebreak -->

## Pyrotom

_Feu · Physique · Les Attiseurs · Été · fourmi de feu rouge (*Solenopsis invicta*) · PV 34 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/pyrotom.jpg|62 -->

> **Verbe :** charge et laisse le sol en flammes.
> **Personnalité :** fier, loyal, infatigable.
> **Motivation :** garder le foyer allumé et protéger sa colonie. **Peur :** l'immobilité, et le froid dont il n'a fait qu'entendre parler.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de gantelet** / Gauntlet Jab | Niv. 1 · — | Un coup court et brûlant |
| 1 | **Dard de feu** / Fire Sting | Niv. 1 · — | Le dard qui a donné son nom à la fourmi de feu |
| 2 | **En colonne** / Column March | Niv. 10 · recharge 1 | Il charge comme si toute la colonne de braises le suivait |
| 3 | **La Fournaise** / The Furnace | Niv. 20 · recharge 2 | Il ouvre ses évents : la chaleur de la Fournaise, pour que plus personne n'ait froid |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Un coup brûlant. |
| 1 | CàC · 1 · case | unité | 6 · Brûlure 3 tours | La douleur continue de brûler. |
| 2 | Charge · 2–4 · ligne droite | unité | 10 · Brûlure 2 tours | Fonce en ligne droite et brûle. |
| 3 | Distance · 1–2 · croix | unité | 8 · alliés dans la zone : Fureur 2 · 1 tour | Frappe les ennemis ; les alliés pris dans la chaleur frappent plus fort. |

**Ce que le kit doit faire sentir :** Il charge en tête de colonne, et ce qu'il touche continue de brûler.

<!-- pagebreak -->

## Sanguitom

_Vent · Physique · Les Marais · Automne · moustique commun (*Culex pipiens*), femelle · PV 34 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/sanguitom.jpg|62 -->

> **Verbe :** reprend en vie ce qu'elle donne en coups.
> **Personnalité :** charmeuse, affamée, vive.
> **Motivation :** continuer à danser ; ne jamais être celle qui faiblit la première. **Peur :** l'immobilité ; un soir froid sans rien à boire.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Aiguille** / Needle | Niv. 1 · — | Une piqûre rapide, et elle est déjà partie |
| 1 | **Juste une goutte** / Just a Drop | Niv. 1 · — | Elle sourit, ne prend qu'une goutte, et le vent de ses ailes écarte la cible |
| 2 | **Danse du soir** / Evening Dance | Niv. 10 · recharge 1 | Elle fonce sur l'air du soir |
| 3 | **L'Heure bleue** / Blue Hour | Niv. 20 · recharge 2 | À l'heure bleue, tout l'essaim du soir tombe d'un coup |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Une piqûre. |
| 1 | CàC · 1 · case | unité | 6 · vol de vie 4 · Pousser 1 | Boit une goutte et repousse la cible. |
| 2 | Charge · 1–3 · ligne droite | unité | 8 · vol de vie 4 | Fonce, frappe et reprend des forces. |
| 3 | Distance · 1–3 · croix | unité | 6 · vol de vie 2 par ennemi touché · Ralenti 1 tour | Frappe un groupe, le ralentit et boit à chacun. |

**Ce que le kit doit faire sentir :** Elle danse, pique, boit : chaque coup la remet sur pied.

<!-- pagebreak -->

## Sillatom

_Eau · Physique · Les Marais · Printemps · agrion jouvencelle (*Coenagrion puella*) · PV 34 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/sillatom.jpg|62 -->

> **Verbe :** laisse un double d'eau et échange sa place avec lui.
> **Personnalité :** agité, gracieux, observateur.
> **Motivation :** continuer à danser sans jamais être cloué. **Peur :** l'immobilité ; être celui qui s'arrête.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup d'épée** / Sword Stroke | Niv. 1 · — | Un passage vif au bord de la danse |
| 1 | **Fil de l'eau** / Waterline | Niv. 1 · — | Un estoc le long du fil de l'eau, qui ramène la cible |
| 2 | **Tour de passe-passe** / Sleight of Hand | Niv. 10 · recharge 1 | Lui et son reflet échangent leur place, et personne n'a rien vu |
| 3 | **Miroir brisé** / Broken Mirror | Niv. 20 · recharge 2 | Il frappe l'eau : son reflet éclate en mille éclats autour de lui |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Un coup d'épée. |
| 1 | CàC · 1–2 · ligne droite | unité | 6 · Tirer 1 | Frappe de loin et attire. |
| 2 | Soi · reflet | soi | Échange avec son reflet · action en plus | Prend la place de son reflet et rejoue. |
| 3 | Soi · 0 · 4 cases autour | soi | 8 · Affaibli 1 tour | Frappe les quatre cases autour de lui et affaiblit. |

**Ce que le kit doit faire sentir :** On ne sait jamais lequel des deux bouge : lui ou son reflet.

<!-- pagebreak -->

## Spinotom

_Plante · Physique · Les Marais · Printemps · phasme feuille épineux (*Extatosoma tiaratum*) · PV 36 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/spinotom.jpg|62 -->

> **Verbe :** se hérisse : empoisonne et fragilise qui s'approche.
> **Personnalité :** immobile, patient, soudain.
> **Motivation :** qu'on le laisse tranquille dans un coin calme, et garder ce coin sûr. **Peur :** être vu ; se tenir à découvert sans feuilles autour.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup d'épine** / Thorn Strike | Niv. 1 · — | Un court balancement de l'avant-bras épineux |
| 1 | **Faire l'arbuste** / Play Shrub | Niv. 1 · — | Il ne bouge plus : on le prend pour un arbuste, et chaque épine attend |
| 2 | **Réveil brutal** / Rude Awakening | Niv. 10 · recharge 1 | L'arbuste se réveille d'un coup, poing d'artichaut en avant |
| 3 | **Automne précoce** / Early Fall | Niv. 20 · recharge 2 | Toutes ses feuilles épineuses tombent d'un coup, comme un automne en avance |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 8 | Un coup épineux. |
| 1 | Soi · 0 | soi | Garde · Urticant 2 tours | Se met en garde ; qui le frappe se pique. |
| 2 | CàC · 1 · case | unité | 8 · Pousser 1 · Fragilisé 1 tour | Repousse et fragilise. |
| 3 | Distance · 2–4 · croix | unité | 8 · Poison 2 tours · Fragilisé 1 tour | Empoisonne et fragilise un groupe. |

**Ce que le kit doit faire sentir :** On le prend pour un arbuste. Celui qui le frappe découvre les épines.

<!-- pagebreak -->

## Tectotom

_Terre · Contrôleur · Les Profonds · Automne · courtilière (*Gryllotalpa*) (équipe, 2026-11-21, revue R6 ; c'était une fourmi magnan) · PV 34 · PM 2_

<!-- photo|D:/Repos/Insector/_design/exports/models/tectotom.jpg|62 -->

> **Verbe :** brise les formations.
> **Personnalité :** brusque, agité, loyal.
> **Motivation :** ouvrir la route pour la colonie. **Peur :** s'arrêter, et le silence quand personne ne répond à son chant.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de pelle** / Shovel Jab | Niv. 1 · — | Un coup rapide de la main-pelle |
| 1 | **Coup d'épaule** / Shoulder Barge | Niv. 1 · — | Ce qui se tient sur son chemin est déplacé, d'un coup d'épaule |
| 2 | **Galerie** / Burrow | Niv. 10 · recharge 1 | Il creuse droit devant et ressort sous les pattes de la cible |
| 3 | **Chant du terrier** / Burrow Song | Niv. 20 · recharge 2 | Son trille grave, amplifié par le terrier, fait trembler le sol |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 6 | Un coup de pelle. |
| 1 | CàC · 1 · case | unité | 4 · Pousser 2 | Repousse de deux cases. |
| 2 | Charge · 2–4 · ligne droite | unité | 6 · Fragilisé 1 tour | Creuse droit devant et surgit sous la cible. |
| 3 | Soi · 0 · 4 cases autour | soi | 6 · Dispersion · Fragilisé 1 tour | Le sol tremble autour de lui et les ennemis se dispersent. |

**Ce que le kit doit faire sentir :** Il ne contourne pas : il passe dessous, et la ligne ennemie s'effondre.

<!-- pagebreak -->

## Termitom

_Terre · Contrôleur (bâtisseur et cogneur hybride, proposition) · Les Profonds · Automne · termite champignonniste (*Macrotermes*) · PV 36 · PM 1_

_Modèle 3D à venir_

> **Verbe :** bâtit des murs et y écrase l'ennemi.
> **Personnalité :** soigneux, hospitalier, pointilleux.
> **Motivation :** donner à chacun un foyer où l'air est frais. **Peur :** un mur sans plus personne derrière.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de terre** / Earth Rap | Niv. 1 · — | Un coup d'avant-bras de terre tassée |
| 1 | **Première pierre** / Cornerstone | Niv. 1 · — | Elle pose la première pierre, toujours au bon endroit |
| 2 | **Éboulement** / Rockfall | Niv. 10 · recharge 1 | Un pan de terre glisse et écrase l'ennemi contre ses murs |
| 3 | **Fin des travaux** / Topping Out | Niv. 20 · recharge 2 | Le chantier est fini : la termitière sort de terre d'un coup, sous l'ennemi |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 6 | Un coup de terre tassée. |
| 1 | Case vide · 1–3 · case | libre | Pose un mur | Pose un mur. |
| 2 | Distance · 1–3 · ligne de 3 | unité | 6 · Pousser 1 toute la ligne · +4 à qui percute un mur | Repousse toute une ligne et l'écrase contre ses murs. |
| 3 | Distance · 1–3 · croix | unité | 8 · Fragilisé 1 tour · pose des murs sur les cases vides | Frappe une croix et la mure. |

**Ce que le kit doit faire sentir :** Elle bâtit des murs, puis y écrase l'ennemi.

<!-- pagebreak -->

## Vespatom

_Vent · Tank · Les Hors-Saison **[PROPOSITION]** · Automne · poliste gaulois (*Polistes dominula*) · PV 38 · PM 2_

_Modèle 3D à venir_

> **Verbe :** tient la ligne derrière une bulle d'air.
> **Personnalité :** inébranlable, légère, dévouée.
> **Motivation :** garder les dormeuses en sécurité jusqu'à ce qu'elles puissent se réveiller. **Peur :** une brèche dans le mur qu'elle n'aurait pas vue.

| # | Nom (FR / EN) | Déblocage · recharge | Dans l'histoire |
|---|---|---|---|
| 0 | **Coup de lance** / Lance Strike | Niv. 1 · — | Une poussée courte et dure |
| 1 | **Alvéole** / Honeycomb Cell | Niv. 1 · recharge 1 | Une bulle d'air au motif d'alvéoles de papier |
| 2 | **Première ligne** / Front Line | Niv. 10 · recharge 1 | Elle se place devant les autres, et sa lance traverse tout un rang |
| 3 | **Vent de papier** / Paper Wind | Niv. 20 · recharge 2 | Elle tourne sur place, et son nid de papier devient bourrasque |

| # | Type · portée · zone | Cible | Dégâts / effet chiffré | Description |
|---|---|---|---|---|
| 0 | CàC · 1 · case | unité | 6 | Un coup de lance. |
| 1 | Allié ou soi · 0–1 · case | allié | Élytre 1 tour | Le prochain coup est absorbé. |
| 2 | CàC · 1 · ligne de 3 | unité | 8 · soi : Provocation 1 tour | Traverse un rang et attire les coups. |
| 3 | Soi · 0 · croix | soi | 6 · Dispersion · soi : Élytre 1 tour | Écarte les ennemis et s'abrite. |

**Ce que le kit doit faire sentir :** Elle tient la ligne derrière une bulle de papier, légère et inébranlable.

<!-- pagebreak -->

## Annexe : valeurs par niveau
Calculées avec la règle proposée : PV +16 par palier, dégâts +4 par palier (+2 par coup pour 2 coups). Dégâts : **au déblocage → au niveau 30** (compétences 0 et 1 au niveau 1, 2 au niveau 10, 3 au niveau 20), avant Dos, Fragilisé, Affaibli et Fureur.

| Insectom | PV niv. 1 · 10 · 20 · 30 | Comp. 0 (niv. 1) | Comp. 1 (niv. 1) | Comp. 2 (niv. 10) | Comp. 3 (niv. 20) |
|---|---|---|---|---|---|
| Aerotom | 24 · 40 · 56 · 72 | 8 → 20 | 6 → 18 | 10 → 18 | 16 → 20 |
| Arenatom | 34 · 50 · 66 · 82 | 8 → 20 | 4 → 16 | 12 → 20 | 16 → 20 |
| Bombardotom | 28 · 44 · 60 · 76 | 6 → 18 | 4 → 16 | 12 → 20 | 14 → 18 |
| Bullatom | 30 · 46 · 62 · 78 | 6 → 18 | 4 → 16 | 10 → 18 | 16 → 20 |
| Capacitom | 30 · 46 · 62 · 78 | 6 → 18 | 2×4 → 2×10 | 12 → 20 | 16 → 20 |
| Cindertom | 26 · 42 · 58 · 74 | 6 → 18 | 6 → 18 | 10 → 18 | 16 → 20 |
| Cryotom | 28 · 44 · 60 · 76 | 6 → 18 | 6 → 18 | 10 → 18 | 14 → 18 |
| Filatom | 30 · 46 · 62 · 78 | 6 → 18 | 4 → 16 | 12 → 20 | 14 → 18 |
| Frimatom | 28 · 44 · 60 · 76 | 6 → 18 | 4 → 16 | 10 → 18 | 14 → 18 |
| Fulgitom | 26 · 42 · 58 · 74 | 8 → 20 | 6 → 18 | 2×6 → 2×10 | 16 → 20 |
| Geotom | 42 · 58 · 74 · 90 | 8 → 20 | — | 12 → 20 | 16 → 20 |
| Givrotom | 30 · 46 · 62 · 78 | 6 → 18 | — | — | — |
| Herbatom | 34 · 50 · 66 · 82 | 6 → 18 | — | 10 → 18 | 14 → 18 |
| Indratom | 36 · 52 · 68 · 84 | 8 → 20 | 6 → 18 | 8 → 16 | 16 → 20 |
| Jabatom | 36 · 52 · 68 · 84 | 8 → 20 | 2×4 → 2×10 | 12 → 20 | 18/16 → 22/20 |
| Lignotom | 40 · 56 · 72 · 88 | 6 → 18 | — | 10 → 18 | 16 → 20 |
| Lustratom | 34 · 50 · 66 · 82 | 6 → 18 | — | — | — |
| Noctutom | 28 · 44 · 60 · 76 | 6 → 18 | 4 → 16 | — | 14 → 18 |
| Pelagotom | 38 · 54 · 70 · 86 | 6 → 18 | 4 → 16 | — | 16 → 20 |
| Phyllatom | 24 · 40 · 56 · 72 | 8 → 20 | 6 → 18 | 2×6 → 2×10 | 16 → 20 |
| Pyrotom | 34 · 50 · 66 · 82 | 8 → 20 | 6 → 18 | 14 → 22 | 16 → 20 |
| Sanguitom | 34 · 50 · 66 · 82 | 8 → 20 | 6 → 18 | 12 → 20 | 14 → 18 |
| Sillatom | 34 · 50 · 66 · 82 | 8 → 20 | 6 → 18 | — | 16 → 20 |
| Spinotom | 36 · 52 · 68 · 84 | 8 → 20 | — | 12 → 20 | 16 → 20 |
| Tectotom | 34 · 50 · 66 · 82 | 6 → 18 | 4 → 16 | 10 → 18 | 14 → 18 |
| Termitom | 36 · 52 · 68 · 84 | 6 → 18 | — | 10 → 18 | 16 → 20 |
| Vespatom | 38 · 54 · 70 · 86 | 6 → 18 | — | 12 → 20 | 14 → 18 |
