# Termitom
_TERRE · Contrôleur (bâtisseur et cogneur hybride, proposition) · Les Profonds · Automne · Espèce réelle : termite champignonniste (*Macrotermes*) · Modèle : À GUIDER_
<!-- model: guide -->

> **Verbe :** bâtit des murs et y écrase l'ennemi.
> **Pitch :** l'architecte qui bâtit des termitières fraîches dans un monde qui a oublié le froid.

## Histoire
- **Personnalité (3 mots) :** soigneux, hospitalier, pointilleux.
- **Qui est-elle :** une bâtisseuse à la voix douce qui mesure deux fois et répare deux fois. Termitom élève de hautes termitières aérées où l'air circule toujours
  et où les pièces restent agréables, dans un pays où l'été ne finit jamais. On offre toujours aux visiteurs la pièce la plus fraîche. Elle ne peut pas passer devant une fissure
  sans la reboucher, et réparera discrètement ton chambranle pendant que tu parles. Elle préfère un mur terminé à une dispute terminée.
- **Motivation :** donner à chacun un foyer où l'air est frais. **Peur :** un mur sans plus personne derrière.
- **Relations :**
  - **Geotom :** le mur qui marche ; Termitom pose les murs derrière lesquels se tient Geotom.
  - **Tectotom :** le fouisseur qui passe sous les murs. Ils se disputent sans cesse sur le bon chemin, et comptent l'un sur l'autre.
  - **La Cité vide :** les anciens parents de Termitom ont dessiné ses salles fraîches, et Termitom reconnaît encore leurs plans.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
La lignée de Termitom a conçu les nurseries de la cité de la vallée : ventilées, égales, jamais trop chaudes ni trop froides. Ces pièces parfaites
sont la raison pour laquelle les Invités ont choisi cette cité en premier, et ils en copient les plans depuis. Termitom bâtit les meilleurs foyers du monde, et
le pire est à quel point un Invité y vivrait bien. Personne ne lui a dit que les murs étaient le but.

**Si l'Année tourne :** elle construit un foyer et y reste. Une termitière pour le premier vrai hiver, aux murs épais, chaude à l'intérieur.

## Brief de modélisation (pour l'équipe artistique)
Modèle = À GUIDER. **Décidé (Hamza, 2026-11-21, revue R2) :** Termitom reçoit **le modèle actuel d'Arenatom** (la larve de fourmilion de `nadir/tripo_export/arenatom/`), avec des retouches si besoin. **Fait en jeu le 2026-11-22 :** Termitom a son propre dossier (`builder_earth`) avec ce modèle ; ses vues propres ne sont pas encore dans `nadir/tripo_export/`.
La fiche le décrira comme FAIT quand ses vues seront dans `nadir/tripo_export/termitom/`. Ce que montre le modèle actuel, et ce qu'il faut adapter :

| Champ | Modèle actuel d'Arenatom | Pour Termitom |
|---|---|---|
| Silhouette | Petite tête et membres fins brun-orangé sous un énorme abdomen rond et crème, qui déborde derrière et sur les côtés ; posture large ; boucliers d'avant-bras en écailles de pierre tenus devant | À garder : un corps lourd et pâle se lit à la fois comme un ouvrier de termitière et comme un cogneur |
| Marqueurs d'espèce | Gros abdomen crème segmenté ; petite tête brun-orangé aux grands yeux ronds et deux longues antennes fines ; boucliers d'avant-bras en écailles de pierre | Antennes **droites et perlées** (termite) ; garder l'abdomen pâle segmenté |
| Organe emblématique | Les deux boucliers d'avant-bras en écailles de pierre (partie du corps) | Ils deviennent des **avant-bras de terre tassée** : ce avec quoi il bâtit et ce avec quoi il pousse. Plus de truelle |
| Palette | Brun-orangé / crème / gris pierre | Tête et membres roux, abdomen crème, accent argile |
| Ailes | Aucune | Aucune (pas de forme ailée) |

Toutes les formes suivent les règles de la DA : pas de bouche, de sourire ni de mandibules ; pas de vêtement ni de pseudo-vêtement ; symétrie gauche/droite parfaite.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, **kits finaux du 2026-11-21, données du 2026-11-22**) : quatre compétences, sans coût en mana, sans passif. Compétences 0 et 1 dès le niveau 1 ; compétence 2 au niveau 10 (recharge 1) ; compétence 3 au niveau 20 (recharge 2, 3 pour le contrôle dur). **Plus d'évolution** depuis le 2026-11-21 : l'insectom monte de niveau sans changer de forme, et la compétence 3 vient avec le niveau. Dégâts au niveau 1 ; les paliers « + » (niveaux 10, 20, 30) les augmentent. Un nom de compétence 0 marqué *(nom proposé)* est encore « Attaque de base » dans les données.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Earth Rap / Coup de terre *(nom proposé)* | Niv. 1 | Un coup d'avant-bras de terre tassée | 13 dégâts, au contact, marque les cases touchées |
| 1 | Raise a Mound / Dresser une termitière | Niv. 1 | Bâtit des murs où elle veut, sans dégâts | Zone de 1 cases, portée 1–3, dresse des murs |
| 2 | Rockfall / Éboulement | Niv. 10 · recharge 1 | La terre glisse et durcit | 17 dégâts, zone en croix, portée 1–3, dresse des murs, marque les cases touchées |
| 3 | Giant Mound / Termitière géante | Niv. 20 · recharge 2 | Une termitière entière s'élève d'un souffle | 17 dégâts, zone 3×3, portée 1–3, Fragilisé 1, dresse des murs, marque les cases touchées |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les termitières de *Macrotermes* sont ventilées : la chaleur du champignon monte dans une cheminée centrale et sort par de plus petits tunnels ; les ouvrières ouvrent ou bouchent les tunnels (Wikipédia *Macrotermes*).
  - Rôle principal du monticule : l'échange gazeux, piloté par les cycles de température quotidiens (revue PNAS 2015, via WebSearch « Mound-building termites »).
  - Ouvriers et soldats sont stériles ; les ouvriers se précipitent pour boucher les brèches avec de la terre pendant que les soldats gardent (termiteweb / « Mound-building termites » via WebSearch). La cécité des ouvriers est généralement affirmée, la vue des soldats est incertaine : la fiche ne s'appuie pas dessus.
  - Culture du champignon (*Termitomyces*) : notée mais pas utilisée dans les textes joueurs ; piste possible pour la Phase 5.
  - Les imagos volent à la saison des pluies (Wikipédia *Macrotermes*) : 0 aile est conservé ; une forme d'imago n'est **pas** proposée.
- **Pistes de synergie (Phase 3) :** zones de murs avec Geotom/Lignotom ; murs contre les poussées de Tectotom ; Galeries pour se repositionner.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (C2) : « Bâtit les pièces les plus fraîches des Profondeurs. Insiste pour que les invités prennent la meilleure. »
  - Texte d'ambiance de carte (C1) : « Un bon mur est une gentillesse. »
- **Questions ouvertes :** le fil « plans copiés par les Invités » : le partager avec les événements de la Cité vide ? L'ancien concept art T4 et l'ancien modèle du jeu sont remplacés par le nouveau modèle.
