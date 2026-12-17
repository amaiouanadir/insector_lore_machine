# Frimatom → Frimatomex

_GLACE · Contrôleur · Les Derniers du Givre · Hiver · Espèce réelle : cigale périodique (*Magicicada*) · Modèle : À GUIDER_
<!-- model: guide -->

> **Verbe :** ralentit tout le combat avec son chant.
> **Pitch :** le chanteur en fuite du Chœur, qui gèle au bord de l'hiver.

## Histoire
- **Personnalité (3 mots) :** timide, hanté, doux.
- **Qui est-ce :** une cigale pâle qui vit seule au bord de la glace. Elle ne chante que la nuit, très bas, pour personne.
  Les autres insectes la trouvent sombre et un peu étrange : les cigales appartiennent à l'été, alors pourquoi celle-ci se cache-t-elle dans le froid ?
  Elle répond aux questions par des questions et écoute plus qu'elle ne parle. Quand le chant du soir du Chœur dérive vers le nord,
  Frimatom s'arrête et reste très immobile.
- **Désir :** être pardonnée, et voir le chant finir. **Peur :** être retrouvée par le Chœur, et chanter de nouveau.
- **Relations :**
  - **Le Chœur :** son propre chœur, qu'elle a abandonné.
  - **Givrotom :** la chenille qui l'a abritée dans la neige. Sa seule amie.
  - **Le Gardien de l'Hiver** (boss de la Glace) : Frimatom le connaît et se cache de lui.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Frimatom chantait dans le Chœur qui a arrêté l'année. Elle a chanté neuf cents soirs. Puis, un soir, elle s'est tue. C'est la seule chanteuse
qui se soit jamais arrêtée, et la seule encore en vie à savoir exactement ce que le Pacte a coûté. Elle a fui vers le froid, car c'est le seul endroit
où les Invités ne la suivront pas. Elle est le témoin clé de la Révélation (région de la Glace).

## Évolution : Frimatomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée fêle sa voix. Son chant devient plus fort et plus froid, et chanter lui fait mal.
  - *Après le Tournant :* le chant peut enfin finir. Frimatomex chante le dernier chant du Chœur, achevé, et n'a plus peur de lui.
- **Changement visuel :**
  - Majeur : les ailes portent de grands motifs de givre, peints dans la texture (pas de géométrie ajoutée).
  - Secondaires : le bâton-diapason se ramifie en une fourche plus large ; la posture se redresse, plus assurée.
- **Changement de kit :** SA3 *Hiver prolongé* : le chant d'hiver que le Chœur n'a jamais eu le droit de chanter.

## Brief de modélisation (pour l'équipe artistique)
Suit la DA v0.3. Modèle = À GUIDER.
| Champ | Proposition |
|---|---|
| Promesse émotionnelle | Sage mélancolique ; grâce fatiguée |
| Silhouette | Haute et verticale ; ailes repliées en toit sur le dos ; tête légèrement baissée |
| 3 marqueurs d'espèce | Tête large et arrondie, yeux très écartés ; ailes claires à quelques grandes nervures ; plaques de tymbals striées sur les côtés de l'abdomen |
| Organe ou objet emblématique | Un bâton-diapason de glace, séparé (pilote DA v0.3) |
| Geste de personnalité | Repos : écoute, la tête penchée. Petit geste : touche le bâton et le laisse sonner |
| Palette | Bleu ardoise / ivoire / accent cyan pâle |
| Promesse d'évolution | Les fines nervures de givre déjà visibles sur les ailes de base |
| Modèle approuvé le plus proche | Pelagotom : silhouette haute et noble, tons bleus, outil dans un fichier séparé (ici le bâton-diapason remplace l'épée) ; même finition et même échelle. |

**Fiche anatomique**
| Champ | Base | Évoluée |
|---|---|---|
| Type de corps | Bipède | Bipède |
| Bras / jambes | 2 / 2 | 2 / 2 |
| Antennes | 2, courtes et fines comme des soies (cigale) | 2, identiques |
| Ailes | 1 par côté, repliées en toit sur le dos (simplifié : les vraies cigales ont 2 paires) | 1 par côté, plus grandes, motif de givre peint |
| Abdomen | À l'arrière, strié, plaques de tymbals en miroir | À l'arrière, identique |
| Arme ou outil (séparé) | Bâton-diapason simple | Bâton-diapason ramifié |
| Interdits spécifiques | Pas de bouche : le chant vient des tymbals, jamais du visage | Pas d'ailes en forme de cape ; pas d'ailes en dentelle |

**Vues à livrer** (comme dans `tripo_export/`) : face (avant), dos, gauche, droite, plus l'arme ou l'outil seul s'il y en a un.

Toutes les formes suivent les règles de la DA : ni bouche, ni sourire, ni mandibules ; ni vêtement ni pseudo-vêtement ; symétrie gauche/droite parfaite ; ailes simples.

## Attaques
Les mécaniques actuelles sont conservées (vérifiées avec les données V6, `_current-kits.md`). Les noms d'attaque déjà donnés par l'équipe en V6 sont gardés ; les noms génériques (« Attaque de base ») reçoivent une proposition. Tout changement de mécanique est marqué **[PROPOSITION]** avec sa raison. Aucun chiffre ne change.

| Emplacement | Actuel (données) | Nom (EN / FR) | Dans l'histoire | Mécanique |
|---|---|---|---|---|
| Base | Attaque de base | Tymbal Click / Claquement de cymbale | Un claquement sec de ses tymbals | Portée 1–2 |
| SA1 | Chant du frimas | Rime Song / Chant du frimas (conservé) | Une seule note glacée | Portée 1–3, cible libre, taxe de mana 1 |
| SA2 | Souffle polaire | Winter Hush / Silence d'hiver | Une note si grave que l'air gèle. Renommée : « souffle » suggère une bouche | Zone, portée 1–3, Ralenti 1 |
| SA3 (évoluée) | Hiver prolongé | Winter Held Long / Hiver prolongé (conservé) | Le chant d'hiver que le Chœur n'a jamais chanté | Zone, portée 1–3, Ralenti 1, taxe de mana 1 |
| Passif | Veille | Listening / Écoute | Immobile, elle entend plus loin | Si elle n'a pas bougé ce tour : portée +1 |
