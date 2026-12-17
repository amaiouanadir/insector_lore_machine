# Pyrotom → Pyrotomex

_FEU · Physique · Les Attiseurs · Été · Espèce réelle : fourmi de feu rouge (*Solenopsis invicta*) · Modèle : FAIT (2026-11)_
<!-- model: done -->

> **Verbe :** charge et laisse le sol en flammes.
> **Pitch :** le fier Attiseur de première ligne, prêt à porter la Fournaise sur son dos.

## Histoire
- **Personnalité (3 mots) :** fier, loyal, infatigable.
- **Qui est-il (≤80 mots) :** le champion des Attiseurs. Pyrotom porte des braises vers le sud, jusqu'à la Fournaise, en longues colonnes lumineuses, et ne se plaint jamais.
  Il croit aux vieilles histoires : le froid était cruel, il prenait les faibles et les petits, et la Fournaise protège tout le monde contre lui.
  Demandez-lui pourquoi il se bat, il répondra sans hésiter : « Pour que plus personne n'ait jamais froid. »
- **Motivation :** garder le foyer allumé et protéger sa colonie. **Peur :** l'immobilité, et le froid dont il n'a fait qu'entendre parler.
- **Relations :**
  - **Cindertom :** un jeune Attiseur que Pyrotom surveille comme un grand frère.
  - **Jabatom :** le champion de ring de la Fournaise ; Pyrotom marche à ses côtés sur la route, garde ses braises bien fournies, et les deux échangent des coups amicaux.
  - **Givrotom et les Derniers du Givre :** Pyrotom les trouve « sombres » et ne sait pas pourquoi il a pitié d'eux.
  - **Les Scarabées de braise :** les porteurs avec qui il marche sur la route de la Fournaise.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
La colonie de Pyrotom fut la première à accepter le cadeau d'un Invité : un miel qui change les larves en soldats en une seule saison. Tous les Pyrotom vivants
ont été élevés pour la Fournaise et n'ont jamais connu d'hiver. La chaleur qu'il transporte garde l'hiver enfermé dans la glace et garde les Invités en vie.
Les vraies fourmis de feu survivent aux crues en s'accrochant les unes aux autres pour former des radeaux vivants ; la colonie de Pyrotom, elle, s'est liée en une route vivante de braises.

## Évolution : Pyrotomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue de plus, précipitée. Un soldat fait pour une guerre sans fin, plus fort et plus affamé.
  - *Après le Tournant :* les Attiseurs deviennent les gardiens du foyer de l'Année qui tourne. Pyrotomex veille sur un feu qu'on n'allume que quand il le faut.
- **Changement visuel :**
  - Majeur : les gantelets deviennent de vraies plaques d'avant-bras, avec des évents qui s'ouvrent dans l'effort.
  - Secondaires : un thorax renforcé et plus large ; une lueur de braise plus profonde le long des segments de l'abdomen.
- **Changement de kit :** Compétence 3 *Brasier* : il ouvre ses évents et libère la chaleur qu'il portait pour la Fournaise.

## Modèle (approuvé : nadir/tripo_export/pyrotom/)
Décrit d'après les notes d'intégration de l'équipe (commit af2702b4) ; **vérifié sur la vue de face** (2026-11-07) ; les vues de dos et de côté (ailes, outils tenus) ne sont pas encore vérifiées.

| Champ | Sur le modèle |
|---|---|
| Silhouette | Fourmi humanoïde, pose de base accroupie (d'après `pose.png`) |
| Marqueurs d'espèce | Antennes coudées à bouts rouges ; une taille de fourmi fine ; un abdomen segmenté et lumineux |
| Organe ou objet emblématique | **Gantelets de lave**, avec doigts (`fists`) ; pas d'arme séparée |
| Palette | Rouge et charbon avec un orange de lave lumineux : conforme au brief (rouge brique / charbon / ambre) |
| Effet signature | *Brasier* : des braises, puis des colonnes de feu sur la croix |
| Par rapport au brief | Conforme : les gantelets comme point focal, abdomen en 3 parties, pas d'arme |

Modèle vs DA v0.3 : vus de face, les gantelets de lave font partie de son corps (chitine fissurée de lave), pas des gants portés. Remplace l'ancienne fourmi à pinces.

La forme évoluée emprunte le modèle de base (`model_from` dans les données) ; pas encore de modèle évolué à part.

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Gauntlet Jab / Coup de gantelet (nom proposé) | Niv. 1 | Un coup court et brûlant | 20 dégâts, au contact, diagonales permises, marque la case |
| 1 | Blazing Strike / Frappe ardente | Niv. 1 | Le dard qui a donné son nom à la fourmi de feu : la douleur continue de brûler | 27 dégâts, au contact, diagonales permises, Brûlé 2 |
| 2 | Charge / Charge | Niv. 10 · recharge 1 | Il charge comme si toute la colonne de braises le suivait | 30 dégâts, portée 1–3, en ligne droite, charge d'1 case (collision sur soi) |
| 3 | Blaze / Brasier | Niv. 20 (évolué) · recharge 1 | Il ouvre ses évents et libère la chaleur de la Fournaise | 30 dégâts, zone en croix, portée 1–2, +25 % contre Brûlé |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les fourmis de feu s'accrochent les unes aux autres en radeaux flottants pendant les crues (Mlot, Tovey & Hu, *PNAS* 2011).
  - Leur dard injecte un venin alcaloïde (solénopsines) qui cause une douleur brûlante, d'où le nom.
  - Les ouvrières n'ont pas d'ailes.
- **Vérification du kit vs données V6 :** conforme (PV 117, MV 2). Les noms Frappe ardente, Charge, Brasier, Cendres sont ceux de l'équipe ; les anciennes propositions (Dard de feu, Colonne de braise, Brasier de l'Attiseur) sont abandonnées. L'ancienne fiche citait Cindertom : maintenant Cindertom.
- **Pistes de synergie (Phase 3) :**
  - Idée de « radeau » : bonus de dégâts au contact des alliés. **[PROPOSITION]**, absente du kit actuel.
  - Va avec les brûlures longues de Cindertom et les cartes de marques Feu ; partage la Brûlure avec Jabatom (qui y est immunisé).
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (N1) : « A porté des braises pendant trois cents jours. N'a rien demandé d'autre que davantage de braises. »
  - Texte de carte (N2) : « Pour que plus personne n'ait jamais froid. »
- **Questions ouvertes :** Pyrotom doit-il reconnaître le chant de Frimatom dans la région de Glace (moment d'histoire) ?
