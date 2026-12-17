# Régions : les quatre Flèches du Chant

_v0.3 · 2026-11-22 · Nadir · cohérence de l'histoire, deuxième passe (règle de l'éveil, D-07 après la Fournaise). v0.2 : **Passage au français** (version anglaise archivée) et corrections de la bible v0.5. v0.1 du 2026-11-01 : Phase 5, d'après la [bible du lore](../01-lore-bible.md) §8 et §12, les 27 [fiches](../insects/fr/) et les données PvE (`balance/pve_tower.json`, `pve_world.json`, `pve_monsters.json`, `pve_events.json`). Proposition pour discussion en groupe._
_Seule la Prairie est jouable. Les trois autres Flèches sont des esquisses pour les tours à venir. Les identifiants de fragments (P-…, D-…, I-…, F-…) renvoient à [07-fragments.md](../07-fragments.md)._

---

## 0. En une page

| Flèche | Saison qu'elle garde | Couche révélée | Boss acte 1 → boss acte 2 | BAM emblématique | Danger (lu par le lore) | Réserve de lore **[PROPOSITION]** |
|---|---|---|---|---|---|---|
| **Prairie** (« Tour de la Prairie », facile) | L'été arrêté, à son plus lumineux | 1 Surface → 2 Malaise | Reine Coucou → Seigneur de l'Orage | Libellule des marais | Foudre : l'orage d'été du Seigneur de l'Orage | Marais + Attiseurs de l'orage |
| **Désert** (« Tour du Désert ») | L'envers desséché de l'été | 3 Soupçon | La Fosse (BAM scorpion ; ex-fourmilion) → la Dernière Scribe | La Gardienne de la nurserie | Mirage de chaleur / sable mouvant | Profonds + Bullatom |
| **Glace** (« Tour des Glaces ») | L'hiver, enfermé | 4 Révélation | Le Nid gelé → le Gardien de l'Hiver | Le refuge de Frimatom et la grappe des guêpes (non hostiles) | Vagues de froid | Hors-Saison |
| **Feu** (la Fournaise) | La chaleur qui nourrit l'été | 5 Lore profond | La Reine-Forge des Attiseurs → l'Hôtesse (et le rituel du Chœur) | Le Colosse de braise | Sol brûlant, bouches de chaleur | Attiseurs |

**La carte (réunion du 2026-11-21, comme dans le jeu) :** la Cité Vide et ses cercles de Tournoi sont **au centre** de la carte, entre les quatre Flèches ; la Flèche du Désert se dresse au bord est de la cité, donc une ascension du Désert passe par la cité. La carte se peint au fil du voyage du Scribe (les terres fermées restent en esquisse) ; la rose des saisons est bloquée sur l'été. **[PROPOSITION]** La mare noire de la Prairie cache un secret pour qui clique dessus : l'œuf de la sœur de la Reine (P-44). Les noms des Flèches sont provisoires.

**Pourquoi cet ordre marche :** chaque Flèche répond à la question posée par la précédente. La Prairie demande *pourquoi quelque chose cloche ?* Le Désert répond *les Invités l'ont déjà fait*. La Glace répond *comment, et qui paie*. Le Feu répond *pourquoi ça ne s'est jamais arrêté*, et laisse s'arrêter.

**Réserve de lore [PROPOSITION] :** aujourd'hui, la réserve d'une partie prend 2 espèces par élément dans tout le roster. Une réserve de lore la pencherait vers les insectes qui vivent dans cette Flèche (des captures « locales » : « les insectes de la mare t'ont observé pendant l'acte 1 »). Cela touche l'équilibrage et les règles de capture (D005) : c'est pour la Phase 4 et l'équipe, pas un réglage par défaut.

---

## 1. Prairie — la surface lumineuse (jouable)

**Ce que voit le joueur :** une prairie d'été sans fin, une ruche affairée, des marchands joyeux, un feu de camp chaud tous les quelques étages, les cigales chaque soir.
**Ce qui est vrai :** la ruche est le dernier hôte des Invités. Sa reine est une usurpatrice. L'orage sur la prairie est l'essaim que le Long Été a fabriqué.

**Structure (données) :** 2 actes (8 et 10 étages), danger de foudre dans les deux actes, combats normaux contre des monstres PvE, élites et boss.

| Temps | Dans le jeu | Dans l'histoire |
|---|---|---|
| Acte 1 | Étages 1–8 ; coffre à l'étage 4 ; camp à l'étage 8 | La colonie monte à travers la prairie. De petites choses clochent (P-01 à P-06, P-47 : le marchand ouvre au chant du soir ; P-49 : celui qui ne sait plus pourquoi il t'a salué) |
| Boss acte 1 | Reine bourdon (`monster_reine_bourdon`) | **La Reine Coucou** : elle porte l'odeur de la reine morte et a fini par croire qu'elle est la mère (P-10) |
| Capture (acte 2) | 1 à 3 nœuds de capture, à l'acte 2 seulement | Un insecte qui a observé la colonie pendant l'acte 1 choisit de la suivre ; son encre n'est pas sèche tant que l'acte 2 n'est pas gagné. Première capture : P-48 (la Reine est le premier nom écrit, avant toute capture) |
| Acte 2 | Étages 1–10 | La ruche derrière la reine : des alvéoles vides, une Abeille soigneuse dont le compte est faux (P-04) |
| Boss acte 2 | Seigneur de l'orage (`monster_seigneur_orage`) | **Le Seigneur de l'Orage** : ce que la surpopulation fait d'une sauterelle. Fulgitom refuse de le devenir (P-11) |
| Danger | Coups de foudre (`hazard.type = lightning`) | L'orage d'été du Seigneur de l'Orage, ressenti dès l'étage 1. C'est pour cela que les insectes de FOUDRE prospèrent ici |

**La Prairie tutoriel (jeu, 2026-11-22) :** chaque monstre enseigne une leçon (le nombre et le poison, la poussée et la sortie de cercle, les éléments, le dos et la ligne, tuer d'abord celle qui soigne) ; les élites et les boss sont les examens. 1 œuf en acte 1, 2 en acte 2 ; les monstres se relaient entre les insectoms et le couvain. Lecture lore : la première ascension du Scribe, où les insectes ordinaires de l'été montrent les règles du monde (bible §8).

**Monstres, relus :**

| Monstre | Rang | Lecture | Fragment |
|---|---|---|---|
| Puceron | normal | Le premier combat (trois pucerons) ; des clones sans fin, appelés par la Reine Coucou pour leur miellat | P-26 |
| Bourdon de garde | normal | Fidèle à la mauvaise reine | P-20 |
| Frelon éclair | normal | L'éclaireur du Seigneur de l'Orage ; les sœurs de Capacitom en font partie | P-21 |
| Scarabée braise | normal | Un Attiseur qui charrie la chaleur vers le sud, jusqu'à la Fournaise | P-22 |
| Abeille soigneuse | normal | Compte les larves ; les nombres ne collent pas | P-04 |
| Mante des herbes | élite | Une embusquée engraissée par la saison sans fin | P-23, P-25 |
| Guêpe fulgurante | élite | L'avant-garde de l'orage | P-21, P-25 |
| Scarabée colosse | élite | Le plus gros des porteurs ; sa charge est du miel, pas de la chaleur | P-22, P-25 |
| Libellule des marais | élite | Sa larve a grandi dans la couche froide du fond de la mare, le dernier froid de la Prairie (lien : Pelagotom) | P-24, P-25 |

**Les élites (bible v0.5) :** ce sont des insectes qu'aucun nom n'a protégés du miel : leurs mues précipitées les ont gonflés. La première élite rencontrée laisse une ligne du Tome : « Aurait eu un nom. Personne n'est venu. » (P-25)

**Événements existants, relus (sans changement de mécanique ; une ligne d'ambiance chacun) :**

| Événement (données) | Lecture | Fragment |
|---|---|---|
| Source cachée | Une source entre les racines : un des derniers lieux qui se renouvellent (Marais) | P-30 |
| Marchand d'ombre | Un marchand voilé dont la relique « laisse une trace » : un Invité dont les yeux ne clignent jamais, car ce sont de faux ocelles | P-31 |
| Péage | Des fourmis qui gardent une route : une dîme « pour la Fournaise » | P-32 |
| Terrain d'entraînement | Un vieux cercle de Tournoi, encore tracé ; personne ne se souvient des règles (Lignotom, si) | P-33 |
| Pari de la cigale | Une cigale propose un pile ou face : une chanteuse du Chœur, qui parie parce qu'elle ne peut pas partir | P-34 |
| Piège de toile | Une toile au-dessus d'un petit trésor : une soie comme celle de Cryotom, loin de chez elle | P-35 |
| Forge abandonnée | Une forge de fourmis, encore chaude : un poste d'Attiseurs, quitté en hâte | P-36 |
| Atelier ambulant | Un scarabée artisan : un Attiseur sur la route | P-37 |
| Autel de sève | Une racine qui donne un cadeau contre un peu de ta force : le pacte de la surface, en petit | P-38 |
| Sanctuaire des runes | Des fourmis qui gravent des signes sur des cartes : les copistes d'anciennes pages du Tome | P-39 |

**Nouveaux événements [PROPOSITION] :**
- **La Sphère claire** (Bullatom dans l'équipe) : l'élixir d'Herbatom touche l'eau de Bullatom, et l'eau se trouble. Choix : la vider (perdre une carte de Rage / ne rien gagner) ou la garder (garder la carte ; une ligne du Tome note la douceur). La scène du « miel à la maison » de la bible, en petit (P-40).
- **Le Chant du soir :** un événement de repos ; les cigales commencent, plus lentement que la dernière fois. Choix : écouter (soin) ou compter les voix (un fragment, pas de soin) (P-41).
- **Le Nid de papier** (ambiance seulement) : un nid de guêpes vide sous une branche, propre, intact. Pas de choix ; une ligne du Tome (P-42). Il prépare l'histoire de Vespatom pour la Flèche de Glace.
- **Les fils détendus** (Filatom) : des dizaines de fils pendent de la plus haute tige, vers le haut, et aucun ne redescend (P-43).
- **La mare noire** (secret de la carte) : un clic sur la mare révèle quelque chose de rond qui attend au fond (P-44).

**Ce que la Prairie doit laisser au joueur :** une bonne partie, un bon souvenir du marchand, et trois ou quatre choses qui ne collent pas.

---

## 2. Désert — la Cité Vide (esquisse)

**Lieu :** l'ancienne cité de la vallée, séchée en dunes. Des nurseries ventilées (la lignée de Termitom), des cercles de sable (les anciens terrains de Tournoi), les archives des scribes.
**Couche :** 3, Soupçon. Le joueur découvre ce que font les Invités : une cité aimée jusqu'à la mort.
**Saison :** l'envers de l'été. Aucun insecte de saison n'y prospère ; les Profonds connaissent les tunnels.

| Temps | Proposition |
|---|---|
| Acte 1 | Les dunes et les cercles de sable. Les parents d'Arenatom attendent dans les fosses |
| Boss acte 1 | **La Fosse** : la plus vieille lignée de scorpions, qui a oublié ce qu'elle attendait et pique quiconque approche (vérité cachée d'Arenatom). Idée de mécanique : un centre de sable mouvant qui attire les unités, aujourd'hui sous une grande pierre |
| Acte 2 | La cité : des nurseries impeccables, chaque berceau vide et propre (D-01) |
| Boss acte 2 | **La Dernière Scribe** : une fourmi à miel qui garde les dernières pages du Tome ; elle se bat pour qu'on ne les lise pas. La lignée de Bullatom. La vaincre, c'est les lire (D-10). C'est aussi elle qui a sauvé les trois derniers œufs (révélé plus tard : D-07 après la Fournaise, F-11) |
| BAM emblématique | **La Gardienne de la nurserie** : une termite architecte qui garde encore des chambres à la température parfaite, pour personne (la lignée de Termitom) |
| Danger | Mirage de chaleur (les attaques à distance ratent au premier tour) ou sable mouvant (`mark_effects.sand_move_cost` existe déjà) |
| Révélations | Les Invités ont été adoptés par la cité (D-02), les scribes gardaient du miel (D-03), les bousiers ont roulé leurs boules hors de la cité (D-04), les tunnels descendaient vers les Profonds (D-05) |

---

## 3. Glace — la Geôle de l'Hiver (esquisse)

**Lieu :** le nord, où l'hiver a été scellé. Une neige qui ne fond pas ; des tunnels de soie dans la glace ; un nid scellé de l'intérieur.
**Couche :** 4, Révélation. Le Pacte s'apprend ici, de la seule chanteuse qui s'est enfuie.
**Saison :** l'hiver, vivant et en attente. Les insectes de GLACE y sont chez eux ; le FEU est l'étranger.

| Temps | Proposition |
|---|---|
| Acte 1 | Champs de givre et tunnels de soie (l'œuvre de la colonie de Cryotom) |
| Boss acte 1 | **Le Nid gelé** : pas une créature, mais le nid lui-même, scellé il y a longtemps pour affamer un Invité. On combat le froid et la nymphe gelée de l'Invité ; la colonie ne peut plus être sauvée (I-03) |
| Refuge de Frimatom | Un nœud non hostile : le témoignage de Frimatom. **[PROPOSITION]** Sa capture est un moment de l'histoire (bible §5) (I-01) |
| La grappe **[PROPOSITION]** | Un second nœud non hostile : de jeunes reines guêpes serrées dans une fente de rocher, éveillées, et une lance plantée dans la neige à l'entrée (vérité cachée de Vespatom) (I-11) |
| Acte 2 | Vers le sceau : l'hiver lui-même pousse contre le mur |
| Boss acte 2 | **Le Gardien de l'Hiver** : une chenille ours laineux gelée cent fois, toujours debout devant la porte du nid. Elle ne se bat pas pour gagner ; elle se bat pour que la porte reste fermée, et la vérifie d'abord parce qu'elle ne se souvient pas de l'avoir fermée (I-10, la règle de l'éveil). C'est la grande sœur de Givrotom, la plus jeune du nid, qui a dormi pendant la fin derrière elle |
| Danger | Vagues de froid : une colonne au hasard gèle pendant un tour (GLACE > VENT : les volants sont cloués au sol) |
| Révélations | Le Chœur a chassé le Dernier Automne par son chant (I-01), les Invités meurent dans le froid (I-02), une colonie a choisi sa propre fin (I-03) |

---

## 4. Feu — la Fournaise (esquisse)

**Lieu :** les terres du Feu devenues un immense foyer. Des routes de braise (la colonie de Pyrotom), des vergers à miel gardés par des coccinelles étrangères (l'espèce de Jabatom), les boutiques les plus chaudes des Invités.
**Couche :** 5, Lore profond, et l'apogée.
**Saison :** le moteur de l'été. Chaque Attiseur croit protéger le monde.

| Temps | Proposition |
|---|---|
| Acte 1 | Les routes de braise et les vergers ; des Attiseurs qui accueillent la colonie en amis |
| Boss acte 1 | **La Reine-Forge** **[PROPOSITION]** : la reine des fourmis de feu, qui a accepté le premier présent et n'a jamais cédé. Tragique, pas méchante (F-02) |
| BAM emblématique | **Le Colosse de braise** : le plus gros porteur de tous, plein de miel |
| Acte 2 | Le cœur de la Fournaise, où le Chœur chante depuis la plus haute Flèche |
| Boss acte 2 | **L'Hôtesse** : l'Invité ancien qui a conclu le Pacte. Elle a pleuré à chaque hiver qu'elle a vu (F-10) |
| « Combat » final | **Le rituel du Chœur** : pas une bataille. Le joueur protège les chanteuses pendant que le dernier chant s'achève ; le choix est de laisser s'arrêter. Le prix : ce que le Chant a éveillé sans nom s'oublie ce soir-là ; seuls les noms écrits restent (bible §6, §11) |
| Danger | Sol brûlant : des marques de Feu apparaissent à chaque tour (elles préparent les attaques d'EAU et de VENT, §2 des [synergies](../04-synergies.md)) |
| Révélations | Les Attiseurs nourrissent l'été des Invités (F-01), le miel de la Fournaise a doré la lignée d'or (F-03), l'œuf de la Reine née-tard et qui l'a gardé (F-11) |

**À surveiller (2026-11-22) :** la Fournaise peut rappeler la Première Flamme de Dark Souls ; son image doit rester la sienne (le miel, les vergers, les coccinelles importées).

---

## 5. Points ouverts
- **Boss spéciaux d'acte :** les boss d'acte sont 2 insectoms spéciaux (`boss_specials`), pas des monstres. La Reine Coucou et le Seigneur de l'Orage collent aux boss monstres de la Prairie ; l'équipe décide de la correspondance.
- **Réserves de lore** (§0) : pour la Phase 4 et l'équipe.
- **Dangers du Désert, de la Glace et du Feu :** propositions seulement ; le moteur a un danger de foudre aujourd'hui.
- **Le rituel du Chœur** demande un type de combat sans attaque ou « protéger la cible », qui n'existe pas encore.
