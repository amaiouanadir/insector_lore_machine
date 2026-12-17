# Bombardotom
_FEU · Contrôleur · Les Attiseurs · Été · Espèce réelle : coléoptère bombardier africain (*Stenaptinus insignis*) · Modèle : À GUIDER (nouveau modèle demandé, 2026-11-10)_
<!-- model: guide -->

> **Verbe :** ébouillante, fend les carapaces et étouffe sous la cendre.
> **Pitch :** l'artificier joyeux dont le ventre est une petite fournaise.

## Histoire
- **Personnalité (3 mots) :** joyeux, bricoleur, vantard.
- **Qui est-il :** le grand fanfaron de la route. Bombardotom fredonne en travaillant, tapote son abdomen lumineux pour « vérifier la pression », puis fouille
  chaque champ de bataille à la recherche de tout ce qui peut servir. Marchandises, fioles vides, une carte égarée. Il appelle ça la « récup » et pense que rien ne doit se perdre.
  C'est aussi celui que les Invités préfèrent : il est toujours content de recevoir un cadeau.
- **Motivation :** construire une Fournaise plus grande, meilleure et plus sûre pour tous. **Peur :** une pression qu'il ne peut pas relâcher.
- **Relations :**
  - **Cindertom :** le petit mage de feu dont il entretient le sceptre ; ils se disputent encore pour savoir qui fait le plus gros bang.
  - **Pyrotom :** le porteur stoïque que Bombardotom approvisionne en bric-à-brac et en ragots.
  - **Les Invités :** un client favori, toujours le premier à la boutique.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les vrais coléoptères bombardiers mélangent deux produits chimiques dans une chambre et relâchent la chaleur par pulsations, pour que la réaction n'abîme jamais leur corps. Les ancêtres de Bombardotom
faisaient pareil. Désormais, nourris par les cadeaux des Invités, ils ne peuvent plus cesser de fabriquer le mélange. Ils ont inscrit une habitude en forme de Fournaise dans leur propre corps, et la « pression »
que Bombardotom vérifie sans cesse est une pression qu'il ne peut plus évacuer. Ses charges ouvrent les épaves, la récup finit dans les boutiques des Invités, et il ne demande jamais d'où viennent les cadeaux.

**Si l'Année tourne :** une explosion maîtrisée et précise : la réaction a enfin une saison de repos entre deux.

## Brief de modélisation v2 (pour l'équipe artistique)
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

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Steam Puff / Bouffée de vapeur *(nom proposé)* | Niv. 1 | Une petite bouffée brûlante du mélange | 17 dégâts, portée 1–2, marque les cases touchées |
| 1 | Boiling Jet / Jet bouillant | Niv. 1 | Le vrai tour du coléoptère : deux produits simples rendus brûlants | 13 dégâts, portée 1–3, Brûlure 2, marque les cases touchées |
| 2 | Shaped Charge / Charge creuse | Niv. 10 · recharge 1 | Une charge creuse posée contre la carapace : elle la fend | 20 dégâts, zone en croix, portée 1–3, anneau 13, Fragilisé 1, marque les cases touchées |
| 3 | Ash Cloud / Nuage de cendres | Niv. 20 · recharge 2 | Un nuage de cendres chaudes : il brûle et ralentit qui s'y trouve | 17 dégâts, zone 3×3, portée 1–3, Brûlure 2, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Premier modèle (2026-11-08, pour mémoire) :** la description des vues du premier modèle est gardée dans `_snapshots/2026-11-10-pre-013/fr/bombardotom.md`.
- **Faits de biologie utilisés (avec source) :**
  - Deux glandes abdominales contiennent des hydroquinones et du peroxyde d'hydrogène ; des enzymes dans une chambre de réaction chauffent le mélange près de 100 °C ; le jet est tiré par pulsations rapides, ce qui protège le coléoptère de sa propre chaleur. Certaines espèces africaines peuvent faire pivoter l'ouverture des glandes sur 270° pour viser. Source : Wikipédia (en), *Bombardier beetle* (consultée le 2026-11-01 ; la section sur l'évolution y est signalée comme non sourcée, nous ne l'utilisons pas).
  - Les traits propres à *S. insignis* n'ont pas été vérifiés séparément ; les affirmations valent pour les bombardiers en général ou « certaines espèces africaines ».
- **Changements V6 pris en compte :** SA2 est maintenant Charge creuse (+fragile 2, remplace Pillage : l'idée de défausser une carte disparaît, la « récup » ne vit donc plus que dans le passif et l'histoire) ; SA3 est maintenant Météore (remplace Salve acide). La question ouverte sur la défausse et l'économie des boutiques est abandonnée.
- **Pistes de synergie (Phase 3, voir 04-synergies) :** la Charge de souffle nourrit la Termitière (collisions) et Fendre et frapper (Fragilisé 1) ; le Jet bouillant nourrit les Braises ; les murs abritent la ligne arrière ; le passif de pioche récompense les coups de grâce.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C1) : « Ne gâche rien. Les cadeaux compris, surtout les cadeaux. »
  - Texte de carte (C2) : « Ce n'est pas une fuite. C'est une fonction. »
  - Relique du marchand (C3, 2026-11-22) : « Un ressort de cuivre marqué d'un sceau de bombardier. Le marchand dit l'avoir trouvé. » (le joueur reconnaît le sceau s'il a Bombardotom : sa récup finit chez les Invités)
- **Mise à jour de l'équipe (2026-11) :** rôle magique → contrôleur ; Météore rendu à Cindertom (son origine en V5) ; SA3 provisoire *Nuage de cendres* (croix, portée 1–3, 14 / 19, Brûlure 2 + Ralenti 1). L'équipe a demandé un kit de contrôleur complet : voir les lignes [PROPOSITION].
- **Questions ouvertes :** l'exception DA pour le matériel (plus haut) ; murs de ferraille contre murs de Termitom (à qui appartiennent les murs ?) ; la poussée de la Charge de souffle rend-elle Bombardotom trop fort avec les marques de Vent (Phase 4) ?
