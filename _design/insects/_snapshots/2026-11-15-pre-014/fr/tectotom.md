# Tectotom → Tectotomex

_TERRE · Contrôleur · Les Profonds · Automne · Espèce réelle : courtilière (*Gryllotalpa*), proposée d'après les vues (avant : fourmi magnan (*Dorylus*)) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** brise les formations.
> **Pitch :** la colonne qui ouvre la voie pour que les autres puissent creuser.

## Histoire
- **Personnalité (3 mots) :** brusque, agité, loyal.
- **Qui est-il (≤80 mots) :** l'avant-garde des Profonds. Tectotom marche en longues colonnes serrées, et les colonnes ne dévient pour rien : un mur
  d'ennemis est une chose à traverser. Derrière la colonne, les autres creusent en sécurité, et Tectotom en est fier. Il est bruyant, direct et
  déteste rester immobile. Demandez-lui ce qu'il cherche, il répond « la prochaine route », et il le pense.
- **Motivation :** ouvrir la route pour la colonie. **Peur :** s'arrêter, et le silence quand la colonne s'immobilise.
- **Relations :**
  - **Termitom :** son contraire. Termitom construit un mur, Tectotom en brise un. Ils se chamaillent comme de vieux voisins et comptent l'un sur l'autre.
  - **Geotom :** l'enclume de son marteau. Tectotom pousse les ennemis dans la ligne que tient Geotom.
  - **Arenatom :** le contre-attaquant derrière la colonne. Tectotom envoie l'ennemi à portée d'Arenatom.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les colonnes de Tectotom ont creusé les longs tunnels sous le Désert, pour fuir la chaleur. Après le Marché, les Invités ont suivi ces mêmes tunnels
et les ont trouvés chauds, stables et vides. Chaque Nid des Profondeurs où les Invités se cacheront après le Tournant se dresse sur une
route qu'a ouverte Tectotom. On ne le lui a jamais dit, et il ne cesserait pas de marcher si on le faisait.

## Évolution : Tectotomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée produit une marche qui ne peut plus s'arrêter. Tectotomex avance même quand la route est finie.
  - *Après le Tournant :* une colonne qui sait se reposer. Elle s'arrête au crépuscule et monte le premier camp d'automne de la colonie.
- **Changement visuel** (à partir du modèle de base) :
  - Majeur : la chitine des avant-bras s'allonge en longues plaques-lames incurvées (organiques, pas des armes), les outils du briseur de colonnes.
  - Secondaires : plaque de tête plus large et cou plus lourd ; bandes ambrées le long de l'abdomen.
- **Changement de kit :** SA3 *Entrave* : la colonne se plante dans le sol, comme un bivouac, et l'ennemi ne peut plus passer.

## Modèle (approuvé : tripo_export/tectotom/)
Décrit d'après les quatre vues et la pose de `tripo_export/tectotom/` (2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Voûtée, lourde et basse : larges épaules en plaques, jambes courtes et fléchies, la tête poussée en avant entre les épaules, un gros abdomen rayé derrière. Se lit comme un dôme plein avec deux pelles |
| Marqueurs d'espèce | **Courtilière** (grillon-taupe), pas une fourmi : d'énormes pattes avant en pelle (larges plaques plates marquées d'un hexagone, griffes sombres pour creuser) ; de très longues antennes rayées rabattues vers l'arrière ; des plaques dorsales superposées ; un abdomen rond et annelé |
| Organe ou objet emblématique | Les pattes avant en pelle (organe, pas d'outil séparé) |
| Palette | Corps brun-rouge sombre, plaques beige et argile, rayures ambre sur l'abdomen et les antennes, yeux orange lumineux : proche du brief (argile sombre / rouille / bande ambre) |
| Geste de personnalité | Pose : accroupi vers l'avant sur ses pelles, prêt à charger |
| Par rapport au brief | **Espèce différente.** Le brief demandait une fourmi légionnaire (taille fine, antennes coudées, plaque de tête de soldat, coin vers l'avant). Les vues montrent une courtilière : pas de taille de fourmi, de longues antennes droites, des pattes pour creuser. Gardés : pas de mandibules, pas d'outil séparé, palette de terre, carrure lourde |

**Point ouvert pour l'équipe (revue B10) :** l'espèce réelle de cette fiche (fourmi légionnaire) et son histoire (colonnes en marche) ne correspondent pas aux vues. Proposition : la fiche suit `tripo_export/` (courtilière, *Gryllotalpa*) ; le verbe « casse les formations » et le kit ne changent pas ; l'histoire est réécrite en creuseur qui perce par en dessous.

La forme évoluée (Tectotomex) n'a pas encore de modèle séparé.

## Attaques
Les mécaniques actuelles sont conservées. Les noms donnés par l'équipe sont gardés (l'anglais est une traduction) ; les noms génériques reçoivent une proposition. Aucun chiffre ne change.

| Slot | Actuel (données) | Nom (EN / FR) | Dans l'histoire | Mécanique |
|---|---|---|---|---|
| Base | Attaque de base | Vanguard Strike / Coup d'avant-garde **[nom proposé]** | Un coup d'avant-bras rapide en tête de colonne | Mêlée, diagonale autorisée |
| SA1 | Poussée | Push / Poussée | La colonne s'appuie et dégage la case | Mêlée, diagonale autorisée, repousse de 1 case |
| SA2 | Fracture | Fracture / Fracture | Frappe là où la ligne est la plus mince | Mêlée, diagonale autorisée, applique Fragile (1) |
| SA3 (évoluée) | Entrave | Hobble / Entrave | La colonne s'arrête net et la route est fermée derrière elle | Zone, portée 1–3, dégâts, Lenteur (1) |
| Passif | Poussée | Shove / Poussée | Ce qui se tient sur son chemin est déplacé | L'attaque simple repousse la cible d'une case (jamais lors d'un Contre) |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les colonies de fourmis magnans atteignent 20 millions d'individus, marchent en colonnes, et les plus gros soldats flanquent les ouvrières comme sentinelles sur le périmètre (Wikipédia *Dorylus*).
  - Les colonies passent d'un bivouac souterrain temporaire à l'autre, de quelques jours à ~3 mois (même source).
  - Plusieurs espèces pillent les termitières (même source) : une rivalité naturelle Tectotom/Termitom.
  - Ouvrières et soldats sont aveugles et communiquent par phéromones (même source). L'art garde des yeux (stylisation) ; le texte du Tome peut dire « suit l'odeur, pas la lumière ».
  - Les reines n'ont jamais d'ailes (même source).
  - Les soldats portent de grandes mandibules en ciseaux : **retirées de l'art** selon la DA ; remplacées par une plaque de tête plate et la chitine des avant-bras.
- **Pistes de synergie (Phase 3) :** Fragile + Poussée prépare de grosses collisions ; avec la ligne de Geotom et les contres d'Arenatom.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (N2) : « N'a jamais rien arrêté. On ne lui a jamais dit où mène la route. »
  - Texte d'ambiance de carte (N1) : « Avancer est une direction. La seule. »
- **Modèle (2026-11-08) :** les vues sont maintenant dans `tripo_export/tectotom/` et montrent une courtilière ; la section modèle de la fiche les suit. Ancienne note (2026-11-07) : l'équipe a intégré un nouveau modèle dans le jeu (commit 4f302652) : un **grillon-taupe** humanoïde voûté aux pattes en pelle, pas une fourmi. Ses vues sont dans `production/assets_src/019_controller_earth/concept/`, pas dans `tripo_export/tectotom/` (vide) : le modèle reste donc À GUIDER ici. S'il est approuvé tel quel, l'espèce et l'histoire de cette fiche devront suivre (un creuseur parti sous terre : il va avec les Profonds).
- **Questions ouvertes :** Tectotom doit-il apprendre la vérité sur les tunnels dans le Désert, et cesser de marcher ? Un bon moment narratif, à confirmer en Phase 5. La SA1 et le passif s'appellent tous deux « Poussée » dans les données : renommer le passif ?
