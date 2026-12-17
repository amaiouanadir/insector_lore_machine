# Lignotom
_PLANTE · Tank · Les Profonds · Printemps · Espèce réelle : lucane cerf-volant (*Lucanus cervus*) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** protège ses alliés, puis cloue l'ennemi.
> **Pitch :** le vieux lutteur des Tournois, élevé des années dans le bois mort.

## Histoire
- **Personnalité (3 mots) :** bourru, juste, usé par le temps.
- **Qui est-il :** un grand lutteur lent et honorable, avec une paire de bois ramifiés sur le front. Lignotom a passé des années à l'état de larve au
  cœur d'une bûche pourrissante, et il sent encore légèrement le vieux chêne. Dans les Tournois, il tenait le ring et jetait les challengers par-dessus
  le bord, sans jamais les blesser. Il protège toujours les faibles d'abord, puis s'occupe de celui qui est derrière. Il fait la leçon aux jeunes sur les règles.
- **Motivation :** garder le ring équitable et les faibles à couvert. **Peur :** un combat sans règles ; une bûche où plus rien de vivant ne reste.
- **Relations :**
  - **Indratom :** un cousin doré de sa lignée, emmené par les Attiseurs à la Fournaise. Lignotom porte le chêne, Indratom porte l'orage : deux lucanes, un seul vieux ring. Des rivaux qui connaissent chacun les prises de l'autre, et Lignotom n'a jamais cessé d'espérer une revanche, mais avec des règles.
  - **Arenatom :** son rival et ami des Tournois ; les deux partagent un long respect silencieux.
  - **Geotom :** l'autre gardien des Profonds ; Lignotom protège la ligne que Geotom tient.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
La lignée de Lignotom était celle des champions des anciens Tournois. Quand les Tournois sont devenus des guerres, sa colonie lui a donné du miel d'Invité pour le grossir en vue du ring.
Il est devenu énorme, mais seule une poignée de sa couvée est sortie de la bûche. Les dorés de sa lignée furent emmenés par les Attiseurs à la Fournaise,
et c'est le miel de la Fournaise qui les a dorés. La protection de Lignotom est épaisse parce qu'il ne veut plus que quelqu'un perde. Il enseigne aux jeunes les règles du
ring justement parce que le ring était la dernière chose que les Invités ne pouvaient pas acheter.

**Si l'Année tourne :** toute la patience du bois. Il attend l'hiver dans sa chambre et sort de la bûche au printemps, à la bonne taille.

## Modèle (approuvé : nadir/tripo_export/lignotom/)
Décrit d'après les notes d'intégration de l'équipe (commits 7a27b18c, f4f87c5b, 355cf175) ; **vérifié sur toutes les vues** de `nadir/tripo_export/` (face le 2026-11-07 ; dos, côtés et accessoires le 2026-11-08).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Colosse d'écorce humanoïde |
| Marqueurs d'espèce | Grandes cornes qui montent de la tête ; de la mousse sur les épaules ; une gemme verte sur la poitrine ; plaques châtaigne et écorce |
| Organe ou objet emblématique | Bouclier : **absent de `nadir/tripo_export/lignotom/`** (aucun bouclier sur les vues, pas de fichier d'accessoire). À demander à Hamza |
| Palette | Châtaigne et brun écorce avec du vert mousse ; une gemme verte : proche du brief, qui ne voulait aucune lueur |
| Effet signature | *Coup de bouclier*, *Prison de ronces*, écorce protectrice |
| Par rapport au brief | Carrure lourde et cornes conformes. Les cornes sont grandes et courbées vers le haut, pas la fourche courte vers l'avant du brief : le contraste avec Indratom repose sur la couleur et la carrure. Le dos est couvert de plaques d'écorce superposées jusqu'aux genoux ; elles se lisent comme ses propres plaques (mousse sur les épaules et les genoux) |

Remplace l'ancien lucane à six pattes. Contraste « pas Indratom » (ancien brief : bas, mat, cornes courtes en fourche) : les vues montrent de hautes cornes courbes et une posture droite ; le fini mat et la couleur le distinguent.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Antler Knock / Coup de ramure *(nom proposé)* | Niv. 1 | Un coup des grandes ramures | 13 dégâts, au contact, marque les cases touchées |
| 1 | Protective Bark / Écorce protectrice | Niv. 1 | Enveloppe un allié d'une couche d'écorce | Sur soi ou un allié, portée 0–3, Urticant 1, 10 carapace |
| 2 | Plant Rampart / Rempart végétal | Niv. 10 · recharge 1 | Un mur de feuilles et de branches s'élève au-dessus de l'équipe | Zone en croix, sur soi ou un allié, portée 0–3, 10 carapace |
| 3 | Bramble Prison / Prison de ronces | Niv. 20 · recharge 3 | La prise finale du ring : cloué, impuissant | 20 dégâts, au contact, Étourdi 1, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les larves se nourrissent de bois pourrissant et mettent 3 à 7 ans à se nymphoser (Wikipédia *Lucanus cervus*).
  - Les mâles utilisent leurs mandibules hypertrophiées en forme de bois pour combattre leurs rivaux, en essayant de les jeter hors de la bûche ou de la branche ; elles sont trop faibles pour blesser (même source).
  - Les adultes vivent quelques semaines et boivent sève, nectar et fruits tombés (même source).
  - Les adultes volent lentement et maladroitement au crépuscule (même source) : non utilisé (0 aile).
  - Couleur « noir à élytres rougeâtres » selon la même source.
  - L'espèce d'Indratom (lucane doré, *Lamprima aurata*) est aussi un lucane (Lucanidae, Wikipédia) : la parenté est plausible ; le lien « la lignée de Lignotom emmenée à la Fournaise » est de la pure fiction, une hypothèse.
- **Pistes de synergie (Phase 3) :** famille des boucliers avec Geotom ; Poussée + Étourdissement avec les murs de Termitom ; cartes à thème Tournoi ; un possible fragment de revanche Lignotom contre Indratom en PvP/PvE.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C2) : « Sept ans dans le noir d'une bûche. Trois semaines de lumière. Il dit que cela suffisait. »
  - Texte d'ambiance de carte (C1) : « Personne ne tombe du ring sous ma garde. »
- **Questions ouvertes :** l'histoire du « champion nourri au miel » contre la biologie réelle (les larves mangent du bois) : à garder comme fiction uniquement. Faut-il un fragment de l'époque des Tournois dans les arènes du Désert ? L'équipe Indratom accepte-t-elle le lien de cousinage (la fiche d'Indratom n'est pas encore écrite) ?
