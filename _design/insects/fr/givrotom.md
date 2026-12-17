# Givrotom
_GLACE · Soutien · Les Hors-Saison · Hiver · Espèce réelle : chenille ours laineux arctique (*Gynaephora groenlandica*) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** abrite ses alliés dans des cocons de givre.
> **Pitch :** la chenille qui a gelé sept fois, et s'est réveillée à chaque fois.

## Histoire
- **Personnalité (3 mots) :** chaleureuse, têtue, discrète.
- **Qui est-elle :** une chenille ronde et touffue, couverte de poils givrés, un peu trop grosse et lente. Givrotom passe ses journées dans la lumière pâle, le visage
  tourné vers le soleil, et ses nuits enroulée autour de celui qui a froid. C'est l'amie qui arrive avec une couverture et sans explication.
  Les autres insectes trouvent les Hors-Saison sombres ; Givrotom est l'exception qui les fait douter. Elle dit que l'hiver n'est pas un ennemi, « juste un long sommeil ».
- **Désir :** que chacun reste assez au chaud pour se réveiller. **Peur :** être la dernière réveillée.
- **Relations :**
  - **Frimatom :** sa seule amie. Givrotom l'a trouvée dans la neige et l'a abritée sans poser une seule question.
  - **Le Gardien de l'Hiver** (boss de la Glace) : sa grande sœur, une chenille ours laineux gelée cent fois. Givrotom l'appelle « l'ancienne » et lui rend visite, sans savoir qu'elles sont sœurs.
  - **Pyrotom :** l'Attiseur qui regarde les cocons de Givrotom comme s'il devait les connaître.
  - **Cryotom :** la tisseuse dont l'abri de soie l'a gardée en vie dans le nid gelé. Ni l'une ni l'autre ne parle de ce nid.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Givrotom a grandi dans le nid gelé que le Gardien a scellé pour affamer un Invité. C'était la plus jeune, blottie au fond d'un abri de soie, et elle a dormi pendant
la fin. Elle a gelé et dégelé à chaque vague de froid de la Geôle depuis (sept fois ; le Gardien, plus près de la porte, cent fois), et s'est réveillée à chaque fois. Elle ne sait pas comment le nid s'est fini. Elle sait seulement que l'ancienne
qui a scellé la porte, sa grande sœur, est toujours là, debout. Personne ne lui a dit qu'elle avait été scellée avec eux.

**Si l'Année tourne :** le dernier printemps. Elle dort tout son hiver, et se réveille avec des ailes.

## Modèle (approuvé : nadir/tripo_export/givrotom/)
Décrit d'après les notes d'intégration de l'équipe (commit fe14b9f2 et le guide Tripo §15) ; **vérifié sur la vue de face** (2026-11-07) ; les vues de dos et de côté (ailes, outils tenus) ne sont pas encore vérifiées.

| Champ | Sur le modèle |
|---|---|
| Silhouette | Chenille humanoïde trapue |
| Marqueurs d'espèce | Corps de fourrure (un seul matériau) ; une collerette et une queue, animées ; mèches blanches sur la crête ; antennes |
| Organe ou objet emblématique | Pattes à griffes (`frost_paws`), rigides ; pas d'outil séparé |
| Palette | Fourrure blanc crème sur un corps bleu marine sombre, une spirale cyan lumineuse sur le ventre : proche du brief, le marine remplace le brun-noir |
| Effet signature | *Cocon* et *Voile de givre* posent une coque autour de chaque allié |
| Par rapport au brief | Conforme : debout, trapue, en fourrure, sans outil. La « queue » tient lieu de la touffe de poils arrière |

Titre : **Gardien du Duvet** (avant : *Chenille du Givre*). **Plus d'évolution (équipe, 2026-11-21) :** Givrotom reste chenille pour de bon, ce que sa vérité cachée raconte déjà : le papillon qu'il aurait dû devenir ne vient jamais sous le Long Été. L'ancienne chenille est gardée pour le PvE (`monster_givrotom`).

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Bristle Flick / Coup de poil *(nom proposé)* | Niv. 1 | Une secousse de son manteau givré | 10 dégâts, portée 1–2, marque les cases touchées |
| 1 | Frost Cocoon / Cocon de givre | Niv. 1 | Elle enveloppe un allié dans un abri de soie et de glace | Sur soi ou un allié, portée 0–3, Inamovible 1, met l'allié en Repli |
| 2 | Snow Shake / Tempête de flocons | Niv. 10 · recharge 1 | Elle secoue la neige de son manteau sur l'ennemi | 13 dégâts, zone en croix, portée 1–3, Ralenti 1, marque les cases touchées |
| 3 | Frost Veil / Voile de givre | Niv. 20 · recharge 2 | Toute une ligne abritée d'un coup | Zone en croix, sur soi ou un allié, portée 0–3, Inamovible 1, Tenace 1, met l'allié en Repli |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Un cycle de vie d'environ 7 ans dans le Haut-Arctique (2 à 3 ans dans les populations alpines plus chaudes) ; presque tout à l'état de chenille. L'ancien chiffre de « 14 ans » est abandonné, non vérifié.
  - Les chenilles passent l'hiver dans des abris de soie (hibernacula), survivent jusqu'à environ −70 °C, et fabriquent du glycérol et de la bétaïne comme antigel.
  - Très poilues ; elles passent environ 60 % de leur temps à se chauffer face au soleil, ce qui les réchauffe jusqu'à 20 °C.
  - Des mouches tachinaires et une guêpe ichneumon tuent beaucoup de chenilles ; l'abri de soie les protège.
  - Source : Wikipédia (en), *Gynaephora groenlandica* (consultée le 2026-11-01).
- **Pistes de synergie (Phase 3) :** Inébranlable et Ténacité protègent le passif « rester immobile » de Frimatom et les marques de Cryotom ; l'immunité à la Brûlure est un contre discret aux équipes des Attiseurs.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C3) : « A gelé sept fois. S'est réveillée sept fois. N'a jamais demandé à personne pourquoi elle était encore là. »
  - Texte de carte (C2) : « Elle arrive toujours avec une couverture. »
- **Questions ouvertes :** lien avec le Gardien tranché le 2026-11-22 : sa grande sœur. L'exception de la métamorphose demande une décision art et production.
