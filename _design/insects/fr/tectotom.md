# Tectotom
_TERRE · Contrôleur · Les Profonds · Automne · Espèce réelle : courtilière (*Gryllotalpa*) (équipe, 2026-11-21, revue R6 ; c'était une fourmi magnan) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** brise les formations.
> **Pitch :** le fouisseur qui ouvre la voie sous les pieds de tout le monde.

## Histoire
- **Personnalité (3 mots) :** brusque, agité, loyal.
- **Qui est-il :** le fouisseur des Profonds. Tectotom ne contourne pas un mur d'ennemis : il passe dessous. Ses mains-pelles ouvrent un tunnel
  en un souffle, et le sol s'effondre où il le veut. Derrière lui, les autres creusent en sécurité, et Tectotom en est fier. Il est bruyant, direct et
  déteste rester immobile ; au crépuscule, il chante depuis son terrier, un trille grave et rauque qui porte loin. Demandez-lui ce qu'il cherche, il répond « la prochaine route », et il le pense.
- **Motivation :** ouvrir la route pour la colonie. **Peur :** s'arrêter, et le silence quand personne ne répond à son chant.
- **Relations :**
  - **Termitom :** son contraire. Termitom dresse un mur, Tectotom creuse dessous. Ils se chamaillent comme de vieux voisins et comptent l'un sur l'autre.
  - **Geotom :** l'enclume de son marteau. Tectotom pousse les ennemis dans la ligne que tient Geotom.
  - **Arenatom :** le duelliste qui attend au bout de ses tunnels. Tectotom envoie l'ennemi à portée d'Arenatom.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les siens ont creusé les longs tunnels sous le Désert, pour fuir la chaleur. Après le Pacte, les Invités ont suivi ces mêmes tunnels
et les ont trouvés chauds, stables et vides. Chaque Nid des Profondeurs où les Invités se cacheront après le Tournant se dresse sur une
route qu'a ouverte Tectotom. On ne le lui a jamais dit. Et chaque soir, il chante encore dans son terrier, taillé en cornet pour porter le chant,
pour un printemps qui ne revient jamais.

**Si l'Année tourne :** un fouisseur qui sait se reposer. Il s'arrête au crépuscule, et son chant reçoit enfin une réponse.

## Modèle (approuvé : nadir/tripo_export/tectotom/)
Décrit d'après les quatre vues et la pose de `nadir/tripo_export/tectotom/` (2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Voûtée, lourde et basse : larges épaules en plaques, jambes courtes et fléchies, la tête poussée en avant entre les épaules, un gros abdomen rayé derrière. Se lit comme un dôme plein avec deux pelles |
| Marqueurs d'espèce | **Courtilière** (grillon-taupe), pas une fourmi : d'énormes pattes avant en pelle (larges plaques plates marquées d'un hexagone, griffes sombres pour creuser) ; de très longues antennes rayées rabattues vers l'arrière ; des plaques dorsales superposées ; un abdomen rond et annelé |
| Organe ou objet emblématique | Les pattes avant en pelle (organe, pas d'outil séparé) |
| Palette | Corps brun-rouge sombre, plaques beige et argile, rayures ambre sur l'abdomen et les antennes, yeux orange lumineux : proche du brief (argile sombre / rouille / bande ambre) |
| Geste de personnalité | Pose : accroupi vers l'avant sur ses pelles, prêt à charger |
| Par rapport au brief | **Espèce différente.** Le brief demandait une fourmi légionnaire (taille fine, antennes coudées, plaque de tête de soldat, coin vers l'avant). Les vues montrent une courtilière : pas de taille de fourmi, de longues antennes droites, des pattes pour creuser. Gardés : pas de mandibules, pas d'outil séparé, palette de terre, carrure lourde |

**Décidé (Hamza, 2026-11-21, revue R6) :** l'espèce est la courtilière des vues ; l'histoire ci-dessus est réécrite pour elle (plus de colonnes en marche).

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Shovel Jab / Coup de pelle *(nom proposé)* | Niv. 1 | Un coup rapide de la main-pelle | 13 dégâts, au contact, marque les cases touchées |
| 1 | Shove / Poussée | Niv. 1 | Ce qui se tient sur son chemin est déplacé | 10 dégâts, au contact, Poussée 1, marque les cases touchées |
| 2 | Fracture / Fracture | Niv. 10 · recharge 1 | Frappe là où la ligne est la plus mince | 20 dégâts, ligne de 2, portée 1, puis 13 aux cases suivantes, Poussée 1, Fragilisé 1, marque les cases touchées |
| 3 | Fault Line / Ligne de faille | Niv. 20 · recharge 2 | Il creuse sous la ligne ennemie, et le sol cède | 17 dégâts, zone en croix, portée 1–3, Dispersion (repousse d'1 case les ennemis autour de la cible), Fragilisé 1, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les courtilières (*Gryllotalpa*) creusent avec de larges pattes avant en pelle et vivent surtout sous terre ; les mâles chantent depuis leur terrier, et certaines espèces le taillent en cornet qui amplifie le chant (Wikipédia *Courtilière*).
  - Les colonies passent d'un bivouac souterrain temporaire à l'autre, de quelques jours à ~3 mois (même source).
  - Plusieurs espèces pillent les termitières (même source) : une rivalité naturelle Tectotom/Termitom.
  - Ouvrières et soldats sont aveugles et communiquent par phéromones (même source). L'art garde des yeux (stylisation) ; le texte du Tome peut dire « suit l'odeur, pas la lumière ».
  - Les reines n'ont jamais d'ailes (même source).
  - Les soldats portent de grandes mandibules en ciseaux : **retirées de l'art** selon la DA ; remplacées par une plaque de tête plate et la chitine des avant-bras.
- **Pistes de synergie (Phase 3) :** Fragile + Poussée prépare de grosses collisions ; avec la ligne de Geotom et les contres d'Arenatom.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C2) : « N'a jamais rien arrêté. On ne lui a jamais dit où mène la route. »
  - Texte d'ambiance de carte (C1) : « Avancer est une direction. La seule. »
- **Modèle (2026-11-08) :** les vues sont maintenant dans `nadir/tripo_export/tectotom/` et montrent une courtilière ; la section modèle de la fiche les suit. Ancienne note (2026-11-07) : l'équipe a intégré un nouveau modèle dans le jeu (commit 4f302652) : un **grillon-taupe** humanoïde voûté aux pattes en pelle, pas une fourmi. Ses vues sont dans `production/assets_src/019_controller_earth/concept/`, pas dans `nadir/tripo_export/tectotom/` (vide) : le modèle reste donc À GUIDER ici. S'il est approuvé tel quel, l'espèce et l'histoire de cette fiche devront suivre (un creuseur parti sous terre : il va avec les Profonds).
- **Questions ouvertes :** Tectotom doit-il apprendre la vérité sur les tunnels dans le Désert, et cesser de marcher ? Un bon moment narratif, à confirmer en Phase 5. La SA1 et le passif s'appellent tous deux « Poussée » dans les données : renommer le passif ?
