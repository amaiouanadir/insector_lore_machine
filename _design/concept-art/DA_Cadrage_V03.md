# Insector — Direction artistique des personnages

Version 0.3 • 26 octobre 2026 • Proposition de cadrage révisée, à valider par un prototype jouable.

Évolutions de la version 0.3 : cible Godot mobile/PC, désirabilité de collection et évolution visuelle de chaque créature au niveau 20. Cette révision précise trois choix structurants : **aucune mandibule visible dans la bouche**, **fusion entre fantasy animée et langage visuel proche de Hollow Knight**, et **absence totale de vêtements ou pseudo-vêtements (capes, chapeaux, capuches, robes, textiles)**. Le niveau 20 est la règle de référence de cette note. Les choix techniques supposent Godot 4.x ; version exacte, appareils minimums et objectif de fréquence restent à fixer.

**Nouvel amendement bloquant — Symmetry Lock + Wings Lite + Mouthless Faces :** modèles de chitine et personnages parfaitement symétriques gauche/droite ; seule une arme/un bouclier/un outil détachable peut occuper un seul côté ; ailes réduites au minimum pour UV/rig/animation ; aucune bouche ni sourire visible. Cette règle prime sur les anciennes propositions d’asymétrie de mue et sur toute expression faciale dessinée. Voir les trois protocoles dédiés plus loin.

**Amendement de production du 26 octobre 2026 — Anatomy Lock :** toute génération de personnage est soumise à une fiche anatomique approuvée et à un contrôle individuel bloquant avant les quatre vues Tripo/Meshy. Cette règle ne modifie pas le canon du lore ni l’esthétique propre à cette version.

## Décision proposée

**Contrainte transversale validée : aucun vêtement, cape, chapeau, capuche ni textile ; identité visuelle construite par la chitine biologique et des accessoires de gameplay rigides, compacts et séparés.**

Adopter une **fantasy entomologique chevaleresque en fusion entre fantasy animée et langage visuel inspiré de Hollow Knight**, avec un **cel-shading lisible**, des **silhouettes très fortes**, des **formes simplifiées mais expressives** et des **proportions semi-chibi héroïques**. Le cœur du roster utilise deux bras et deux jambes, une tête clairement insecte, une **carapace naturelle qui fait déjà office d'armure (aucun costume porté)** et un visage stylisé où **les mandibules ne sont jamais visibles dans la bouche**. Les créatures exceptionnelles gardent une morphologie non humanoïde lorsque celle-ci porte leur identité ou leur rôle narratif.

La promesse de collection devient un critère central : chaque forme de base doit déjà donner envie de la posséder, et son évolution au niveau 20 doit révéler une version accomplie du même personnage. La qualité finale se valide dans Godot, aussi bien en gros plan dans la collection que depuis la caméra tactique.

Le terme semi-chibi décrit ici une intention de proportions, pas une norme de rigging. Point de départ : environ 4 à 4,5 têtes de hauteur, antennes exclues. Ne pas descendre systématiquement à 2–3 têtes : les bras très courts, les grosses têtes et les jambes minuscules compliquent les poses d’armes et la transposition de mouvements humains. La compatibilité réelle doit être testée.

**Phrase de DA : « Des champions insectes attachants, mélancoliques et nobles, à mi-chemin entre fantasy animée et poésie visuelle de Hollow Knight, dont les carapaces racontent les saisons d’un monde qui a oublié de changer. »**

## 1. Ce que le lore impose

Le PDF fourni contient une proposition de lore en six pages, malgré son nom de référence de progression. Il ne fournit pas une fiche visuelle exhaustive de chaque unité. Les propositions ci-dessous ne constituent donc pas une validation du roster entier.

Le Long Été offre une surface séduisante, mais cache une stagnation destructrice. Les Guests sont accueillants et les Stokers pensent protéger le monde. Le Chorus inspire la compassion. La DA doit permettre cette double lecture : chaleureuse au premier contact, mélancolique à la découverte du récit.

- Garder des couleurs vivantes mais contrôlées, des matières naturelles et des **regards expressifs sans bouche visible**. La surface doit rester séduisante, avec une mélancolie discrète rappelant Hollow Knight, sans sombrer dans une noirceur générale qui annoncerait le secret immédiatement.
- Exprimer la maturité par les attitudes, l’usure, les responsabilités et les gestes retenus ; pas par le réalisme anatomique ou une accumulation de pointes. La stylisation doit rester élégante, lisible et légèrement onirique.
- Conserver les Guests comme larves douces, rondes et rassurantes. Les transformer en guerriers bipèdes détruirait leur fonction narrative.
- Donner au Chorus une grâce fatiguée : ailes sobres, posture légèrement affaissée, respiration visible. Aucun besoin de le rendre monstrueux.
- Traduire les mues précipitées par une tension de posture, un rythme hésitant, des matériaux naturellement usés **en miroir bilatéral** et une lumière retenue ; **aucune asymétrie de plaques, de cicatrices, de proportions ou d’appendices**. Ce sont des propositions visuelles, pas des faits ajoutés au canon.
- La Reine est un titre accessible à tout insecte : prévoir un insigne amovible de fonction, et non une anatomie royale ou féminine obligatoire.

Les factions et les éléments sont deux axes distincts. L’élément porte la matière, le rythme et les effets ; la faction porte les outils, coutumes et signes d’appartenance. Ne pas transformer les quatre factions du texte en sept peuples monochromes.

### Inflexion stylistique : fantasy animée + Hollow Knight

La référence à Hollow Knight doit être comprise comme une **orientation de langage visuel** : silhouettes simples et mémorables, visages très lisibles, mélancolie poétique, élégance des courbes, importance du vide dans la composition et forte lecture en contre-jour. Il ne s’agit pas de copier ses personnages, mais d’en reprendre la clarté graphique et la sensibilité.

La part "fantasy animée" conserve le dynamisme héroïque, les poses de combat, la désirabilité collection et la richesse des rôles. La part "Hollow Knight" apporte davantage de retenue, de grâce et de mystère. Le point d’équilibre recherché est : **des personnages plus graphiques, plus épurés et plus émotionnels qu’un anime fantasy standard, tout en restant compatibles avec une production 3D stylisée sous Godot.**

## 2. Comparaison des familles stylistiques

| Option | Atout | Coût ou faiblesse | Position proposée |
|---|---|---|---|
| Chibi très compact, 2–3 têtes | Lisibilité et attachement immédiats | Ton enfantin possible ; amplitude corporelle réduite ; armes difficiles à tenir | Réserver aux très petites unités ou PNJ |
| Semi-chibi héroïque, 4–4,5 têtes | Bon compromis silhouette, expression et gestuelle | Ajustements de retargeting nécessaires | Base du roster |
| Hybride fantasy animée / Hollow Knight | Silhouettes très lisibles, émotion claire, poésie visuelle et forte identité | Demande de la retenue dans le détail ; risque d’être trop plat si mal éclairé | Orientation esthétique du roster |
| Anime élancé, 6–7 têtes | Gestuelle humaine et élégance | Membres fins moins lisibles à distance ; identité insecte à défendre | Exception pour quelques figures nobles |
| Insecte anatomique, 6–8 pattes | Identité biologique forte | Bibliothèque de mouvements moins réutilisable ; animation spécifique | Créatures et boss choisis |

Cette comparaison est une appréciation de conception, pas un benchmark mesuré des générateurs.

## 3. Grammaire visuelle commune

### Anatomie et silhouette

Conserver trois marqueurs immédiatement reconnaissables de l’espèce : par exemple antennes coudées, forme de tête spécifique et abdomen segmenté pour une fourmi. **Aucune bouche visible, aucune mandibule externe ou interne, aucun croc et aucun sourire : la chitine faciale est continue, et le regard porte l’émotion.** Un visage humain sous un casque à antennes affaiblirait la marque Insector.

Chaque unité combine : une masse principale, une posture et un attribut de métier. Un tank doit être lisible par son volume même sans bouclier ; un lanceur de sorts par son geste même sans VFX. Varier largeur du thorax, volume des avant-bras, longueur des jambes et port de tête dans une plage compatible avec les rigs partagés.

Sur les bipèdes, ne pas ajouter automatiquement une seconde paire de bras pour rappeler les six pattes : cela retire une grande partie du bénéfice de l’humanoïde. L’adaptation à quatre membres est une convention artistique à assumer explicitement.

### Anatomy Lock — verrouillage anatomique avant tout concept art (obligatoire)

**Règle de priorité : la fiche anatomique approuvée prime sur le style v0.3/v0.4, les exemples visuels, les accessoires, les VFX et les interprétations du générateur.** Le lore fixe l'espèce et son rôle lorsqu'il les décrit ; les nombres de membres ci-dessous sont des **choix de production** pour les designs bipèdes, et non une affirmation biologique générale sur les insectes. Toute exception morphologique (Guests, boss, créature hexapode, etc.) doit être **autorisée explicitement dans la fiche individuelle AVANT toute image**. Une génération IA ne peut pas décider d'ajouter des pattes pour équilibrer une silhouette.

**Contrat par défaut d'un Insector bipède** : **exactement deux bras manipulateurs et exactement deux jambes locomotrices** (quatre membres au total), chacun attaché à son emplacement anatomique cohérent ; pas de paire de pattes supplémentaire au thorax ni sous l'abdomen. La forme des mains et des pieds peut rappeler l'insecte sans changer leur nombre. L'abdomen est un volume biologique **situé derrière le thorax**, distinct des jambes ; il n'a ni appui au sol ni membre de soutien, sauf exception décidée par la DA. Les ailes, antennes, cornes et armes sont comptées et contrôlées **séparément** : elles ne peuvent pas devenir des bras ou des jambes cachés.

**Fiche anatomique préalable — à remplir et valider pour chaque forme de base et chaque évolution :**

| Champ verrouillé | Valeur à consigner AVANT génération |
|---|---|
| Identité | Nom, espèce, élément, forme de base ou évolution, référence conceptuelle validée |
| Type de morphologie | Bipède standard / quadrupède / hexapode / autre **avec dérogation explicite** |
| Membres | Nombre exact de bras, de jambes et de points d'attache ; nombre d'appuis au sol |
| Tête et visage | Forme naturelle et **symétrique** de tête, yeux en miroir, **aucune bouche visible, aucun sourire, aucune mandibule** |
| Antennes | Nombre, racines et géométries **miroir 1:1** ; longueur, épaisseur, coude et orientation cohérents dans les quatre vues |
| Ailes | Nombre et racines fixés par espèce ; **ailes biologiques simples en miroir**, UV simples, une charnière/os par aile par défaut |
| Abdomen et autres organes | Volume, position **postérieure**, segmentation ; aucune paire de pattes ajoutée pour le soutenir |
| Accessoires et rig | Éventuelle arme/outil séparé ; articulations nécessaires ; aucun vêtement ni simulation de tissu |
| Interdits spécifiques | Toute asymétrie permanente gauche/droite, membres supplémentaires, pseudo-pattes, bouche/sourire, ailes complexes, mutation entre vues |

**Exemple bloquant : Termitom (forme de base Terre, constructeur bipède).** Fiche de travail à respecter tant qu'une autre morphologie n'est pas explicitement approuvée : **2 bras, 2 jambes, 2 antennes simples, 1 abdomen pâle segmenté à l'arrière, 0 patte supplémentaire sous l'abdomen, 0 aile sur la forme de base**, tête de termite rousse/ocre, chitine naturelle et éventuel outil rigide séparé. Un modèle avec deux bras et quatre jambes est **NON CONFORME**, même s'il paraît plus stable ou plus majestueux. Pour Termitomex, les nombres sont également verrouillés par sa propre fiche : une évolution visuelle n'autorise pas spontanément une nouvelle paire de pattes.

**Prompt anatomique positif obligatoire** : indiquer en termes affirmatifs le type de corps, le nombre exact de bras et de jambes, leurs attaches, le nombre et la forme des antennes, la présence/absence d'ailes et la position de l'abdomen. Ajouter seulement ensuite les exclusions : *no extra limbs, no extra rear legs, no quadruped hindquarters, no legs attached to the abdomen, no hidden duplicate arms or legs*. Les phrases négatives seules ne suffisent pas ; une image séduisante n'est **pas** une preuve de conformité.

**Inspection et verdict obligatoires AVANT livraison** : contrôler d’abord **la symétrie miroir 1:1 (face et dos), l’absence de bouche/sourire et les ailes minimalistes**, puis examiner chaque personnage **individuellement**, agrandir les appuis, les jonctions corps/membres et la zone arrière de l'abdomen ; compter visuellement bras, jambes, antennes, ailes et organes ; contrôler tête, bouche, costumes et chevauchements. Attribuer à chaque point **CONFORME / NON CONFORME / NON VÉRIFIABLE**. Une vue artistique masquant des membres est **NON VÉRIFIABLE** : demander une vue neutre complémentaire plutôt que d'en déduire qu'ils sont corrects. Tout **NON CONFORME ou NON VÉRIFIABLE bloque l'approbation** pour la modélisation. Corriger ou régénérer uniquement le personnage concerné, puis réinspecter.

**Planche multi-personnages** : concevoir et vérifier chaque Insector isolément en priorité ; réunir les cinq designs approuvés dans une planche commune plutôt que d'accepter sans contrôle les inventions d'un prompt collectif. Refaire la vérification **après assemblage**, car une nouvelle génération de groupe peut modifier leur anatomie.

**Porte d'entrée Tripo/Meshy** : les quatre PNG orthographiques séparés (AVANT, GAUCHE, DOS, DROITE) utilisent la **même fiche Anatomy Lock**, la même pose, les mêmes volumes et le même nombre de membres ; aucune patte nouvelle de profil ou à l'arrière, aucun membre disparu hormis une occlusion de projection explicable. Si les quatre vues ne peuvent pas être conciliées dans un volume 3D unique, **arrêter et corriger le turnaround** avant reconstruction. Vérifier de nouveau le mesh dans Blender avant rigging puis l'animation dans Godot. Le contrôle réduit le risque, mais **ne garantit pas** qu'un modèle génératif respectera toujours ces règles.

### Symmetry Lock — symétrie bilatérale absolue des personnages (obligatoire)

**Priorité de production : le corps biologique, sa forme, sa texture de référence et son armure de chitine sont STRICTEMENT symétriques par réflexion gauche/droite autour du plan sagittal médian.** Cette règle s'applique aux concepts, aux modèles 3D, aux deux formes d'évolution et à tous les Insectors, y compris les espèces à morphologie particulière. Le nombre de membres dépend de la fiche Anatomy Lock, mais tous les éléments *pairs* sont géométriquement en miroir (bras, mains, jambes, pieds, yeux, antennes, ailes, carapaces latérales, articulations). Les parties *uniques et centrales* — tête, thorax, abdomen arrière, organes médians — doivent être centrées sur le même plan. Aucun appendice ou renfort asymétrique n'est ajouté pour l'équilibre ou le prestige.

- **Miroir structurel 1:1** : mêmes volumes, longueurs, sections, épaisseurs, points d'attache et détails des deux côtés. Pas de bras plus gros, d'épaule différente, de gantelet renforcé d'un seul côté, de jambe plus massive, d'oeil plus petit, de corne ou d'antenne d'une seule orientation, de motif gauche différent du droit.
- **Miroir des matériaux et du dessin** : plaques, couleurs, gravures, textures, motifs, fissures et écailles permanentes disposés par paires en miroir ; mêmes UV ou textures en miroir lorsque pertinent. Les ombres de rendu peuvent varier avec la lumière, sans modifier le matériau de référence.
- **Une seule exception admise** : **une arme, un bouclier ou un outil compact, séparé et amovible**, tenu dans une main ou attaché ponctuellement à un côté du corps. Le personnage dessous reste intégralement symétrique, même si sa pose d'action avec l'objet est asymétrique. L'accessoire n'autorise pas une main ou un bras structurellement différent. Les VFX transitoires n'altèrent pas la symétrie du modèle.
- **Pose ≠ géométrie** : les animations peuvent présenter gestes, regards dirigés et rotations asymétriques, mais le **modèle au repos** et sa **pose neutre A/T de référence** restent parfaitement symétriques. Les planches d'ambiance peuvent adopter une pose dynamique ; elles ne valent pas preuve de symétrie. La vue AVANT neutre est la référence de contrôle.
- **Mue et évolution** : même une mue précipitée ou une transformation spectaculaire conserve le miroir bilatéral de la géométrie permanente. Traduire le malaise du Long Été par une matière appauvrie mais en miroir, la posture, la lumière, le rythme de l'animation ou le récit, **jamais par une plaque, une fissure ou un membre structurellement différent d'un côté**.
- **Blender** : partir d'un demi-maillage reflété (modificateur Mirror ou équivalent), contrôler la position des pivots/armatures et l'égalité des poids correspondants ; appliquer/valider le miroir avant export GLB. Une image frontale seule n'atteste pas la symétrie du volume : inspecter aussi dessus, profil et dos.

**Échec bloquant** : tout écart gauche/droite sur le modèle biologique ou sa chitine, même esthétique, donne le verdict **NON CONFORME**. Si une zone est masquée, verdict **NON VÉRIFIABLE**. Ne pas accepter une planche collective simplement parce que les poses sont jolies : corriger le personnage concerné puis inspecter de nouveau.

### Wings Lite — ailes biologiques ultra-simplifiées, symétriques et faciles à rigger

**Par défaut : zéro aile pour une espèce sans ailes ; pour une espèce ailée, une silhouette d'aile simple par côté**, en miroir exact, avec une racine d'attache clairement visible. Lorsque l'espèce exige réellement deux paires, la fiche anatomique peut prévoir **deux ailes simples par côté**, jamais une aile isolée, une paire surnuméraire ou une forêt de membranes. Le nombre est verrouillé avant génération et identique dans toutes les vues.

- **Géométrie minimale** : chaque aile est une surface continue, propre et suffisamment épaisse si nécessaire pour la reconstruction ; contour lisse à peu de changements de direction, sans dentelles, ramifications, découpes décoratives, pointes très fines, plumes séparées, membranes multiples superposées ou silhouette imitant une cape. Les ailes gauche/droite sont des **copies en miroir** en taille, courbe, épaisseur, couleur, texture, nervures et position de racine.
- **Textures faciles** : idéalement **une teinte principale et quelques grandes nervures** lisibles, peintes dans l'albedo/texture et non créées comme micro-géométrie. Favoriser une texture UV simple, cohérente et miroir gauche/droite. Éviter transparence multicouche, dégradés complexes, textures à petits traits, détails filigranés et effets lumineux permanents. Tester une membrane opaque ou à découpe alpha simple selon le rendu Godot.
- **Animation économique** : **un os/pivot d'attache par aile** suffit par défaut pour déploiement, battement ou repli ; au plus **une articulation de pliage supplémentaire par aile** si testée et nécessaire. Animation gauche/droite à paramètres correspondants ; pas de simulation physique ni de déformation souple compliquée. Les ailes ne doivent pas heurter bras, abdomen ni sol lors des attaques et rotations.
- **Quatre vues** : racines et charnières à la même hauteur, même angle au repos, même emprise et même géométrie dans FACE / GAUCHE / DOS / DROITE. Les paires peuvent se masquer en vue de profil par projection naturelle ; elles ne doivent jamais changer de nombre, se fusionner arbitrairement ou devenir une cape.
- **Plan de secours** : si Tripo ou Meshy simplifie mal les ailes, reconstruire **une aile** proprement dans Blender, la dupliquer en miroir, placer les pivots et rigger séparément. Préserver la symétrie aussi après UV, texture, skinning et export Godot.

### Mouthless Faces — aucun sourire, aucune bouche visible

**Règle absolue, dans toutes les variantes v0.3/v0.4 et toutes les vues : aucun trait de bouche, aucune ouverture buccale, aucun sourire, aucune commissure, aucune dent, aucun croc et aucune mandibule faciale visible.** Ne pas dessiner une petite ligne de bouche « discrète » ; ne pas ajouter un sourire pour rendre un soigneur ou un Guest sympathique ; ne pas remplacer la bouche par des fentes ressemblant à une mâchoire. La face de chitine est **fermée et continue** dans la zone buccale.

L'expression et la mélancolie proviennent **uniquement des yeux**, de l'inclinaison de la tête, de la posture générale, des antennes et du rythme d'animation. Les yeux et leurs montures anatomiques sont symétriques sur le modèle neutre ; le regard peut se déplacer pendant l'animation. Les concepts, évolutions, portraits gacha et turnarounds doivent tous respecter cette absence de bouche visible. L'émotion douce n'exige **aucun sourire**.

### Porte de validation — Mirror + Wings + Mouthless

| Contrôle bloquant | Verdict **CONFORME** uniquement si… |
|---|---|
| Symétrie de la forme | Face, thorax, abdomen central, carapace, membres, antennes, ailes et motifs permanents sont en miroir 1:1 ; pas d'équipement biologique unilatéral |
| Accessoire autorisé | Une arme, un bouclier ou un outil **séparé/amovible** peut être d'un seul côté ; le corps sous-jacent reste symétrique |
| Visage | **Aucune bouche ni sourire**, aucune ouverture, mandibule, dent ou trait buccal sur face/profil/dos |
| Ailes | Nombre fixé, paires en miroir ; surface simple et peu de nervures ; texture et articulation économiques ; aucune cape d'ailes |
| Antennes | Paire identique en miroir, racines stables, volume simple, même orientation dans les quatre vues |
| Four-view | Quatre vues orthographiques de **la même géométrie** ; vérifier symétrie de face et de dos, épaisseurs et racines sur les profils |
| Mesh/rig Godot | Pivots et rig en miroir, aucune pièce vestimentaire, objets séparés et ailes animables sans simulation textile/physique |

**Processus** : fiche Anatomy Lock + Symmetry Lock → concept isolé → inspection pleine face **et de dos** → verdict CONFORME/NON CONFORME/NON VÉRIFIABLE → quatre vues → contrôle du maillage et des UV dans Blender → rig → import et test Godot. Un écart suffit à bloquer la suite. Ce protocole améliore le contrôle mais ne garantit pas que l'IA produira toujours directement un modèle exact.

### Règle de production prioritaire — Organic Chitin First (obligatoire)

**Un Insector n'est pas un humanoïde habillé en insecte. Son corps, sa tête, sa chitine et ses organes naturels constituent déjà sa silhouette, sa protection et son identité de fantasy héroïque.**

**Interdictions absolues dans les concept arts, les modèles 3D et les prompts** : vêtements et costumes de toute sorte, cape, manteau, robe, tunique, jupe, chapeau, casque porté sur la tête, capuche, écharpe, foulard, tissu flottant, voile textile, plumes décoratives imitant une cape, ruban ou traîne, tabard, jupe d'armure et vêtement simulé. Aucun textile, aucune doublure, aucune pseudo-cape en morceaux de cuir ou de carapace ; **ne jamais remplacer un vêtement interdit par une forme rigide qui conserve exactement son apparence**.

**À la place** : tête et thorax dessinés directement dans l'exosquelette ; plaques de chitine intégrées, articulations naturelles, abdomen clairement situé à l'arrière, antennes, cornes, organes élémentaires et ailes biologiques uniquement si l'espèce en possède. Les signes chevaleresques se traduisent par la forme de la chitine, le port du corps, les motifs naturels, la couleur et éventuellement **une arme ou un outil compact et séparé** (bouclier, bâton, lance courte, gantelets organiques) : pas par une tenue.

**Ailes ≠ cape** : des ailes sont autorisées seulement si biologiquement justifiées. Elles sont **simples, courtes si possible, symétriques en miroir, avec une membrane continue et quelques nervures peintes**, articulées à une racine par aile. **Jamais découpées en dentelles ou utilisées pour imiter un manteau, une robe ou une cape**. Les Insectors non ailés ne reçoivent pas de fausses ailes décoratives.

**Rigging et optimisation** : pas de cloth simulation, pas de chaîne d'os pour vêtement, pas de collision vêtement-corps à corriger. Prévoir uniquement le squelette corporel, avec quelques os dédiés si besoin pour l'abdomen, les antennes et les véritables ailes. Les armes/objets rigides demeurent détachables et faciles à animer. Le modèle doit rester lisible sans accessoires et viser l'objectif de performance Godot défini plus loin.

**Contrôle bloquant** : refuser ou corriger immédiatement toute proposition de génération qui ajoute une cape, une capuche, un chapeau, une robe, un vêtement ou un pseudo-vêtement — même si le résultat est esthétiquement séduisant. Ce contrôle s'applique **à toute forme de base, évolution, boss, PNJ et concept art**, sans exception implicite. Une dérogation éventuelle requerrait une décision de DA écrite séparée.

**Rappel de reconstruction des antennes (applicable au verrouillage anatomique)** : définir avant le concept les deux racines, l'épaisseur, la courbe simple et le coude éventuel ; ne pas changer leurs points d'attache entre AVANT / GAUCHE / DOS / DROITE. Les antennes trop fines ou ambiguës seront simplifiées ou reconstruites séparément dans Blender.

### Matières et rendu

- Chitine **naturelle et intégrée au corps** en larges plaques ; articulations souples visibles ; bois, fibres, pierre, cire et métal **uniquement pour un petit outil ou une arme séparée**, jamais pour constituer un costume. Les volumes doivent rester simples, propres et bien séparés.
- Une couleur dominante, une secondaire, un accent élémentaire limité. Les valeurs claires/sombres doivent distinguer les masses en niveaux de gris.
- Deux ou trois niveaux d’ombre dans le shader, reflets simples, contours modérés si le rendu cible les permet. La lecture doit évoquer à la fois la clarté d’un anime stylisé et la sobriété graphique de Hollow Knight.
- Texture de base peu chargée et sans ombres directionnelles fortement peintes : le cel-shading final se décide dans le moteur, pas uniquement dans l’image de référence. Préférer des surfaces calmes, des détails localisés et une grande lisibilité des aplats.
- Garder des zones calmes pour que les pics de lumière et les attaques puissent ressortir.

### Armes

Les armes sont pertinentes quand elles rendent le rôle compréhensible et justifient une gestuelle. Elles ne sont pas obligatoires : un bombardier peut garder un appareil organique, et un lutteur peut s’appuyer sur ses gantelets, cornes, avant-bras renforcés ou masse corporelle.

Favoriser épée courte, lance, marteau, bouclier ou bâton compact comme **unique accessoire de combat fonctionnel si nécessaire**. Prévoir une arme principale par unité, générée ou modélisée séparément, avec un point de prise stable. **Pas de casque, coiffe, tabard, cape, chapeau ou décoration textile destinée à symboliser le métier ou la faction.** Éviter de générer l’arme soudée à la main. Réserver chaînes, fouets et armes articulées à des exceptions disposant d’un budget animation.

## 4. Les sept éléments

Exemples de conception : les équipements proposés ne modifient pas automatiquement les kits du jeu.

| Élément | Silhouette et matières | Palette indicative | Arme ou attribut possible | Signature VFX et mouvement |
|---|---|---|---|---|
| Feu | Thorax compact, plaques en chevrons, évents | Brique, charbon, ambre | Gantelets de fourmi ; marteau de foyer | Impulsion, compression, braises ; souffle bref au moment de l’impact |
| Glace | Verticales, facettes larges, volumes retenus | Bleu ardoise, ivoire, cyan pâle | Diapason-bâton de cigale | Immobilité puis rupture ; anneaux de givre et éclats peu nombreux |
| Vol | Formes effilées, **ailes biologiques simplifiées en paires miroir**, jambes dégagées | Sauge grisée, crème, cuivre | Lance courte de libellule | Trajectoire courbe, rémiges ou membranes, souffle qui révèle le déplacement |
| Plante | Plaques en feuilles épaisses, bourgeons simples | Vert profond, ocre, rose de graine | Bâton de pousse ou faucille compacte | Croissance, ramifications, pollen ; impulsions souples |
| Sol | Base large, carapace stratifiée, appuis lourds | Argile, sable, brun sombre | Masse ou bouclier d’écorce | Poussée, fissures lisibles, fragments et poussière courte |
| Foudre | Diagonales, cornes ou antennes conductrices | Indigo, laiton, jaune clair | Lance-paratonnerre ou poings conducteurs | Arrêts nets puis accélérations ; arcs anguleux |
| Eau | Réservoirs arrondis, surfaces lisses et opaques | Pétrole, turquoise, nacre | Vasque ou sceptre de source | Courbes continues, anneaux, gouttes en rubans |

Ne pas réduire Vol à de la magie du vent : le lore le rattache aussi aux migrations et à l’automne. De même, Eau ne doit pas être confondue avec la miellée des Guests : proposer à l’eau un langage clair et fluide, au miel une viscosité ambrée.

Pour distinguer Glace/Eau et Feu/Foudre, la forme et le rythme comptent autant que la couleur. Les marqueurs d’alliance/adversité doivent rester indépendants des palettes élémentaires.

## 5. Faisabilité documentée des outils

Recherche Exa : 15 résultats demandés sur trois axes ; cinq pages officielles principales approfondies. Consultation le 26 octobre 2026. Les résultats de recherche ne sont pas tous des preuves retenues.

**Meshy.** La documentation de l’application web décrit humanoïdes, quadrupèdes et Smart Rig Beta. Les humanoïdes ont deux bras et deux jambes. Elle recommande A/T-pose et membres séparés ; elle avertit que les proportions très éloignées de l’humain déforment moins bien. Smart Rig ne donne pas accès à la bibliothèque d’animations et exporte en GLB. Les queues et rigs personnalisés demandent un passage DCC. Les capacités web et API ne sont pas interchangeables : l’API rigging consultée conserve des restrictions humanoïdes plus fortes. [Application web](https://docs.meshy.ai/en/webapp/guides/3d-model/rigging) · [API](https://docs.meshy.ai/en/api/rigging)

**Tripo.** L’API documente bipèdes, quadrupèdes, hexapodes, octopodes, oiseaux, formes serpentines et aquatiques. La documentation recommande un contrôle de compatibilité avant rigging. Les listes de mouvements préréglés montrent davantage de diversité pour les bipèdes que pour les autres morphologies. Cela permet des exceptions insectoïdes, mais ne garantit pas une bibliothèque complète d’attaques pour chacune. [Rigging](https://developers.tripo3d.ai/en/docs/animations-rig) · [Retargeting](https://developers.tripo3d.ai/en/docs/animations-retarget)

**Higgsfield.** Motion Control dans le flux vidéo utilise une vidéo pour guider le mouvement d’une génération vidéo. Cela ne suffit pas à établir un export de squelette exploitable dans un jeu. Une page officielle distincte consacrée au plugin Blender annonce Character Animation avec rig et images clés éditables. C’est une piste à tester, pas la preuve qu’une vidéo Higgsfield quelconque se convertit automatiquement en animation propre sur notre rig. [Vidéo](https://higgsfield.ai/ai-video) · [Plugin Blender](https://higgsfield.ai/blog/higgsfield-blender-plugin)

Conclusion de production : le bipède est le choix initial le plus rationnel pour réutiliser des gestes humains et des animations. Un rig qui se crée automatiquement n’est pas encore une animation de combat convaincante. Nous n’avons pas effectué de test de génération, de rigging ou d’export dans cette étude.

## 6. Pipeline conseillé

1. **Avant toute image : créer et approuver la fiche Anatomy Lock de chaque forme.** Puis concevoir ensemble la forme de base et son évolution au niveau 20 : concept, proportions, palette, trois marqueurs invariants et transformation principale. Évaluer les deux formes **sans vêtements ni accessoires de costume**, sans VFX, en portrait de collection et en miniature depuis la caméra du jeu. Contrôler « Organic Chitin First » dès les premières silhouettes.
2. **Après inspection individuelle CONFORME du concept art, incluant symétrie, visage sans bouche et ailes simples**, produire **quatre images séparées** : face, profil gauche, dos et profil droit cohérents ; même pose neutre, hauteur et proportions, fond simple, lumière diffuse, **sans cape, chapeau, vêtement, fausses ailes décoratives, VFX ni ombre dramatique**. Une vue arrière doit exposer réellement l'abdomen et les éventuelles ailes biologiques, sans élément qui les cache. Corriger les divergences avant génération.
3. Générer le **corps biologique nu de vêtements** en A/T-pose, membres dégagés et chitine à découvert ; produire l'arme, le bouclier ou l'outil compact **séparément**. Pas de cape, robe, capuche, chapeau, tissu, équipement fusionné, aura, particules, grand socle ni transparence complexe dans les références de reconstruction.
4. Nettoyer la géométrie et les zones de déformation dans Blender ; terminer les opérations de remesh avant le rigging.
5. Auto-rigger **uniquement le corps symétrique** ; ajouter ou corriger les os de l'abdomen, des antennes et des **ailes biologiques réduites à une racine rigide par aile** si présentes. Vérifier les pivots gauche/droite en miroir. Vérifier que les plaques de chitine restent rigides ; aucune simulation de textile, aucune ossature de cape ou d'habit et aucun vêtement cachant les zones de déformation.
6. Réutiliser une bibliothèque de mouvements, adaptée au gabarit. Pour une vidéo Higgsfield : soit s'en servir comme référence d'animation manuelle, soit tester une extraction de mouvement dédiée puis corriger contacts, appuis, rotations et tenue d'arme. Privilégier caméra fixe, corps entier visible **sans vêtements ni pièces flottantes**, et absence de particules lors de cette extraction. Ajouter seulement les mouvements secondaires nécessaires aux appendices biologiques.
7. Exporter modèle, squelette et animations en GLB vers Godot ; reconstruire les matériaux toon dans Godot et synchroniser les VFX avec les animations. Garder une scène de personnage propre au jeu autour de la scène importée pour préserver les réglages lors des réimports.
8. Tester les deux formes sur appareil mobile cible avec plusieurs unités et effets simultanés, puis en présentation rapprochée dans la collection. Comparer également le rendu PC.

Un squelette de base partagé n’implique pas les mêmes animations pour tous : prévoir au moins des familles de mouvement pour lutteur, lancier et lanceur de sorts. Les ailes et l’abdomen restent des extensions, pas des données que la capture humaine fournira naturellement.

## 7. VFX et performances

Concevoir trois temps : anticipation identifiable, impact très bref, dissipation rapide. Les effets doivent rendre cible, direction et résultat compréhensibles ; la beauté seule ne suffit pas sur un échiquier.

Réserver l’effet le plus spectaculaire aux compétences majeures. Éviter les auras permanentes couvrant toute la silhouette, les ailes transparentes superposées et les nuages qui masquent les cases voisines. Rendre les ailes opaques ou découpées lorsque possible, puis tester le résultat en mouvement.

Hypothèse initiale de budget : environ 5 000–10 000 triangles pour une unité standard, avec un objectif proche de 5 000 si la silhouette le permet ; texture 1K comme point de départ ; peu de matériaux. Ce sont des budgets à mesurer, pas des limites universelles. Le nombre d’unités visibles, les ombres, la résolution, les effets transparents et le mobile cible peuvent peser davantage que quelques milliers de triangles supplémentaires. Les quads facilitent certaines retouches, mais le budget d’affichage se suit en triangles.

## 8. Validation avant déploiement au roster

**Porte de validation Anatomy Lock + Symmetry Lock + Wings Lite + Mouthless Faces — contrôle bloquant avant livraison et avant multivue :**

| Contrôle | Verdict requis |
|---|---|
| Membres | Nombre de bras et de jambes **exactement égal** à la fiche (Termitom : **2 bras et 2 jambes**) ; aucun appui supplémentaire |
| Connexions anatomiques | Membres reliés au bon segment ; attaches gauche/droite en miroir, abdomen central à l’arrière et sans fausses pattes de soutien |
| Organes d'espèce | Antennes, yeux et ailes **symétriques en miroir**, au nombre et aux ancrages verrouillés ; membranes simples |
| Tête et équipement | **Aucune bouche, aucun sourire ni mandibule** ; aucun vêtement, cape, chapeau, capuche, casque porté ou pseudo-costume |
| Faisabilité 3D | Silhouette et maillage **miroir**, ailes compactes faciles à UV/rigger, visage sans bouche, accessoires rigides détachables, rig plausible |
| Quatre vues | Face/dos **en miroir bilatéral**, profils cohérents ; quatre projections du **même volume 3D** et zéro mutation |

Statuts autorisés par contrôle : **CONFORME**, **NON CONFORME**, **NON VÉRIFIABLE**. **Une différence permanente entre la gauche et la droite, un sourire/bouche ou une aile inutilement complexe suffit au rejet.** **Seul un ensemble intégralement CONFORME permet la suite du pipeline.** En cas d'échec : isoler le personnage concerné, corriger ou régénérer, puis inspecter de nouveau. Ne jamais livrer comme « conforme à la DA » une image simplement belle dont l'anatomie ne peut pas être confirmée.

Construire trois pilotes contrastés :

| Pilote | Proposition | Risque testé |
|---|---|---|
| Pyrotom, fourmi de Feu | Champion aux gantelets, abdomen compact, impulsion de chaleur organique | Mains, épaules, abdomen et impact de mêlée |
| Frimatom, cigale de Glace | Chantre exilé, silhouette verticale, **ailes biologiques compactes, peu nervurées, exactement en miroir, sans effet de cape**, diapason compact séparé | Identité mélancolique, articulations simples des ailes, gestes de magie et effets glacés |
| Hydratom, fourmi à miel d'Eau | Gardien des sources **sans capuche ni habit**, abdomen-réservoir naturel opaque à l'arrière et vasque séparée | Gabarit rond, lecture Eau, collision de l'abdomen et soutien |

Pour chaque pilote, produire la forme de base et la forme évoluée au niveau 20 : repos, déplacement, attaque, réception de coup, compétence signature, animation de présentation et transition d'évolution. Jouer les animations avec et sans VFX, puis regarder les trois personnages côte à côte sur le plateau. **Aucune évolution ne doit ajouter de costume ou remplacer le développement biologique par une cape, un chapeau ou une tenue.**

Critères de décision : espèce/role/élément compréhensibles ; identité conservée sans couleur ; absence d’intersections gênantes ; appuis stables ; prise d’arme crédible ; ennemi et cases encore visibles au pic des effets ; coût de correction acceptable.

Comparer d’abord trois proportions sur un même Pyrotom : 3,5, 4,25 et 5 têtes, à palette et équipement constants. Garder la variante qui réussit simultanément le test de miniature, le test d’animation et le test de lecture "fantasy animée + Hollow Knight". Éviter de comparer trois personnages différents : on ne saurait plus si la préférence vient du style, de l’espèce ou de l’arme.

Après ce test, figer une fiche de DA commune, un rig de référence, une bibliothèque de matériaux Godot et un gabarit de fiche base/évolution. Étendre ensuite aux sept éléments, puis aux espèces et exceptions. Les boss, Guests et créatures très spécifiques auront leur propre filière quand le pipeline principal sera fiable.

## 9. Godot : rendre justice aux modèles sur mobile et PC

**Godot peut porter cette DA.** Son matériau standard propose des modes diffus et spéculaire Toon ; un shader spatial personnalisé peut affiner les paliers, les reflets et les accents. La réussite dépendra surtout des silhouettes, normales, textures, animations et de la direction de lumière. Un concept art réussi ou un beau rendu Blender ne garantit pas le même résultat en jeu.

Le choix artistique doit fonctionner sans effet avancé indispensable : la chitine, le visage et les couleurs doivent rester séduisants avec un éclairage simple. Le bloom peut enrichir un impact, mais ne doit pas être nécessaire pour reconnaître une créature ou son élément.

### Choisir le rendu à partir du mobile

| Cible | Proposition de départ | Condition de validation |
|---|---|---|
| Mobile récent | Renderer Mobile comme premier banc d’essai | Vérifier appareils réels, stabilité, chauffe et coût des effets |
| Mobile plus ancien / couverture large | Évaluer Compatibility dès le prototype | Adapter shaders, lumière et VFX à ses capacités ; ne pas supposer un rendu identique |
| PC | Même socle artistique, Mobile ou Forward+ selon les besoins mesurés | Ajouter qualité d’ombres, résolution et effets sans changer l’identité visuelle |

Le nom « Mobile » n’est pas une garantie de performance sur tous les téléphones. Godot documente des différences entre renderers et prévient qu’un changement peut demander des ajustements. Ne pas bâtir d’abord la DA sur Forward+ puis découvrir tardivement que les téléphones nécessitent une refonte.

### Recette de rendu proposée

- Commencer avec StandardMaterial3D en Toon pour établir un étalon dans Godot. Passer à un ShaderMaterial partagé seulement pour les besoins identifiés : deux ou trois plages de valeurs, reflets de chitine contrôlés, accent de bord discret.
- Régler ensemble lumière principale et lumière ambiante : une ambiance trop forte peut effacer la séparation des ombres toon. Tester sous une lumière neutre puis dans les quatre régions.
- Garder les textures d’albedo propres, avec détails peints localisés. Les réseaux de shaders Blender ne se transfèrent pas à l’identique via GLB : reconstruire le rendu final dans Godot.
- Traiter les contours comme une option mesurée. Une coque inversée implique un coût de géométrie/dessin supplémentaire et peut créer des problèmes aux jointures ; un contour en espace écran dépend des buffers disponibles selon le renderer. La silhouette doit fonctionner sans contour.
- Préférer carapaces et réservoirs opaques. Utiliser des découpes alpha pour certaines membranes si l’aspect convient. Les transparences superposées ont un coût important et peuvent présenter des erreurs de tri.
- Composer les attaques avec quelques formes fortes, des particules et des textures animées courtes. Prévoir des niveaux de qualité qui réduisent densité et durée des effets tout en conservant trajectoire, cible et instant d’impact.

### Deux contextes de présentation

Le plateau privilégie silhouette, orientation et lecture immédiate. La collection permet une caméra plus proche, une lumière de présentation, une rotation du modèle et une animation de personnalité. Partager le modèle et les matériaux de référence entre ces scènes ; des niveaux de détail peuvent ensuite être ajoutés si les mesures le justifient. Ne pas créer d’emblée deux assets indépendants à maintenir.

La forme évoluée ne reçoit pas automatiquement le double de triangles ou de matériaux. Son prestige vient d’un changement de silhouette et de mise en scène. Les budgets de la section 7 s’appliquent aux deux formes et doivent être vérifiés en situation réelle.

### Porte de validation Godot

Avant de produire le roster complet, importer un couple base/évolution en GLB et vérifier : échelle, orientation, normales, matériaux, animations, attache des armes, ailes et abdomen. Tester ensuite les trois couples pilotes simultanément sur le plateau, dans un cas de charge représentatif puis défavorable.

Mesurer temps CPU/GPU par image, mémoire, pics lors de l’apparition des VFX et stabilité après une session prolongée. Un objectif de 60 images/s correspond à environ 16,7 ms par image ; 30 images/s à 33,3 ms. Choisir l’objectif et les appareils minimums avant d’approuver les budgets. Aucun test moteur ou appareil n’a été exécuté dans cette note : la faisabilité est documentée, la qualité et la performance restent à démontrer par ce prototype.

Sources officielles consultées via Exa le 26 octobre 2026 : [renderers Godot](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html), [matériaux 3D et Toon](https://docs.godotengine.org/en/stable/tutorials/3d/standard_material_3d.html), [formats 3D et import GLB](https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/available_formats.html). Les liens « stable » évoluent : figer les références correspondant à la version réellement choisie pour le projet.

## 10. Collection gacha : donner envie de posséder chaque créature

L’attrait ne doit pas reposer uniquement sur la rareté, la puissance ou les effets lumineux. Chaque Insector doit avoir une personnalité visuelle et un détail mémorable qui rendent sa présence dans la collection désirable.

### Fiche d’identité obligatoire

Pour chaque créature, définir :

1. **Promesse émotionnelle** : protecteur rassurant, duelliste fier, esprit curieux, sage mélancolique, compagnon espiègle…
2. **Silhouette distinctive** : masse et posture reconnaissables en ombre pleine, même face à une autre unité du même élément.
3. **Signature d’espèce** : au moins trois marqueurs qui survivent à la stylisation et à l’évolution.
4. **Objet ou organe emblématique** : gantelets de chitine, diapason indépendant, réservoir abdominal, corne naturelle, ailes authentiques ; un point focal principal plutôt qu'une accumulation d'accessoires. **Jamais de vêtement ou coiffe.**
5. **Geste de personnalité** : vérification des gantelets, écoute attentive, protection d’une goutte d’eau, antennes curieuses. Prévoir un idle calme et un petit geste ponctuel.
6. **Portrait de collection** : visage lisible, attitude et point focal visibles en petite vignette ; vérifier aussi le modèle de trois-quarts et de dos en combat.
7. **Promesse d’évolution** : une particularité visible dès la base annonce sa transformation au niveau 20.
8. **Anatomy Lock obligatoire** : référence de la fiche approuvée (nombre exact de bras, jambes, antennes, ailes et emplacement de l’abdomen) ; verdict anatomique **CONFORME** avant présentation de la créature comme prête pour la 3D.

### Diversifier sans fragmenter la DA

Répartir les créatures entre plusieurs attraits : attachant, majestueux, puissant, élégant, étrange, espiègle. Un roster uniquement constitué de chevaliers lourds ou de mascottes rondes deviendrait répétitif. La grammaire commune porte sur le traitement des volumes et matières ; elle ne doit pas imposer le même visage, la même posture ou la même armure.

Les formes de base doivent être visuellement abouties **sans costume**. Elles ne sont pas des brouillons volontairement pauvres que l'évolution viendrait réparer. Si des raretés existent, elles ne déterminent pas le niveau de soin artistique : une créature commune peut être un favori. Différencier éventuellement le prestige par le concept, l’animation de présentation et des finitions ciblées plutôt que par le bruit visuel.

Prévoir une courte apparition de collection qui raconte le personnage et se termine sur une pose reconnaissable. Montrer son futur évolué dans une comparaison claire peut soutenir l’envie de progression ; cela reste une proposition de présentation, pas une nouvelle règle économique de gacha.

## 11. Évolution au niveau 20 : transformation et filiation

**Chaque créature évolue au niveau 20 avec un changement d’apparence.** Concevoir les deux formes ensemble, avant de lancer leur génération 3D. Cette règle ne définit pas ici de nouvelles compétences, de changement d’élément ou de rareté.

### Ce qui reste / ce qui change

| À conserver | À faire évoluer |
|---|---|
| Forme générale des yeux et expression caractéristique | Assurance de la posture et ampleur des gestes |
| Marqueurs de l’espèce et motif emblématique | Développement d’un organe ou d’une pièce maîtresse |
| Famille de palette et accent élémentaire identifiable | Répartition des couleurs, contraste, finitions |
| Logique de rôle et famille d’arme, si équipée | Version accomplie de l’arme ou de l’outil |
| Lien de personnalité avec la forme de base | Silhouette plus affirmée et animation signature enrichie |

Choisir **une transformation majeure et deux changements secondaires**. Par exemple : développement des gantelets, renforcement du thorax et ouverture des évents. Cette règle est un guide de conception, pas un quota technique. Éviter le simple agrandissement/recoloration, mais aussi le remplacement complet du visage, de la palette et du métier.

La forme évoluée doit être reconnaissable sans VFX et à taille d’affichage identique. Ajouter une aura ne suffit pas. Elle peut gagner en stature, mais doit conserver une emprise lisible sur sa case et ne pas masquer les voisins. Ne pas transformer systématiquement une base semi-chibi en adulte réaliste très élancé.

Une métamorphose profonde, telle qu’une larve devenant un insecte ailé, peut nécessiter un squelette différent. Préserver alors la filiation par les yeux, les motifs, les couleurs et le comportement. Traiter ces cas comme des exceptions de production planifiées, sans promettre la réutilisation de toutes les animations.

### Couples pilotes — propositions artistiques

Les noms évolués ci-dessous suivent la convention -tomex du lore et restent à confirmer dans le roster.

| Base | Évolution niveau 20 | Filiation à préserver |
|---|---|---|
| Pyrotom : fourmi déterminée, gantelets compacts et petits évents | Pyrotomex : gantelets développés, thorax renforcé, évents déployés pendant l’effort | Antennes coudées, regard, segmentation de l’abdomen et motif des gantelets |
| Frimatom : cigale chantre, ailes **simples et symétriques** fermées, diapason simple | Frimatomex : ailes **simples en miroir** aux grands motifs givrés **peints en texture**, diapason ramifié, maintien plus assuré | Yeux, nervures principales, palette froide et geste d’écoute ; conserver sa mélancolie |
| Hydratom : fourmi gardienne, réservoir arrondi et petite vasque | Hydratomex : réservoir aux plaques plus structurées, vasque cérémonielle, posture protectrice | Rondeur accueillante, antennes, motif de goutte et accent turquoise |

### Production et mise en scène

Pour les transformations modérées, viser la même hiérarchie d’os, les mêmes conventions de pose et les mêmes points d’attache. Cela favorise le partage des animations, sans supprimer les corrections de skinning et de contacts. Deux générations indépendantes de Tripo/Meshy ne produiront pas nécessairement des topologies compatibles.

Prévoir deux modèles/scènes visuels plutôt qu’un morphing géométrique obligatoire. Dans Godot, une séquence courte de mue, lumière et changement de pose peut masquer la substitution du modèle. Des blend shapes exigeraient une topologie compatible préparée à cette fin. Le remplacement visuel conserve l’identité de la créature dans les données du jeu. **La forme évoluée reste elle aussi rigoureusement symétrique ; une arme tenue d’un seul côté demeure un accessoire séparé.**

Le niveau 20 est le déclencheur de progression. La signification narrative reste compatible avec le texte : sous le Long Été, mue précipitée ; après le retour des saisons, mue accomplie dans un cycle guéri. Les nuances de mise en scène peuvent porter ce sens sans imposer deux nouveaux modèles par évolution.

## 12. Critères d’acceptation de la DA révisée

- **Anatomy Lock + Symmetry Lock (bloquants)** : anatomie exactement conforme, **géométrie, chitine, ailes, antennes et textures permanentes en miroir gauche/droite**, aucun membre supplémentaire ; **aucune bouche ni sourire** ; aile simple facile à rigger ; quatre vues compatibles. Une zone non vérifiable bloque la validation.
- **Désirabilité** : chaque forme de base donne envie d'être collectionnée par sa seule morphologie, son expression et sa chitine, **sans vêtement, cape, chapeau, capuche ni pseudo-costume**, même sans rareté affichée.
- **Filiation** : dans un test d’association sans noms, les participants relient base et évolution et expliquent les marqueurs communs.
- **Transformation** : les deux formes se distinguent à la caméra tactique sans dépendre d’une aura ou d’un changement de taille.
- **Cohérence de roster** : éléments, espèces et personnalités varient, tandis que volumes, matières et ombrage appartiennent au même univers.
- **Qualité Godot** : modèle convaincant en collection et en combat sur la version et les renderers retenus ; pas uniquement dans une image promotionnelle.
- **Animation** : mains, appuis, armes rigides détachables et appendices biologiques fonctionnent sur les deux formes, avec un coût de correction compatible avec la taille du roster ; **aucun vêtement ni simulation textile**.
- **Performance** : objectifs mesurés sur appareils cibles, avec effets simultanés et après chauffe ; profils de qualité PC/mobile cohérents.

Livrables du prochain prototype : trois couples base/évolution, une scène de présentation de collection, une scène de combat représentative et une fiche de mesures. Valider d’abord un couple complet, puis les deux autres avant de généraliser au roster.


### Prompt technique commun à ajouter à chaque concept v0.3

> ORIGINAL heroic insectoid fantasy character; anatomy and permanent chitin shell **perfectly bilateral mirror-symmetrical left/right**, matching arms, hands, legs, feet, antennae, eyes, natural armor plates, markings, colors, wings, and all paired appendages; single centered rear abdomen; **absolutely NO visible mouth, NO smile, NO teeth, NO mandibles**. Natural biological chitin instead of clothing, cape or helmet. Biological wings only if species requires them, symmetrical and **minimal simple continuous wing meshes with very few large painted veins**, one root/pivot per wing; consistent four-view-friendly geometry. **Only a separate detachable weapon, shield, or compact tool may be held on one side**, without altering arm geometry. Neutral A-pose for technical references; no extra limbs, no asymmetrical body or natural armor.

## Source narrative

Insector_Progression_PvE_Reference_V1_V2.pdf, document joint, contenu titré « Insector — Lore Proposal », pages 1–6. Les noms, saisons, factions et enjeux narratifs proviennent de ce document ; proportions, équipements, palettes et protocole de production sont les recommandations de cette note. Godot, la collection gacha, l’évolution au niveau 20, l’absence de mandibules visibles dans la bouche et l’orientation stylistique fantasy animée + Hollow Knight sont des exigences explicites ajoutées par le créateur du jeu pour la version 0.3.
