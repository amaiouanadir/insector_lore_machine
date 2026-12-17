# Sanguitom
_VENT · Physique · Les Marais · Automne · Espèce réelle : moustique commun (*Culex pipiens*), femelle · Titre : *Danseuse du Crépuscule* · Modèle : FAIT (2026-11-17) · **Nouveau (2026-11-10), accepté par l'équipe le 2026-11-21 (revue R4)**_
<!-- model: done -->

> **Verbe :** reprend en vie ce qu'elle donne en coups.
> **Pitch :** la danseuse du soir sur l'étang, qui emprunte toujours un peu plus qu'elle ne rend.

## Histoire
- **Personnalité (3 mots) :** charmeuse, affamée, vive.
- **Qui est-elle :** chaque soir, au-dessus de l'eau calme des Marais, Sanguitom danse dans l'essaim et chante avec ses
  ailes : une note aiguë et fine que tout le monde connaît. Elle est légère, rapide et drôle, et ne reste jamais longtemps au même
  endroit. En combat, elle fonce, prend une gorgée et repart, un peu plus forte à chaque fois. Elle dit qu'elle ne fait qu'« emprunter ».
  Les Marais l'adorent, et gardent une main sur leur bras quand elle rit.
- **Motivation :** continuer à danser ; ne jamais être celle qui faiblit la première. **Peur :** l'immobilité ; un soir froid sans rien à boire.
- **Relations :**
  - **Lustratom :** elles sont nées dans le même étang. L'éphémère nettoie l'eau ; les petits du moustique ont besoin d'une eau calme et tiède. Elles s'aiment et ne sont pas d'accord sur ce à quoi sert l'eau.
  - **Bullatom :** la citerne vivante lui refuse une seule goutte, à chaque fois, poliment.
  - **Les Invités :** eux aussi vivent des autres. Elle l'a remarqué, et elle n'aime pas y penser.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Seule la femelle moustique boit du sang, et seulement pour faire ses œufs. Quand les jours raccourcissaient, son espèce s'arrêtait :
à l'automne, elle se cachait, vivait de nectar et de sa propre graisse, et dormait tout l'hiver sans boire à personne. Sous le Long Été,
les jours ne raccourcissent jamais. Elle ne reçoit jamais le signal de s'arrêter, alors elle n'arrête jamais d'avoir besoin. Elle n'est
pas une Invitée, mais elle les comprend mieux que personne, et c'est son secret.

**Si l'Année tourne :** en saison, le sommeil d'automne : elle se cache, vit de nectar et de graisse, et ne boit à personne jusqu'au printemps.

## Modèle (validé : nadir/tripo_export/sanguitom/)
Vérifié sur les vues de face, de dos, de gauche, la pose et la rapière (2026-11-21). Dans le jeu depuis le 2026-11-17 (riggé, 10 clips de danse, VFX peints).

| Champ | Sur le modèle |
|---|---|
| Silhouette | Une danseuse grande et fine ; taille étroite ; un abdomen effilé rayé de rubis lumineux ; un col d'écailles crème aux épaules |
| Marqueurs d'espèce | De longues antennes plumeuses ; une trompe fine visible de profil ; deux ailes transparentes (pack séparé, rabattues dans le dos au repos) ; de longues jambes fines |
| Organe ou objet emblématique | **La rapière, un accessoire séparé** (`rapier/`) : une lame fine couleur rubis, une garde dorée sertie d'un rubis, une poignée rouge |
| Palette | Cramoisi sombre et rubis, avec des accents crème et or |
| Écarts au brief | **Gardés tels quels par l'équipe (réunion du 2026-11-21) :** les antennes plumeuses et la trompe restent, les pieds à talon se lisent comme une pièce d'armure, la palette reste rubis. En jeu, l'équipe a déjà rendu les deux antennes symétriques et dégagé la trompe (2026-11-17) |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Needle / Aiguille | Niv. 1 | Une piqûre rapide, et elle est déjà partie | 17 dégâts, au contact, marque les cases touchées |
| 1 | Sip / Piqûre | Niv. 1 | Elle boit un peu à la blessure | 13 dégâts, au contact, vol de vie 25 %, marque les cases touchées |
| 2 | Evening Dance / Danse du soir | Niv. 10 · recharge 1 | Elle fonce sur l'air du soir | 23 dégâts, portée 1–3, charge, marque les cases touchées |
| 3 | Dusk Swarm / Essaim du crépuscule | Niv. 20 · recharge 2 | Tout l'essaim du soir tombe d'un coup | 17 dégâts, zone en croix, portée 1–3, vol de vie 25 %, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Seules les femelles moustiques prennent du sang, dont elles ont besoin pour produire leurs œufs ; mâles et femelles se nourrissent de nectar (Wikipédia *Moustique*).
  - Les femelles de *Culex pipiens* entrent en diapause à l'automne, déclenchée par les jours courts et le froid : elles cessent de piquer, se nourrissent de sucre, font des réserves de graisse et hivernent à l'abri (Wikipédia *Culex pipiens* ; Denlinger et Armbruster, *Annual Review of Entomology*, 2014). C'est le cœur de la vérité cachée.
  - Les larves de moustique vivent en eau calme (Wikipédia *Moustique*) : les Marais.
  - Les mâles forment des essaims nuptiaux au crépuscule et trouvent les femelles au son de leurs battements d'ailes (Wikipédia *Moustique*) : la danse du soir et la « note ».
  - Les vraies mouches (diptères) ont une seule paire d'ailes ; la paire arrière est réduite en haltères (Wikipédia *Haltère (entomologie)*).
- **Point DA pour l'équipe (revue F8) :** la trompe est une pièce buccale : proposition, elle devient une rapière-aiguille séparée, comme l'épée de Pelagotom.
- **Nom :** *Sanguitom*, du latin *sanguis* (sang). Variantes : *Culextom*, *Anophetom*.
- **Faction :** les Marais (larves en eau calme). Variante : les Hors-Saison (avec les autres insectes VENT).
- **Pistes de synergie (phase 3) :** vol de vie + marques ; *Vie empruntée* avec les frappeurs rapides (Jabatom, Aerotom). Idée de lien : Sanguitom et Lustratom, « le même étang ».
- **Idées de fragments (phase 5) :**
  - Entrée du Tome (C3) : « À l'automne, elle dormait, et ne buvait à personne. Il n'y a pas eu d'automne depuis longtemps. »
  - Texte de carte (C2) : « Juste une gorgée. Juste une de plus. »
- **Questions ouvertes :** la règle du vol de vie (nouvelle dans les données) ; la faction ; le nom ; les limites du gore pour la lueur rubis.
