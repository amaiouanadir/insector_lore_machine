# Geotom → Geotomex

_TERRE · Tank · Les Profonds · Automne · Espèce réelle : byrrhe, ou coléoptère-pilule (Byrrhidae, p. ex. *Byrrhus pilula*) · Modèle : FAIT (nadir/tripo_export/geotom/)_
<!-- model: done -->

> **Verbe :** tient la ligne et la repousse.
> **Pitch :** le mur vivant des Profonds : on le contourne, on ne le traverse jamais.

## Histoire
- **Personnalité (3 mots) :** placide, têtu, timide.
- **Qui est-il (≤80 mots) :** un coléoptère rond et tranquille, dans une carapace brun roche qui lui couvre le dos et la tête comme un capuchon. Au premier bruit fort,
  il se replie, et ses poings de pierre sont le meilleur abri quand la bagarre commence. Des taches couleur rouille parsèment ses plaques, et il ne les frotte jamais.
  Chez les Profonds, on dit : « On contourne un Geotom, on ne le traverse pas. » Pour Geotom, c'est le plus beau compliment qu'on lui ait fait.
  Il parle peu, bouge encore moins, et personne ne l'a jamais délogé d'une porte.
- **Motivation :** être la porte que personne ne passe, pour que les autres creusent en paix. **Peur :** rester le dernier debout dans une salle vide.
- **Relations :**
  - **Termitom :** il construit les murs, Geotom est le mur qui marche. Une longue amitié de travail, sans paroles.
  - **Lignotom :** l'autre gardien des Profonds. Lignotom protège, Geotom bouche la brèche.
  - **Les Invités :** quand un Invité passe, Geotom se replie comme une graine et ne bouge plus. Tout le monde le croit timide.

## Vérité cachée (secret : jamais montrée directement aux joueurs)
Quand le premier Invité fut porté dans la cité de la vallée, une famille de coléoptères-pilules se replia sur elle-même. Elle y resta
trois étés, jusqu'à ce que les nurseries soient vides. Elle a survécu en ressemblant à des graines. Chaque Geotom a hérité depuis
du réflexe et de la honte. Aucun ne sait pourquoi il se replie quand une odeur sucrée approche. Celui qui fait le mort
n'a jamais eu à regarder ce qu'il évitait de voir.

## Évolution : Geotomex (niveau 20)
- **Ce que cela signifie dans l'histoire :**
  - *Sous le Long Été :* une mue précipitée épaissit trop la carapace pour qu'elle s'ouvre. Geotomex est à l'abri, mais ne peut plus se déplier pour personne.
  - *Après le Tournant :* une armure qu'on peut retirer. Geotomex s'ouvre pour accueillir le premier automne.
- **Changement visuel** (à partir du modèle de base approuvé) :
  - Majeur : les plaques superposées du dos montent en une carapace étagée plus haute, avec une crête le long de l'échine, un vrai rempart sur le dos.
  - Secondaires : épaules plus larges et poings de pierre plus gros ; bandes de mousse et d'argile le long des bords de plaques (la mousse ne pousse que là où la carapace s'ouvre enfin).
- **Changement de kit :** Compétence 3 *Séisme* : il se replie, laisse tomber tout son poids, et le sol répond.

## Modèle (approuvé : nadir/tripo_export/geotom/)
**À refaire (Hamza, 2026-11-10, revue E4) :** l'équipe n'est pas convaincue par ce modèle et va le refaire. Cette section reste valable jusqu'à ce que de nouvelles vues soient dans `nadir/tripo_export/geotom/`.

| Champ | Sur le modèle |
|---|---|
| Promesse émotionnelle | Gardien rassurant et patient ; un mur derrière lequel on veut rester |
| Silhouette | Un dôme large et trapu en forme d'œuf. La carapace va du front jusqu'au bas du dos ; la tête est portée basse sous le bord avant ; de lourds bras pendent de chaque côté, terminés par d'énormes poings ; jambes bien écartées |
| 3 marqueurs d'espèce | Carapace ovale bombée en plaques qui se recouvrent, sur le dos et la tête (la « graine » du coléoptère-pilule) ; petite tête rentrée dans le capuchon ; ventre pâle rayé, comme si l'animal pouvait tout replier |
| Organe ou objet emblématique | La carapace en plaques, et les deux gros poings de pierre à facettes (pas de bouclier séparé) |
| Geste de personnalité | Au repos : se balance doucement d'un côté à l'autre pour installer sa carapace. Petit geste : rentre la tête sous le bord au bruit fort, puis la relève |
| Palette | Dominante brun roche / cuivre (plaques tachetées) ; secondaire brun foncé aux articulations ; accent crème (ventre et visage) |
| Comment l'histoire l'explique | La carapace est l'aspect de « graine » du coléoptère-pilule, devenu armure ; les poings de pierre sont ce sur quoi il s'appuie pour être une porte. Les taches sont de vieux lichens qu'il ne frotte jamais. |

## Compétences (V8)
D'après les données du jeu (`balance/insectors_v1.json`, V8, 2026-11-15) : jusqu'à quatre compétences, **sans coût en mana, sans passif** (les passifs sont devenus des orbes). Compétences 0 et 1 dès le niveau 1, compétence 2 au niveau 10, compétence 3 au niveau 20 (forme évoluée) ; les compétences 2 et 3 ont ensuite 1 tour de recharge. La compétence 0 est le coup élémentaire simple. Toute compétence qui fait des dégâts marque les cases touchées de son élément. Les chiffres sont ceux du niveau 1, provisoires.

| # | Compétence (EN / FR) | Déblocage · recharge | Dans l'histoire | Mécanique (données) |
|---|---|---|---|---|
| 0 | Shell Bump / Choc de carapace **[proposed name]** | Niv. 1 | Un coup d'épaule | 20 dégâts, au contact, diagonales permises, marque la case |
| 1 | Telluric Push / Poussée tellurique | Niv. 1 | Il s'appuie et pousse, comme on avance un mur | 23 dégâts, au contact, en ligne droite, Poussée |
| 2 | Shield Strike / Coup de bouclier | Niv. 10 · recharge 1 | Il balance un poing de pierre comme un bouclier | 23 dégâts, au contact, diagonales permises, Garde |
| 3 | Quake / Séisme | Niv. 20 (évolué) · recharge 1 | Il se roule en boule et tombe : le sol résonne | 27 dégâts, zone 3×3, portée 0–1, +25 % contre Fragilisé |

<!-- internal -->
## Notes de conception (internes, non exportées)
- **Faits de biologie utilisés (avec source) :**
  - Les Byrrhidae rétractent pattes et antennes dans des rainures sous le corps et font le mort (thanatose), ressemblant à une graine ou une crotte de lapin.
    Sources : Wikipédia *Byrrhus pilula* ; Britannica « Byrrhoidea » (WebSearch).
  - La plupart se nourrissent de mousses, de lichens et d'algues ; on les trouve dans des lieux humides et frais (Wikipédia *Byrrhidae*).
  - **Écarté / non vérifié :** que les byrrhes « roulent » activement. Seul le repli en boule est vérifié. Le texte dit « se replie / se roule en boule », pas « roule ».
  - Les ailes des Byrrhidae ne sont pas vérifiées : la fiche met 0 aile (choix de production).
- **Modèle vs DA v0.3 (pour mémoire, modèle approuvé) :**
  - Le modèle évoque un cloporte ou un tatou (plaques de pangolin) plus qu'un coléoptère : le texte sur l'espèce porte l'explication.
  - Aucune antenne visible sur les 4 vues (le marqueur « antennes courtes en massue » de l'ancien brouillon est absent).
  - Les poings de pierre et les plaques peuvent se lire comme une armure portée ; l'histoire les présente comme le corps lui-même.
  - Tête en partie cachée sous le bord de la carapace ; petit visage crème sans bouche, deux grands yeux sombres : conforme à « pas de bouche ».
  - Jambes entièrement plaquées ; 2 bras, 2 jambes, symétrique : conforme.
- **Pistes de synergie (Phase 3) :** avec les murs de Termitom (une forteresse), les boucliers de Lignotom, les poussées de Tectotom qui amènent les ennemis à portée de Geotom.
- **Idées de fragments (Phase 5) :**
  - Entrée du Tome (N3) : « Se replie quand les visiteurs viennent. Personne ne demande ce qu'il cache. »
  - Texte d'ambiance de carte (N2) : « On le contourne. Tout le monde. » 
- **Questions ouvertes :** garder « Poussée » comme nom de la SA1 (Poussée tellurique) et du passif (les données le font) ? Le repos de Geotom devrait-il montrer le repli face aux Invités dans la Prairie, comme indice discret ? L'ancien concept art B5 (cloporte) est remplacé par le modèle.
