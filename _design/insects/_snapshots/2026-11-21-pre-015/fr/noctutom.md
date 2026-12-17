# Noctutom → Noctutomex

_VENT · Contrôleur · Les Derniers du Givre · Automne · Espèce réelle : papillon bogong (*Agrotis infusa*) · Modèle : FAIT (nadir/tripo_export/noctutom/)_
<!-- model: done -->

> **Verbe :** aveugle et échange les places.
> **Pitch :** la voyageuse de la nuit, qui se souvient encore du chemin du retour.

## Histoire
- **Personnalité (3 mots) :** rêveuse, douce, précise.
- **Qui est-ce :** un papillon de nuit brun et doux, qui marche et vole dans le noir, et brille un peu au clair de lune. Noctutom, c'est celle à qui l'on demande son chemin,
  et elle ne se trompe jamais. Elle passe d'un allié à l'autre en un battement, et personne ne la voit venir ni partir. On dit les Derniers du Givre
  sombres ; Noctutom n'est pas sombre, seulement lointaine, comme si elle écoutait encore un endroit qui n'est pas ici.
- **Désir :** retrouver le chemin de la maison. **Peur :** le noir sans étoiles et sans direction.
- **Relations :**
  - **Aerotom :** un autre migrateur. Ils suivent les mêmes routes en silence.
  - **Frimatom :** Noctutom écoute son chant de nuit et dit qu'il lui rappelle le soir.
  - **Les Invités :** Noctutom ne s'est jamais fiée à leurs lampes ; une lumière qui ne bouge pas est un mauvais guide.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les vrais papillons bogong parcourent des centaines de kilomètres jusqu'à des grottes fraîches, et y attendent la fin de l'été. Dans le Long Été, aucun automne ne les renvoie chez eux.
Chaque été, d'autres semblables y entrent, et aucun n'en ressort : le sol de la grotte est couvert de ceux qui ont attendu. Noctutom est celle qui s'est réveillée et est partie chercher le chemin du retour.
Elle sait où est la maison. Elle ne peut pas y aller, car le vent qui porte les papillons n'est jamais venu.

## Évolution : Noctutomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée. Elle commence une migration qui ne mène nulle part et tourne en rond autour de la grotte.
  - *Après le Tournant :* le long vol d'automne vers la maison, avec les dernières de la grotte derrière elle.
- **Changement visuel :**
  - Majeur : les ailes s'élargissent et portent une paire de grandes taches en forme d'yeux et des bandes sombres (texture seulement, pas de géométrie ajoutée).
  - Secondaires : antennes plumeuses en miroir ; posture un peu plus haute et plus droite, comme un navigateur à la barre.
- **Changement de kit :** Compétence 3 *Cap perdu* (**[PROPOSITION]** de renommage de *Tourbillon*) : tout le terrain tourne et chacun regarde du mauvais côté.

## Modèle (approuvé : nadir/tripo_export/noctutom/)
Décrit d'après les notes d'intégration de l'équipe (commit 17551982) ; **vérifié sur la vue de face** (2026-11-07) ; les vues de dos et de côté (ailes, outils tenus) ne sont pas encore vérifiées.

| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Guide rêveur ; calme, doucement triste |
| Silhouette | Papillon de nuit debout, deux larges ailes et une collerette de fourrure ; bras abaissés, coudes fléchis |
| 3 marqueurs d'espèce | Antennes plumeuses ; larges ailes ; collerette de fourrure sur le thorax |
| Organe ou objet emblématique | Les ailes et les yeux (l'éclair du *Reflet aveuglant* sort des yeux) |
| Geste de personnalité | Au repos : lève la tête, comme si elle lisait le ciel. Petit geste : frotte une antenne contre l'autre |
| Palette | Brun chaud, orange et crème avec de petits accents sarcelle (vue de face) : plus chaude que le brief (brun sombre / crème lunaire / sarcelle pâle) |
| Comment l'histoire l'explique | La fourrure la garde au chaud pour les nuits froides de la grotte dont elle rêve encore ; les plaques dures des épaules et des bras sont sa propre chitine, polie par les longs vols |

Modèle vs DA v0.3 (pour mémoire) : épaulières, longues plaques de bras et gants sont cités dans les notes de rig. S'ils se lisent comme une armure ou des gants sur les vues, ce sont des pseudo-vêtements (DA). Modèle approuvé ; rien à corriger sauf avis de l'équipe.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Wing Flick / Battement d'aile (nom proposé) | Niv. 1 | Un coup d'aile | 13 dégâts, portée 1–2, diagonales permises, marque la case |
| 1 | Blinding Glint / Reflet aveuglant | Niv. 1 | Un éclat d'écailles d'aile dans les yeux : l'ennemi se détourne | 13 dégâts, portée 1–3, retourne la cible |
| 2 | Wingswap / Échange aérien | Niv. 10 · recharge 1 | Elle change de place avec un allié en un battement | Sur un allié, portée 1–3, échange avec un allié |
| 3 | Whirl / Tourbillon | Niv. 20 (évolué) · recharge 1 | Le terrain tourne et chacun perd sa direction | 13 dégâts, zone en croix, portée 1–3, retourne la cible |

**Pour l'équipe :** les compétences 1 et 3 retournent toutes deux les cibles, comme le fait déjà la réaction Tourbillon d'une marque de Vent ; la compétence 3 porte aussi le nom *Tourbillon*. Notre proposition de kit (revue B7) est remplacée par la V8 et gardée dans la sauvegarde.

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les noctuelles Bogong migrent jusqu'à environ 965 km dans chaque sens, des plaines où elles se reproduisent vers les Alpes australiennes au printemps, et retour à l'automne.
  - Une étude de 2018 montre qu'elles combinent le champ magnétique terrestre et des repères visuels ; une étude plus récente (2025) suggère aussi les étoiles.
  - L'été, elles estivent dans des grottes et des fissures fraîches, en groupes serrés (jusqu'à environ 17 000 par mètre carré), sans se nourrir.
  - Envergure de 40 à 50 mm, brun sombre avec deux taches claires sur les ailes. Classée En danger par l'UICN (2021).
  - Source : Wikipédia (en), *Bogong moth* (consultée le 2026-11-01).
- **Abandonné :** l'explication par des « ocelles » du passif sans dos. La source décrit des taches claires, pas des ocelles, et aucun sens vérifié de vision tout autour. Le passif est gardé en mécanique et réexpliqué comme le sens du cap d'une navigatrice (lore), d'où le renommage **[PROPOSITION]** (nom seulement, aucune mécanique).
- **Pistes de synergie (Phase 3, voir 04-synergies) :** l'Échange aérien et le Cap perdu préparent Aerotom et Fulgitom pour des attaques de dos ; l'Engourdi de la Poudre d'écailles rejoint le Long Gel (comme la réaction Doigts gourds) ; ses marques de Vent préparent la réaction Tourbillon pour les alliés Foudre et Glace.
- **Mise à jour de l'équipe (2026-11) :** nouveau modèle Tripo (papillon de nuit, antennes plumeuses, ailes, collerette de fourrure, 8 clips, famille d'effets « moth ») ; Reflet aveuglant passe de AWAY à FLIP ; l'équipe a demandé un nouveau kit (voir les lignes [PROPOSITION]).
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (L4) : « A quitté la grotte seule. N'a pas dit où sont les autres. »
  - Texte de carte (L2) : « Elle sait toujours de quel côté est la maison. »
- **Questions ouvertes :** la grotte des papillons endormis apparaît-elle comme un événement de la Glace ou du Désert ? Le VENT a besoin d'un effet visuel dans le Long Été.
