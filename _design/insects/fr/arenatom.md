# Arenatom
_TERRE · Physique · Les Profonds · Automne · Espèce réelle : scorpion à queue épaisse (*Androctonus*), un scorpion du désert d'Afrique du Nord · Modèle : À GUIDER · **Espèce changée le 2026-11-10 (équipe : Hamza)**_
<!-- model: guide -->

> **Verbe :** attend en garde, pique qui le frappe, et affaiblit.
> **Pitch :** le duelliste patient du sable : celui qui frappe en second, et ne pique que s'il le faut.

## Histoire
- **Personnalité (3 mots) :** patient, courtois, exact.
- **Qui est-il :** un calme scorpion du désert, aux pinces lourdes et à la grosse queue enroulée. Arenatom ne porte jamais
  le premier coup. Il plante ses pieds, lève ses deux pinces, laisse venir le challenger et répond une fois. Le dard vient en dernier,
  et seulement si le duel l'exige. Dans les arènes du Tournoi de l'ancienne cité de la vallée, il était champion de l'anneau de sable,
  et il salue toujours avant et après, pinces croisées, comme le veulent les vieilles règles. Il a tout son temps, et ce n'est pas rassurant.
- **Motivation :** répondre à chaque défi avec loyauté et le finir proprement. **Peur :** un duel qui ne commence jamais ; un ring sans plus personne à saluer.
- **Relations :**
  - **Lignotom :** son vieux rival et ami des Tournois, le seul qui l'ait jamais battu (en le jetant hors du ring).
  - **Geotom et Tectotom :** la ligne des Profonds. Arenatom est la contre-attaque derrière eux.
  - **Le BAM scorpion du Désert :** un ancêtre de sa lignée, qui attend toujours un duel sous une pierre.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Les anneaux de sable du Désert étaient les arènes du Tournoi de la cité de la vallée. Après l'Invité, il n'y eut plus de Tournois ni personne à affronter,
mais les scorpions continuèrent d'attendre sous leurs pierres, génération après génération : leur espèce peut passer une année entière sans manger.
Le BAM vient de la plus ancienne lignée d'entre eux. Il a attendu si longtemps qu'il a oublié ce qu'il attendait, et il pique quiconque s'approche.
Arenatom est celui qui se souvient des règles. Sous la lune, ils brillent encore tous.

**Si l'Année tourne :** en saison, le duel devient une danse : les scorpions se courtisent en se tenant par les pinces et en marchant ensemble. Le dernier combat finit en danse.

## Brief de modélisation (pour l'équipe artistique)
Modèle = À GUIDER (DA v0.3). **En jeu depuis le 2026-11-22 :** un nouveau modèle de scorpion (corps agrandi de 12 %, pinces articulées qui se ferment vraiment, queue en pièce séparée, arme « pinces »), avec une illustration et une animation de fiche refaites. Ses vues ne sont pas encore dans `nadir/tripo_export/arenatom/` (qui garde la larve de fourmilion) : la fiche reste À GUIDER jusqu'à leur arrivée. **Espèce changée par l'équipe (Hamza, 2026-11-10) :** Arenatom devait être un scorpion dès le départ, « le roi des contres et du poison ».
Le modèle actuel (la larve de fourmilion de `nadir/tripo_export/arenatom/`) passe à **Termitom**, avec ou sans modifications.

| Champ | Proposition |
|---|---|
| Promesse émotionnelle | Un duelliste fier et calme ; un défi poli, avec un dard à la fin |
| Silhouette | Stance basse et large ; lourdes pinces levées en garde devant la poitrine ; une queue épaisse et segmentée qui s'enroule au-dessus du dos et finit par un dard rond. Lisible en ombre pleine : deux pinces levées et une queue en crochet |
| 3 marqueurs d'espèce | Les pinces (les pédipalpes) en guise de mains ; la grosse queue segmentée avec sa vésicule à venin et son dard ; une petite paire d'organes en peigne (peignes) sous les hanches |
| Organe ou objet emblématique | La queue et son dard (organe, pas d'arme séparée) |
| Geste de personnalité | Au repos : en garde, pinces levées, la queue qui se balance lentement. Petit geste : croise les pinces et salue l'adversaire avant et après un combat |
| Palette | Dominante ocre sable ; secondaire brun sombre (bout des pinces, derniers anneaux de la queue) ; accent lueur bleu-vert douce sur le dard (la fluorescence des vrais scorpions) |
| Modèle approuvé le plus proche | **Tectotom** pour les membres avant lourds, la stance basse et le fini terre ; **Pyrotom** pour l'arrière segmenté et l'échelle |

**Verrou d'anatomie**
| Champ | Base |
|---|---|
| Type de corps | Bipède |
| Bras / jambes | 2 / 2 (les bras finissent en pinces) |
| Antennes | 0 : les scorpions n'en ont pas (des yeux sur le dessus de la tête à la place) |
| Ailes | 0 |
| Abdomen | Arrière : la queue (métasome), enroulée au-dessus du dos, dard au bout |
| Arme ou outil (séparé) | Aucun : la queue est l'arme |
| Interdits spécifiques | Ni chélicères ni bouche ; pas de pattes de marche en plus ; les pinces doivent se lire comme ses propres mains, pas comme des gants ; le dard ne doit pas goutter |

**Vues à livrer** (comme dans `nadir/tripo_export/`) : face (avant), dos (dos), gauche (gauche), droite (droite). Pas d'outil séparé.

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtements ni de pseudo-vêtements ; symétrie gauche/droite parfaite ; ailes simples.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Pincer Snap / Coup de pince *(nom proposé)* | Niv. 1 | La réponse à un défi, brève et nette | 17 dégâts, au contact, marque les cases touchées |
| 1 | Guard Strike / Frappe en garde | Niv. 1 | Lève ses deux pinces et plante ses pieds : qui le frappe maintenant rencontre le dard | 13 dégâts, au contact, se replie, soi : Urticant 1, marque les cases touchées |
| 2 | Sand Sting / Dard sablonneux | Niv. 10 · recharge 1 | Le dard, enfin, pour qui tente de partir | 20 dégâts, ligne de 2, portée 1, puis 13 aux cases suivantes, Affaibli 1, marque les cases touchées |
| 3 | Sandstorm / Tempête de sable | Niv. 20 · recharge 2 | La queue fouette et le sable se lève | 17 dégâts, zone 3×3, portée 1–3, Affaibli 2, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Changement d'espèce (2026-11-10) :** l'équipe (Hamza) dit qu'Arenatom devait être un scorpion ; la fiche du fourmilion est dans `_snapshots/2026-11-10-pre-013/`. Le modèle de larve de fourmilion passe à Termitom. Gardé de la fiche du fourmilion : le duelliste, les anneaux du Tournoi, « celui qui frappe en second », la rivalité avec Lignotom. Abandonné : les ailes évoluées (plus d'exception prévue).
- **Faits de biologie utilisés (avec source) :**
  - Les *Androctonus* (scorpions à queue épaisse) vivent dans les déserts d'Afrique du Nord et du Moyen-Orient ; *A. mauritanicus* est endémique du Maroc (Wikipédia *Androctonus*).
  - Les scorpions brillent en bleu-vert sous les ultraviolets, clair de lune compris, grâce à des composés de leur cuticule (Wikipédia *Scorpion*).
  - Les scorpions dosent leur venin : beaucoup utilisent d'abord les pinces et ne piquent que si nécessaire, car le venin coûte cher à produire (Wikipédia *Scorpion*). Accroche : « frappe en second, et ne pique que s'il le faut ».
  - La parade nuptiale est une danse : le mâle tient les pinces de la femelle et ils marchent ensemble (*promenade à deux*) (Wikipédia *Scorpion*). Accroche : la ligne « Si l'Année tourne ».
  - Les scorpions peuvent ralentir leur métabolisme et survivre jusqu'à un an sans manger (Wikipédia *Scorpion*). Accroche : la vérité cachée.
  - Les peignes sont des organes sensoriels sous le corps (Wikipédia *Scorpion*). Les scorpions sont des arachnides (8 pattes, pas d'antennes), pas des insectes.
- **Points DA pour l'équipe (revue F9) :** pas d'antennes (les scorpions n'en ont pas) ; les 6 pattes de marche sont supprimées (stylisation, comme le fourmilion avant) ; la queue tient lieu d'« abdomen » arrière.
- **Pistes de synergie (Phase 3) :** Garde + contres + poison ; avec les poussées de Tectotom et les fils de Filatom (l'ennemi est entraîné à portée).
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C3) : « Salue avant un duel. Salue après. Il n'y a plus personne à saluer depuis très longtemps. »
  - Texte d'ambiance de carte (C2) : « Il attendra. Il attend toujours. »
- **Questions ouvertes :** le nouveau kit (refonte de l'équipe) ; le BAM scorpion du Désert relève de la Phase 5.
