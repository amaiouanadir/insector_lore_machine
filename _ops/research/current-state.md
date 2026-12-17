# Current state — insects, monsters, cards

_Generated from `balance/*.json` on `main` @ 56598d9. Data snapshot for design work; not authoritative._

## Insects (base → evolved)

| # | Name / Evolved | Title | Elem | Role | Size | HP/MV | Basic | Specials | Passive |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Geotom → Geotomex | Gardien de Terre | EARTH | tank | M | 148/1 | Attaque de base 14dmg r1 | Poussée tellurique 17dmg r1 PUSH1<br>Coup de bouclier 20dmg r1 | **Poussée**: Son attaque simple repousse la cible d'une case (jamais lors d'un Contre). |
| 2 | Thalatom → Thalatomex | Gardien des Eaux | WATER | tank | M | 133/2 | Attaque de base 11dmg r1 | Vague 12dmg r1 PUSH1<br>Brume protectrice -dmg r0-3 | **Poussée**: Son attaque simple repousse la cible d'une case (jamais lors d'un Contre). |
| 3 | Pyrotom → Pyrotomex | Fourmi Guerrière Ardente | FIRE | physical | M | 117/2 | Attaque de base 15dmg r1 | Frappe ardente 19dmg r1 burn<br>Charge 27dmg r1-3 CHARGE1 | **Cendres**: Quand il met une unité KO, une marque Feu apparaît sur sa case. |
| 4 | Cindertom → Cindertomex | Canonnier Ardent | FIRE | magical | S | 86/2 | Attaque de base 13dmg r1-2 | Boule de feu 16dmg r1-3<br>Embrasement 24dmg r1-3 burn | **Pyromane**: Les Brûlures qu'il inflige durent 1 tour de plus. |
| 5 | Fulgitom → Fulgitomex | Criquet Lame-éclair | LIGHTNING | assassin | M | 82/4 | Attaque de base 14dmg r1 | Estoc fulgurant 19dmg r1<br>Bond fulgurant 26dmg r1-3 CHARGE1 | **Élan**: S'il met une unité KO, son déplacement redevient disponible ce tour-là. |
| 6 | Tectotom → Tectotomex | Briseur de Rangs | EARTH | controller | M | 112/2 | Attaque de base 10dmg r1 | Poussée 12dmg r1 PUSH1<br>Fracture 12dmg r1 fragile | **Poussée**: Son attaque simple repousse la cible d'une case (jamais lors d'un Contre). |
| 7 | Ondatom → Ondatomex | Danseur des Marées | WATER | physical | M | 114/2 | Attaque de base 15dmg r1 | Nageoire-faux 18dmg r1-2<br>Jet d'écume 20dmg r1-3 | **Fluide**: Insensible à la glissade de la marque Glace et au frein de la marque Terre. |
| 8 | Hydratom → Hydratomex | Source des Marais | WATER | healer | S | 98/3 | Attaque de base 8dmg r1-2 | Source de vie -dmg r0-3<br>Courant porteur -dmg r0-3 | **Rosée**: Au début de son tour propriétaire, les alliés adjacents regagnent 3 % de leurs PV max. |
| 9 | Lustratom → Lustratomex | Purificateur des Eaux | WATER | support | M | 117/2 | Attaque de base 9dmg r1-2 | Eau purifiante -dmg r0-3<br>Marée vive 12dmg r1-3 | **Eau claire**: Immunisé au Poison. |
| 10 | Phytotom → Phytotomex | Chenille Tisseuse de Ronces | PLANT | controller | M | 118/1 | Attaque de base 9dmg r1-2 | Semis de ronces 14dmg r1-3<br>Toxine de spores 12dmg r1-3 poison | **Racines profondes**: S'il n'a pas bougé de son tour, il est Stable : les poussées qu'il subit sont réduites d'une case. |
| 11 | Aerotom → Aerotomex | Rôdeur des Vents | FLYING | assassin | S | 76/4 | Attaque de base 10dmg r1 | Rafale 13dmg r1<br>Piqué 18dmg r1-3 CHARGE1 | **Plume légère**: Ne subit aucun dégât de collision. |
| 12 | Cryotom → Cryotomex | Tisseuse de Givre | ICE | magical | S | 90/2 | Attaque de base 12dmg r1-2 | Fil de givre 16dmg r1-3 slow<br>Toile entravante 18dmg r1-3 slow | **Toile persistante**: Les marques Glace qu'elle pose durent 1 tour de plus (jusqu'à la fin de son prochain tour). |
| 13 | Capacitom → Capacitomex | Accumulateur de Foudre | LIGHTNING | controller | S | 100/2 | Attaque de base 10dmg r1-2 | Arc en chaîne 6dmg r1-3<br>Décharge paralysante 14dmg r1-3 paralysis | **Dynamo**: Quand il paralyse un ennemi, son équipe regagne 1 mana (une fois par tour, jamais au-delà des cristaux). |
| 14 | Lignotom → Lignotomex | Gardien du Sous-bois | PLANT | tank | M | 140/1 | Attaque de base 11dmg r1 | Écorce protectrice -dmg r0-3<br>Rempart végétal -dmg r0-3 | **Poussée**: Son attaque simple repousse la cible d'une case (jamais lors d'un Contre). |
| 15 | Arenatom → Arenatomex | Riposteur des Dunes | EARTH | physical | M | 120/2 | Attaque de base 12dmg r1 weak | Frappe en garde 16dmg r1<br>Dard sablonneux 14dmg r1 slow | **Riposte en garde**: En Garde, il contre aussi une attaque simple tirée de 2 cases. |
| 16 | Noctutom → Noctutomex | Veilleur des Brumes | FLYING | controller | S | 95/3 | Attaque de base 9dmg r1-2 | Reflet aveuglant 10dmg r1-3<br>Échange aérien -dmg r1-3 | **Regard des ocelles**: Ses ocelles surveillent toutes les directions : elle n'a pas de dos et ne subit jamais de Back Attack. |
| 17 | Frimatom → Frimatomex | Cigale du Givre | ICE | controller | S | 92/2 | Attaque de base 9dmg r1-2 | Chant du frimas 10dmg r1-3<br>Souffle polaire 14dmg r1-3 slow | **Veille**: Si elle n'a pas bougé de son tour, la portée de ses attaques augmente de 1. |
| 18 | Bombardotom → Bombardotomex | Artificier de Braise | FIRE | magical | S | 88/2 | Attaque de base 12dmg r1-2 | Jet bouillant 16dmg r1-3 burn<br>Pillage 12dmg r1-3 | **Butin**: Une fois par tour, quand son coup direct met une unité KO, son équipe pioche 1 carte. |
| 19 | Termitom → Termitomex | Bâtisseur de Termitières | EARTH | controller | M | 125/1 | Attaque de base 10dmg r1 | Dresser une termitière -dmg r1-3<br>Éboulement 14dmg r1-3 | **Galeries**: Elle traverse les murs de son équipe (sans pouvoir s'y arrêter). |
| 20 | Givrotom → Givrotomex | Chenille du Givre | ICE | support | S | 100/2 | Attaque de base 8dmg r1-2 | Cocon de givre -dmg r0-3 unmovable<br>Tempête de flocons 11dmg r1-3 weak | **Duvet isolant**: Immunisée à la Brûlure (les autres statuts restent possibles). |

## PvE monsters

| Id | Name | Title | Elem | Role | HP/MV | Attacks | Other flags |
|---|---|---|---|---|---|---|---|
| monster_bourdon_garde | Bourdon de garde | Sentinelle de la prairie | EARTH | tank | 155/2 | Coup de carapace 18dmg r1<br>Charge repoussante 24dmg r1 PUSH1 | phases: Carapace enragée (<0.4) |
| monster_frelon_eclair | Frelon éclair | Harceleur de la prairie | LIGHTNING | magical | 100/3 | Dard électrique 16dmg r1-3<br>Décharge 27dmg r1-3<br>Piqûre foudroyante 33dmg r1 | phases: Surtension (<0.4) |
| monster_scarabee_braise | Scarabée braise | Bélier de la prairie | FIRE | physical | 125/3 | Coup de corne 18dmg r1<br>Ruée ardente 36dmg r1-3 CHARGE1 | phases: Fureur ardente (<0.4) |
| monster_abeille_soigneuse | Abeille soigneuse | Nourrice de la ruche | WATER | healer | 110/3 | Dard de cire 12dmg r1-2<br>Nectar -dmg r0-3<br>Bouclier de cire -dmg r0-3 |  |
| monster_mante_des_herbes | Mante des herbes | Faucheuse de la prairie | EARTH | controller | 468/2 | Coup de faux 35dmg r1<br>Entrave 42dmg r1 slow<br>Fauchage 37dmg r1-2 weak | phases: Moisson (<0.5) |
| monster_guepe_fulgurante | Guêpe fulgurante | Foudre de la prairie | LIGHTNING | assassin | 299/4 | Aiguillon 37dmg r1<br>Bond fulgurant 70dmg r1-3 CHARGE1<br>Décharge paralysante 48dmg r1 paralysis | phases: Frénésie (<0.4) |
| monster_scarabee_colosse | Scarabée colosse | Brasier de la prairie | FIRE | physical | 494/2 | Coup de mandibule 46dmg r1<br>Jet de braise 48dmg r1-3 burn<br>Charge dévastatrice 79dmg r1-3 CHARGE1 | phases: Fournaise (<0.5) |
| monster_libellule_des_marais | Libellule des marais | Brume de la prairie | WATER | controller | 338/3 | Trait d'eau 37dmg r1-2<br>Eau purifiante -dmg r0-3<br>Brume affaiblissante 35dmg r1-3 weak | phases: Brume épaisse (<0.4) |
| monster_reine_bourdon | Reine bourdon | Souveraine de la prairie | EARTH | tank | 902/2 | Coup de carapace royal 39dmg r1<br>Piqûre royale 52dmg r1 poison<br>Cri de ruche 32dmg r1-2 slow | phases: Fureur de la ruche (<0.5) |
| monster_seigneur_orage | Seigneur de l'orage | Maître de la prairie | LIGHTNING | magical | 840/2 | Éclair 29dmg r1-3<br>Foudre en chaîne 14dmg r1-3<br>Décharge paralysante 44dmg r1-3 paralysis<br>Tempête 35dmg r1-3 weak | phases: Tempête déchaînée (<0.5) |

## Cards (81)

| Id | Name | Cost | Rarity | Theme | Effect | Pools |
|---|---|---|---|---|---|---|
| pivot_tactique | Pivot Tactique | 0 | common | FLYING | Force un Insector adjacent (allié ou ennemi) à tourner de 180°. | pvp_pool, pve_starter_deck |
| pas_de_cote | Pas de Côté | 0 | common | FLYING | Téléporte un de vos Insectors sur une case libre adjacente. Son prochain SA ce tour-ci inflige +25 % de dégâts. | pvp_pool, pve_starter_deck |
| assaut_frontal | Assaut Frontal | 1 | uncommon | FIRE | Déplace un Insector de 3 cases en ligne droite vers un ennemi. Ses actions de ce tour ignorent les obstacles physiques. | pvp_pool |
| permutation | Permutation | 1 | common | LIGHTNING | Échange la position de deux de vos Insectors actifs. | pvp_pool, pve_starter_deck |
| vent_de_panique | Vent de Panique | 1 | common | FLYING | Force un ennemi à pivoter vers une direction aléatoire. S'il est paralysé, il se tourne vers la case vide la plus proche. | pvp_pool |
| extension_de_portee | Extension de Portée | 1 | common | ICE | Le prochain SA utilisé ce tour gagne +2 cases de portée. | pvp_pool, pve_starter_deck |
| traction_alliee | Traction Alliée | 1 | uncommon | EARTH | Attire un Insector allié de 3 cases vers un autre de vos Insectors. | pvp_pool |
| courant_porteur | Courant Porteur | 1 | uncommon | WATER | Sur une marque d'Eau ou de Glace occupée, l'Insector qui s'y trouve est propulsé de 3 cases dans la direction de votre choix. | pvp_pool |
| ailes_deployees | Ailes Déployées | 1 | uncommon | FLYING | Donne +2 PM à un Insector pour ce tour. Il peut voler par-dessus les obstacles et les autres entités. | pvp_pool |
| repli_royal | Repli Royal | 1 | uncommon | LIGHT | Recule un Insector de 2 cases en arrière sans changer son orientation. Si c'est votre Roi, il gagne un bouclier de 15 % de ses PV max. | pvp_pool |
| onde_de_recul | Onde de Recul | 1 | common | FIRE | Le prochain SA utilisé ce tour-ci repousse la cible de 1 case supplémentaire. | pvp_pool, pve_starter_deck |
| axe_de_gravite | Axe de Gravité | 1 | uncommon | EARTH | Le prochain effet de poussée de ce tour propulse la cible en diagonale (direction de votre choix). | pvp_pool |
| impulsion_brute | Impulsion Brute | 1 | uncommon | FIRE | Si le prochain SA provoque une collision, l'impact inflige +50 % de dégâts de collision. | pvp_pool |
| surcharge_native | Surcharge Native | 1 | uncommon | FIRE | Le prochain SA inflige +25 % de dégâts et applique à coup sûr le statut de son élément : Feu Brûlure, Foudre Paralysie, Eau Affaibli, Terre Fragilisé, Glace Gel | pvp_pool, pve_starter_deck |
| foudre_ramifiee | Foudre Ramifiée | 2 | rare | LIGHTNING | Ciblez une marque de Foudre. Si une entité subit des dégâts de Foudre dessus ce tour, la surcharge en croix inflige en plus 50 % des dégâts de base, en dégâts d | pvp_pool |
| brise_garde | Brise-Garde | 1 | uncommon | EARTH | Le prochain SA utilisé ignore et détruit la posture de Garde de la cible. | pvp_pool |
| piege_de_sable | Piège de Sable | 1 | common | EARTH | Pose une marque de Terre (sables mouvants) sur une case vide : y entrer coûte 1 PM de plus, et y commencer son tour retire 1 PM pour ce tour. Elle dure jusqu'à  | pvp_pool |
| brasier | Brasier | 1 | common | FIRE | Pose une marque de Feu sur une case vide : celui qui y arrive ou y commence son tour (allié ou ennemi) reçoit Brûlure. Elle dure jusqu'à la fin du prochain tour | pvp_pool |
| evaporation | Évaporation | 1 | common | WATER | Supprime une marque au sol ciblée. Si c'était une marque de Feu, l'Insector sur la case subit immédiatement un Cleanse. | pvp_pool |
| troisieme_impact | Troisième Impact | 2 | rare | FIRE | Si la cible a déjà subi 2 collisions ce tour-ci, elle subit immédiatement un 3ᵉ impact : STUN complet d'un tour. | pvp_pool |
| concentration | Concentration | 0 | common | LIGHTNING | Réduit de 1 Mana le coût du prochain SA2 ou SA3 utilisé ce tour-ci (jamais sous 0). | pvp_pool, pve_starter_deck |
| inspiration | Inspiration | 0 | common | WATER | Le prochain SA utilisé ce tour-ci vous fait piocher 1 carte (2 cartes s'il s'agit d'un SA3). | pvp_pool, pve_starter_deck |
| planification | Planification | 0 | uncommon | ICE | Choisissez un SA sur le terrain. Au prochain tour, sa première utilisation coûtera 1 Mana de moins. | pvp_pool |
| relais_express | Relais Express | 1 | uncommon | FLYING | Rappelle un de vos Insectors actifs (hors Roi) sur le banc et fait entrer un Insector de votre réserve sur sa case. Le nouveau venu gagne +1 PM ce tour. | pvp_pool |
| baume_de_chitine | Baume de Chitine | 1 | common | PLANT | Octroie à l'Insector ciblé un bouclier d'armure égal à 25 % de ses PV max. | pvp_pool, pve_starter_deck |
| rosee_de_recuperation | Rosée de Récupération | 1 | common | PLANT | Supprime tous les statuts négatifs d'un allié et le soigne de 15 % de ses PV max. | pvp_pool, pve_starter_deck |
| ancrage_solide | Ancrage Solide | 1 | uncommon | EARTH | Donne le statut Inamovible à un allié jusqu'à votre prochain tour (immunité au Push, à la glissade de Glace et au Ring Out). | pvp_pool |
| point_de_rupture | Point de Rupture | 1 | uncommon | FIRE | Le prochain SA d'attaque inflige +50 % de dégâts si la cible souffre déjà d'un statut négatif. | pvp_pool |
| siphon_temporel | Siphon Temporel | 2 | rare | LIGHTNING | Réduit de 1 les PM d'un ennemi (à son prochain tour) et donne +1 PM à votre Roi pour ce tour. | pvp_pool |
| bouclier_de_la_couronne | Bouclier de la Couronne | 1 | rare | LIGHT | Si votre Roi subit une tentative de Push pendant le tour adverse, l'Insector allié actif le plus proche encaisse la poussée et les dégâts de collision à sa plac | pvp_pool |
| renfort_eclair | Renfort Éclair | 2 | rare | LIGHTNING | Fait entrer un Insector de la réserve sur une case libre adjacente à l'un des tiens. Il agit ce tour avec +1 PM et repart sur le banc à la fin de ton prochain t | pvp_pool |
| appui_du_banc | Appui du Banc | 1 | uncommon | WATER | Un Insector de la réserve surgit sur une case libre à côté d'un ennemi, lui inflige son Attaque de base (sans Contre, sans mana gagné) puis retourne aussitôt su | pvp_pool |
| frappe_jumelee | Frappe Jumelée | 2 | rare | LIGHTNING | Un Insector de la réserve lance sa SA1 sur un ennemi comme s'il se tenait sur la case d'un de tes combattants. Il ne bouge pas et reste sur le banc. | pvp_pool |
| garde_du_corps | Garde du Corps | 1 | uncommon | EARTH | Un Insector de la réserve entre sur une case libre à côté de ton Roi, Garde déjà posée, sans pouvoir agir. Il repart sur le banc à la fin du prochain tour adver | pvp_pool |
| releve_heroique | Relève Héroïque | 1 | rare | LIGHT | Piège pour le tour adverse : si l'un de tes combattants (pas le Roi) tombe KO, l'Insector de réserve choisi entre sur sa case avec la moitié de ses PV et reste  | pvp_pool |
| toile_gluante | Toile Gluante | 1 | common | EARTH | Inflige à un ennemi : Ralenti 2 tours (−1 PM). | pve_extra_pool |
| brume_affaiblissante | Brume Affaiblissante | 1 | common | WATER | Inflige à un ennemi : Affaibli 2 tours (−25 % de dégâts infligés). | pve_extra_pool |
| carapace_fendue | Carapace Fendue | 1 | uncommon | EARTH | Inflige à un ennemi : Fragilisé 2 tours (+50 % de dégâts reçus par la prochaine attaque). | pve_extra_pool |
| piqure_toxique | Piqûre Toxique | 1 | uncommon | PLANT | Inflige à un ennemi : Empoisonné 2 tours (5 % de ses PV max à chacune de ses actions). | pve_extra_pool |
| braise_rampante | Braise Rampante | 1 | common | FIRE | Inflige à un ennemi : Brûlé 2 tours (10 % de ses PV max à la fin de chacun de ses tours). | pve_extra_pool |
| choc_paralysant | Choc Paralysant | 2 | uncommon | LIGHTNING | Inflige à un ennemi : Paralysé 1 tour (il ne peut ni bouger ni se tourner). | pve_extra_pool |
| souffle_glacial | Souffle Glacial | 2 | rare | ICE | Gèle l'ennemi : immobile, il ne peut ni agir ni attaquer, et le premier coup ennemi le libère sans dégâts. | pve_extra_pool |
| toile_etouffante | Toile Étouffante | 2 | uncommon | EARTH | Inflige à un ennemi : Ralenti 2 tours (−1 PM) et Affaibli 2 tours (−25 % de dégâts infligés). | pve_extra_pool |
| poison_concentre | Poison Concentré | 2 | rare | PLANT | Inflige à un ennemi : Empoisonné 3 tours (5 % de ses PV max à chacune de ses actions) et Affaibli 2 tours (−25 % de dégâts infligés). | pve_extra_pool |
| givre_soudain | Givre Soudain | 1 | common | ICE | Pose une marque de Glace sur une case vide. | pve_extra_pool |
| orage_rampant | Orage Rampant | 1 | common | LIGHTNING | Pose une marque de Foudre sur une case vide. | pve_extra_pool |
| flaque_vive | Flaque Vive | 1 | common | WATER | Pose une marque de Eau sur une case vide. | pve_extra_pool |
| ronces_vivantes | Ronces Vivantes | 1 | common | PLANT | Pose une marque de Plante sur une case vide. | pve_extra_pool |
| courant_d_air | Courant d'Air | 1 | common | FLYING | Pose une marque de Vol sur une case vide. | pve_extra_pool |
| nectar_vital | Nectar Vital | 2 | uncommon | PLANT | Soigne l'Insector ciblé de 30 % de ses PV max. | pve_extra_pool |
| purification_generale | Purification Générale | 1 | uncommon | WATER | Retire les statuts négatifs de tous tes Insectors. | pve_extra_pool |
| voile_protecteur | Voile Protecteur | 2 | uncommon | LIGHT | Donne à tous tes Insectors un bouclier égal à 12 % de leurs PV max. | pve_extra_pool |
| posture_de_garde | Posture de Garde | 1 | common | EARTH | Place l'Insector ciblé en Garde (−25 % de dégâts reçus). | pve_extra_pool |
| garde_royale | Garde Royale | 1 | uncommon | LIGHT | Donne à ton Roi un bouclier égal à 30 % de ses PV max. | pve_extra_pool |
| soin_royal | Soin Royal | 1 | uncommon | LIGHT | Soigne ton Roi de 40 % de ses PV max. | pve_extra_pool |
| priere_de_ruche | Prière de Ruche | 2 | rare | PLANT | Soigne tous tes Insectors de 12 % de leurs PV max. | pve_extra_pool |
| dernier_rempart | Dernier Rempart | 2 | rare | LIGHT | Donne à ton Roi un bouclier égal à 50 % de ses PV max et le place en Garde. | pve_extra_pool |
| cercle_de_gardes | Cercle de Gardes | 2 | rare | EARTH | Place tous tes Insectors en Garde (−25 % de dégâts reçus). | pve_extra_pool |
| eclat_de_mana | Éclat de Mana | 0 | uncommon | LIGHTNING | Gagne 2 mana disponibles. | pve_extra_pool |
| reflexion | Réflexion | 1 | common | WATER | Pioche 2 cartes. | pve_extra_pool |
| intuition | Intuition | 0 | common | WATER | Pioche 1 carte. | pve_extra_pool |
| second_souffle | Second Souffle | 1 | uncommon | LIGHTNING | Pioche 1 carte et gagne 1 mana disponible. | pve_extra_pool |
| pas_leger | Pas Léger | 0 | common | FLYING | Déplace l'un de tes Insectors d'une case libre adjacente. | pve_extra_pool |
| sprint | Sprint | 1 | common | FLYING | L'Insector ciblé gagne +2 PM ce tour-ci. | pve_extra_pool |
| marche_forcee | Marche Forcée | 2 | uncommon | FLYING | Tous tes Insectors gagnent +1 PM ce tour-ci. | pve_extra_pool |
| appel_du_roi | Appel du Roi | 1 | common | LIGHT | Ton Roi gagne +2 PM ce tour-ci. | pve_extra_pool |
| coup_de_belier | Coup de Bélier | 1 | common | FIRE | Pousse un ennemi d'1 case dans la direction choisie (collision possible). | pve_extra_pool |
| projection | Projection | 2 | uncommon | FIRE | Pousse un ennemi de 2 cases dans la direction choisie (collision possible). | pve_extra_pool |
| onde_de_choc | Onde de Choc | 2 | uncommon | FIRE | Repousse d'1 case tous les ennemis adjacents à l'Insector ciblé. | pve_extra_pool |
| aimant_de_chitine | Aimant de Chitine | 1 | uncommon | EARTH | Attire un ennemi de 2 cases vers l'un de tes Insectors. | pve_extra_pool |
| piege_de_position | Piège de Position | 2 | rare | LIGHTNING | Échange les places de deux ennemis. | pve_extra_pool |
| lame_empoisonnee | Lame Empoisonnée | 1 | uncommon | PLANT | La prochaine Spéciale inflige Empoisonné 2 tours (5 % des PV max par action). | pve_extra_pool |
| lame_brulante | Lame Brûlante | 1 | common | FIRE | La prochaine Spéciale inflige Brûlé 2 tours (10 % des PV max par tour). | pve_extra_pool |
| touche_glaciale | Touche Glaciale | 1 | common | ICE | La prochaine Spéciale inflige Ralenti 2 tours (−1 PM). | pve_extra_pool |
| coup_de_grace | Coup de Grâce | 1 | uncommon | FIRE | La prochaine Spéciale inflige +50 % de dégâts à une cible sous 50 % de ses PV. | pve_extra_pool |
| embuscade | Embuscade | 1 | uncommon | EARTH | La prochaine Spéciale inflige +50 % de dégâts si elle frappe dans le dos. | pve_extra_pool |
| focalisation | Focalisation | 1 | uncommon | LIGHTNING | La prochaine Spéciale inflige +15 % de dégâts et ignore la Garde de la cible. | pve_extra_pool |
| elan_devastateur | Élan Dévastateur | 2 | uncommon | FIRE | La prochaine Spéciale pousse 1 case de plus et ses collisions infligent +50 % de dégâts. | pve_extra_pool |
| etreinte_venimeuse | Étreinte Venimeuse | 2 | rare | PLANT | La prochaine Spéciale inflige Empoisonné 2 tours et Affaibli 2 tours. | pve_extra_pool |
| rage_de_ruche | Rage de Ruche | 2 | rare | FIRE | La prochaine Spéciale inflige +60 % de dégâts. | pve_extra_pool |
| placeholder | Carte à définir | 0 |  |  | Carte de test : sans effet, injouable. |  |
