# Givrotom → Givrotomex

_GLACE · Soutien · Les Derniers du Givre · Hiver · Espèce réelle : chenille ours laineux arctique (*Gynaephora groenlandica*) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** abrite ses alliés dans des cocons de givre.
> **Pitch :** la chenille qui a gelé hiver après hiver, et s'est réveillée à chaque fois.

## Histoire
- **Personnalité (3 mots) :** chaleureuse, têtue, discrète.
- **Qui est-ce :** une chenille ronde et touffue, couverte de poils givrés, un peu trop grosse et lente. Givrotom passe ses journées dans la lumière pâle, le visage
  tourné vers le soleil, et ses nuits enroulée autour de celui qui a froid. C'est l'amie qui arrive avec une couverture et sans explication.
  Les autres insectes trouvent les Derniers du Givre sombres ; Givrotom est l'exception qui les fait douter. Elle dit que l'hiver n'est pas un ennemi, « juste un long sommeil ».
- **Désir :** que chacun reste assez au chaud pour se réveiller. **Peur :** être la dernière réveillée.
- **Relations :**
  - **Frimatom :** sa seule amie. Givrotom l'a trouvée dans la neige et l'a abritée sans poser une seule question.
  - **Le Gardien de l'Hiver** (boss de la Glace) : une autre chenille ours laineux, gelée cent fois. Givrotom l'appelle « le vieux » et lui rend visite.
  - **Pyrotom :** l'Attiseur qui regarde les cocons de Givrotom comme s'il devait les connaître.
  - **Cryotom :** la tisseuse dont l'abri de soie l'a gardée en vie dans le nid gelé. Ni l'une ni l'autre ne parle de ce nid.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Givrotom a grandi dans le nid gelé que le Gardien a scellé pour affamer un Invité. C'était la plus jeune, blottie au fond d'un abri de soie, et elle a dormi pendant
la fin. Elle a gelé et dégelé chaque hiver depuis, et s'est réveillée à chaque fois. Elle ne sait pas comment le nid s'est fini. Elle sait seulement que l'ancien
qui a scellé la porte est toujours là, debout. Personne ne lui a dit qu'elle avait été scellée avec eux.

## Évolution : Givrotomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée. Il n'y a plus d'hiver pour dormir, alors son cocon n'a jamais le droit de s'achever.
  - *Après le Tournant :* le dernier printemps. Elle dort tout son hiver, et se réveille avec des ailes.
- **Changement visuel :**
  - Majeur : de petites ailes givrées se déploient dans le dos, à la place du dos nu de la chenille. C'est une **exception de métamorphose prévue** (DA §11) : nouveau rig et nouveau squelette, avec une filiation gardée par les yeux, le motif des poils et la palette.
  - Secondaires : le manteau de poils s'allonge et se couvre de givre en couches ; les filières à soie derrière la tête deviennent une paire de glandes à soie bien visible.
- **Changement de kit :** Compétence 3 *Voile de givre* : toute une ligne abritée d'un coup, avec une seconde peau de glace.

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

Nouveau titre : **Gardien du Duvet** pour les deux formes (avant : *Chenille du Givre* / *Papillon des Neiges*). **Point ouvert :** le titre évolué ne dit plus papillon, et Givrotomex emprunte le modèle de la chenille. Notre évolution (la chenille devient le papillon des neiges) attend l'avis de l'équipe : la garder pour un futur modèle évolué, ou l'abandonner ? L'ancienne chenille est gardée pour le PvE (`monster_givrotom`).

La forme évoluée emprunte le modèle de base (`model_from` dans les données) ; pas encore de modèle évolué à part.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Bristle Flick / Coup de poil | Niv. 1 | Une secousse de son manteau givré | 10 dégâts, portée 1–2, diagonales permises, marque la case |
| 1 | Frost Cocoon / Cocon de givre | Niv. 1 | Elle enveloppe un allié dans un abri de soie et de glace | Portée 0–3, Inamovible 2 |
| 2 | Snow Shake / Secousse de neige | Niv. 10 · recharge 1 | Elle secoue la neige de son manteau sur l'ennemi | 13 dégâts, zone en croix, portée 1–3, Affaibli 1 |
| 3 | Frost Veil / Voile de givre | Niv. 20 (évolué) · recharge 1 | Toute une ligne abritée d'un coup | Zone en croix, portée 0–3, Inamovible 2, Ténacité 1 |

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
  - Entrée du Tome (L3) : « A gelé sept hivers. S'est réveillé sept fois. N'a jamais demandé à personne pourquoi il était encore là. »
  - Texte de carte (L2) : « Il arrive toujours avec une couverture. »
- **Questions ouvertes :** quel lien écrire avec le Gardien : frère ou sœur, parent, ou le même individu ? L'exception de la métamorphose demande une décision art et production (voir aussi le titre évolué « Gardien du Duvet », revue B9).
