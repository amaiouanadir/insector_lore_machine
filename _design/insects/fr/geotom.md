# Geotom
_TERRE · Tank · Les Profonds · Automne · Espèce réelle : bousier rouleur (*Scarabaeus*) · Modèle : À GUIDER · **Espèce changée le 2026-11-21 (équipe : Hamza, revue D9 ; c'était un byrrhe)**_
<!-- model: guide -->

> **Verbe :** attire tous les coups sur sa boule, et repousse l'ennemi.
> **Pitch :** le mur vivant des Profonds, et la boule qu'il ne lâche jamais.

## Histoire
- **Personnalité (3 mots) :** placide, têtu, dévoué.
- **Qui est-il :** un scarabée large et calme, à la carapace de bronze sombre, toujours à côté d'une boule de terre tassée haute comme sa taille.
  Au combat, la boule est un mur derrière lequel on s'abrite, puis un rocher qui renverse l'ennemi. Geotom ne la quitte jamais, ne la prête jamais,
  et ne dit jamais ce qu'il y a dedans. La nuit, il grimpe dessus et regarde longtemps le ciel. Les Profonds disent « on contourne un Geotom,
  on ne le traverse jamais », et Geotom le prend comme la plus belle chose qu'on ait dite de lui.
- **Motivation :** garder la boule à l'abri, et être la porte que personne ne franchit. **Peur :** perdre la boule ; un ciel sans étoiles.
- **Relations :**
  - **Termitom :** il bâtit les murs ; Geotom est le mur qui marche. Une longue amitié de travail, sans mots.
  - **Lignotom :** l'autre gardien des Profonds. Lignotom protège, Geotom bouche la brèche.
  - **Tectotom :** creuse les tunnels où Geotom roule sa boule.
  - **Les Invités :** quand un Invité passe, Geotom se met entre lui et la boule. Tout le monde le croit timide.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
La boule est une boule de ponte. L'œuf du prochain Geotom dort dedans, et elle aurait dû être enterrée dans la terre fraîche de l'automne pour que la larve éclose.
Sous le Long Été, la terre ne refroidit jamais : la boule n'est jamais enterrée, et l'œuf n'éclôt jamais. Geotom roule la même boule depuis plus longtemps
qu'aucun scarabée ne devrait vivre ; quand un Geotom tombe, un autre reprend la boule. Les anciens scribes de la cité de la vallée dessinaient un scarabée
qui roulait le soleil dans le ciel. Plus personne ne le roule.

**Si l'Année tourne :** il enterre la boule dans la terre d'automne, et l'œuf éclôt enfin. Geotom tient debout tout seul pour la première fois.

## Brief de modélisation (pour l'équipe artistique)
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

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Ball Bump / Choc de la boule *(nom proposé)* | Niv. 1 | Une poussée de la boule | 20 dégâts, au contact, marque les cases touchées |
| 1 | Telluric Push / Poussée tellurique | Niv. 1 | Il s'appuie sur la boule et pousse, comme on avance un mur | 17 dégâts, au contact, Poussée 1, marque les cases touchées |
| 2 | Shield Strike / Coup de bouclier | Niv. 10 · recharge 1 | Il lève la boule comme un bouclier, et tous les regards se tournent vers lui | 23 dégâts, au contact, se replie, soi : Provocation 1, marque les cases touchées |
| 3 | Quake / Séisme | Niv. 20 · recharge 2 | Il laisse tomber la boule : le sol résonne | 23 dégâts, zone 3×3, portée 0–1, Fragilisé 1, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Changement d'espèce (2026-11-21, Hamza, D9) :** byrrhe → bousier ; la fiche du byrrhe est dans `_snapshots/2026-11-21-pre-015/`. Gardé : le mur vivant, « on contourne un Geotom », l'indice des Invités, les amitiés. Abandonné : le réflexe de se rouler en boule et sa honte.
- **Faits de biologie utilisés (avec source) :**
  - Les bousiers rouleurs façonnent la bouse en boule et l'éloignent du tas en marchant à reculons, les pattes arrière sur la boule (Wikipédia *Bousier*).
  - La boule sert de nourriture ou de **boule de ponte** : elle est enterrée, la femelle y pond un œuf et la larve grandit dedans (Wikipédia *Bousier*).
  - *Scarabaeus satyrus* s'oriente la nuit grâce à la Voie lactée (Dacke et al. 2013, *Current Biology*) ; les rouleurs grimpent sur la boule pour prendre leur cap. Accroche : il regarde le ciel.
  - Les anciens Égyptiens voyaient le soleil roulé dans le ciel par un scarabée (Khépri). Accroche : le dessin des scribes.
  - Certains bousiers déplacent plus de 1 000 fois leur poids (Wikipédia *Onthophagus taurus*). Accroche : le tank.
- **Kit :** la proposition utilise Poussée, Garde, bouclier, Provocation et une zone en ligne, tous présents en V8. La Provocation va à un tank qui détourne les coups de la Reine.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C3) : « Grimpe sur la boule chaque nuit. Dit qu'il vérifie la route. La route, c'est le ciel. »
  - Texte d'ambiance de carte (C2) : « On le contourne. Tout le monde le contourne. »
- **Questions ouvertes :** le kit (refonte de l'équipe) ; la boule compte-t-elle comme l'accessoire séparé du rig (exception DA : un objet) ?
