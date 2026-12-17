# Current kits (generated from balance/insectors_v1.json — data snapshot, not authoritative)

> **2026-11-10 (team: Hamza):** insects will no longer have passives; passives move to equippable items found during runs (one slot for now). The Passive lines below are the current data, kept until the rework. Arenatom becomes a scorpion (kit to adapt). Filatom and Sanguitom are new and not in the data yet.

## Geotom → Geotomex  (`tank_earth`)
- Gardien de Terre · EARTH · tank · size M→? · HP 148 · MV 1
- Basic: **Attaque de base** 14dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Poussée tellurique** 17dmg r1-1 CARDINAL_SINGLE PUSH1
- SA2: **Coup de bouclier** 20dmg r1-1 DIAGONAL_ALLOWED
- SA3 (evolved): **Séisme** 34dmg r0-1 AOE
- Passive: **Poussée**: Son attaque simple repousse la cible d'une case (jamais lors d'un Contre).
- Evolved extra keys: ['model_from']

## Pelagotom → Pelagotomex  (`tank_water`)
- Chevalier des Marées · WATER · tank · size M→? · HP 133 · MV 2
- Basic: **Coup de bouclier** 11dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Estoc du gardien** 12dmg r1-1 DIAGONAL_ALLOWED grants_guard=True
- SA2: **Brume protectrice** -dmg r0-3 AOE deals_damage=False target_team=ALLY_OR_SELF heal_fraction=0.1 shield_fraction=0.08 cleanse=True
- SA3 (evolved): **Consécration** 20dmg r0-0 AOE ally_heal_fraction=0.08 ally_heal_tiers=[[30, 0.1]] self_status_effects=[{'id': 'unmovable', 'duration_owner_turns': 1}] vfx=consecration
- Passive: **Poussée**: Son attaque simple repousse la cible d'une case (jamais lors d'un Contre).

## Pyrotom → Pyrotomex  (`phys_fire`)
- Fourmi Guerrière Ardente · FIRE · physical · size M→? · HP 117 · MV 2
- Basic: **Attaque de base** 15dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Frappe ardente** 19dmg r1-1 DIAGONAL_ALLOWED +burn(2)
- SA2: **Charge** 27dmg r1-3 CARDINAL_SINGLE CHARGE1 self_collision=True
- SA3 (evolved): **Brasier** 38dmg r1-2 AOE vfx=brasier
- Passive: **Cendres**: Quand il met une unité KO, une marque Feu apparaît sur sa case.

## Jabatom → Jabatomex  (`brawler_fire`)
- Coccinelle Pugiliste · FIRE · physical · size M→? · HP 122 · MV 2
- Basic: **Coup de poing** 16dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Un-deux** 10dmg r1-1 CARDINAL_SINGLE hits=2 force_facing=FLIP
- SA2: **Uppercut** 21dmg r1-1 AOE PUSH1 aoe_ring_damage=14 aoe_ring_damage_tiers=[[10, 17], [20, 23], [30, 32]] aoe_line=2
- SA3 (evolved): **Poing du volcan** 36dmg r1-1 AOE PUSH1 +burn(2) aoe_ring_damage=24 aoe_ring_damage_tiers=[[30, 32]] aoe_line=4
- Passive: **Poings de braise**: Immunisé à la Brûlure. Ses coups ignorent la réduction de la Garde.
- Evolved extra keys: ['model_from']

## Cindertom → Cindertomex  (`mage_fire`)
- Mage Ardent · FIRE · magical · size M→? · HP 86 · MV 2
- Basic: **Attaque de base** 13dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Boule de feu** 16dmg r1-3 AOE vfx=fireball
- SA2: **Embrasement** 24dmg r1-3 FREE_TARGET +burn(3) vfx=embrasement
- SA3 (evolved): **Météore** 34dmg r2-4 AOE vfx=meteor
- Passive: **Pyromane**: Les Brûlures qu'il inflige durent 1 tour de plus.
- Evolved extra keys: ['model_from']

## Fulgitom → Fulgitomex  (`assassin_lightning`)
- Criquet Lame-éclair · LIGHTNING · assassin · size M→? · HP 82 · MV 4
- Basic: **Attaque de base** 14dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Estoc fulgurant** 19dmg r1-1 DIAGONAL_ALLOWED
- SA2: **Bond fulgurant** 26dmg r1-3 CARDINAL_SINGLE CHARGE1
- SA3 (evolved): **Éclair traversant** 37dmg r1-2 FREE_TARGET
- Passive: **Élan**: S'il met une unité KO, son déplacement redevient disponible ce tour-là.

## Tectotom → Tectotomex  (`controller_earth`)
- Briseur de Rangs · EARTH · controller · size M→? · HP 112 · MV 2
- Basic: **Attaque de base** 10dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Poussée** 12dmg r1-1 DIAGONAL_ALLOWED PUSH1 vfx=earth_shove
- SA2: **Fracture** 12dmg r1-1 DIAGONAL_ALLOWED +fragile(1) vfx=earth_fracture
- SA3 (evolved): **Entrave** 23dmg r1-3 AOE +slow(1) vfx=earth_snare
- Passive: **Poussée**: Son attaque simple repousse la cible d'une case (jamais lors d'un Contre).
- Evolved extra keys: ['model_from']

## Sillatom → Sillatomex  (`phys_water`)
- Épéiste des Reflets · WATER · physical · size M→? · HP 114 · MV 2
- Basic: **Coup d'épée** 12dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Estoc aquatique** 16dmg r1-2 CARDINAL_SINGLE
- SA2: **Permutation fluide** -dmg r1-8 FREE_TARGET deals_damage=False target_team=ALLY swap_clone=True clone_damage_bonus=0.25 extra_action=True
- SA3 (evolved): **Tourbillon des reflets** 16dmg r0-0 AOE
- Passive: **Double d'eau**: Quand il se déplace, un clone d'eau (10 % de ses PV max) apparaît sur sa case de départ et remplace l'ancien. Le clone répète ses attaques sur la même cible s'il le peut.
- Evolved extra keys: ['model_from']

## Bullatom → Bullatomex  (`healer_water`)
- Porteuse d'Eau · WATER · healer · size M→? · HP 98 · MV 3
- Basic: **Attaque de base** 8dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Source de vie** -dmg r0-3 FREE_TARGET deals_damage=False target_team=ALLY_OR_SELF heal_fraction=0.25
- SA2: **Courant porteur** -dmg r0-3 AOE deals_damage=False target_team=ALLY_OR_SELF heal_fraction=0.1
- SA3 (evolved): **Grande marée** -dmg r0-3 AOE deals_damage=False target_team=ALLY_OR_SELF heal_fraction=0.15 cleanse=True
- Passive: **Rosée**: Au début de son tour propriétaire, les alliés adjacents regagnent 3 % de leurs PV max.
- Evolved extra keys: ['model_from']

## Lustratom → Lustratomex  (`support_water`)
- Purificateur des Eaux · WATER · support · size M→? · HP 117 · MV 2
- Basic: **Attaque de base** 9dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Eau purifiante** -dmg r0-3 FREE_TARGET deals_damage=False target_team=ALLY_OR_SELF heal_fraction=0.15 cleanse=True vfx=purify
- SA2: **Marée vive** 12dmg r1-3 AOE ally_heal_fraction=0.05 ally_heal_tiers=[[20, 0.06], [30, 0.08]] vfx=living_tide
- SA3 (evolved): **Jet purifiant** 30dmg r1-3 FREE_TARGET vfx=purifying_jet
- Passive: **Eau claire**: Immunisé au Poison.
- Evolved extra keys: ['model_from']

## Herbatom → Herbatomex  (`controller_plant`)
- Herboriste de la Fiole Verte · PLANT · controller · size M→? · HP 118 · MV 2
- Basic: **Attaque de base** 9dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Élixir de fureur** -dmg r0-3 FREE_TARGET +rage(1) deals_damage=False target_team=ANY vfx=elixir
- SA2: **Décoction toxique** 10dmg r1-3 FREE_TARGET +poison(3) +weak(2) vfx=toxin
- SA3 (evolved): **Nuée de pollen** 15dmg r1-3 AOE +slow(2) +fragile(2) ally_heal_fraction=0.08 ally_status_effects=[{'id': 'tenacity', 'duration_owner_turns': 1}] vfx=pollen
- Passive: **Curée**: Quand une unité qu'il a enragée met un ennemi KO avec son action forcée, elle gagne Fureur (+25 % de dégâts) jusqu'à la fin de son prochain tour.

## Aerotom → Aerotomex  (`assassin_flying`)
- Lancier des Vents · WIND · assassin · size M→? · HP 76 · MV 4
- Basic: **Attaque de base** 10dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Rafale** 13dmg r1-1 DIAGONAL_ALLOWED vfx=wind_flurry
- SA2: **Piqué** 18dmg r1-3 CARDINAL_SINGLE CHARGE1 vfx=wind_dive
- SA3 (evolved): **Bourrasque finale** 25dmg r1-3 DIAGONAL_ALLOWED PUSH1 vfx=final_gust
- Passive: **Plume légère**: Ne subit aucun dégât de collision.
- Evolved extra keys: ['model_from']

## Cryotom → Cryotomex  (`mage_ice`)
- Tisseuse de Givre · ICE · magical · size M→? · HP 90 · MV 2
- Basic: **Attaque de base** 12dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Fil de givre** 16dmg r1-3 FREE_TARGET +slow(1) vfx=thread
- SA2: **Toile entravante** 18dmg r1-3 AOE +slow(1) vfx=web
- SA3 (evolved): **Blizzard arachnide** 22dmg r1-3 AOE +slow(1) vfx=blizzard
- Passive: **Toile persistante**: Les marques Glace qu'elle pose durent 1 tour de plus (jusqu'à la fin de son prochain tour).
- Evolved extra keys: ['model_from']

## Capacitom → Capacitomex  (`controller_lightning`)
- Accumulateur de Foudre · LIGHTNING · controller · size M→? · HP 100 · MV 2
- Basic: **Attaque de base** 10dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Arc en chaîne** 6dmg r1-3 FREE_TARGET hits=3
- SA2: **Décharge paralysante** 14dmg r1-3 FREE_TARGET +paralysis(1)
- SA3 (evolved): **Surtension** 20dmg r1-3 AOE +weak(2)
- Passive: **Dynamo**: Quand il paralyse un ennemi, son équipe regagne 1 mana (une fois par tour, jamais au-delà des cristaux).

## Lignotom → Lignotomex  (`tank_plant`)
- Gardien du Sous-bois · PLANT · tank · size M→? · HP 140 · MV 1
- Basic: **Attaque de base** 11dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Écorce protectrice** -dmg r0-3 FREE_TARGET deals_damage=False target_team=ALLY_OR_SELF shield_fraction=0.15 vfx=bark
- SA2: **Rempart végétal** -dmg r0-3 AOE deals_damage=False target_team=ALLY_OR_SELF shield_fraction=0.1 vfx=bark
- SA3 (evolved): **Prison de ronces** 18dmg r1-1 DIAGONAL_ALLOWED +stun(1)
- Passive: **Poussée**: Son attaque simple repousse la cible d'une case (jamais lors d'un Contre).
- Evolved extra keys: ['model_from']

## Arenatom → Arenatomex  (`phys_earth`)
- Riposteur des Dunes · EARTH · physical · size M→? · HP 120 · MV 2
- Basic: **Attaque de base** 12dmg r1-1 DIAGONAL_ALLOWED +weak(1)
- SA1: **Frappe en garde** 16dmg r1-1 DIAGONAL_ALLOWED grants_guard=True
- SA2: **Dard sablonneux** 14dmg r1-1 DIAGONAL_ALLOWED +slow(1)
- SA3 (evolved): **Tempête de sable** 20dmg r1-3 AOE +weak(2)
- Passive: **Riposte en garde**: En Garde, il contre aussi une attaque simple tirée de 2 cases.

## Noctutom → Noctutomex  (`controller_flying`)
- Veilleur des Brumes · WIND · controller · size M→? · HP 95 · MV 3
- Basic: **Attaque de base** 9dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Reflet aveuglant** 10dmg r1-3 FREE_TARGET force_facing=FLIP vfx=glare
- SA2: **Échange aérien** -dmg r1-3 FREE_TARGET deals_damage=False target_team=ALLY swap_ally=True vfx=feathers
- SA3 (evolved): **Tourbillon** 18dmg r1-3 AOE force_facing=FLIP vfx=whirlwind
- Passive: **Regard des ocelles**: Ses ocelles surveillent toutes les directions : elle n'a pas de dos et ne subit jamais de Back Attack.
- Evolved extra keys: ['model_from']

## Frimatom → Frimatomex  (`controller_ice`)
- Mage du Givre · ICE · controller · size M→? · HP 92 · MV 2
- Basic: **Attaque de base** 9dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Chant du frimas** 10dmg r1-3 FREE_TARGET mana_tax=1 vfx=frost_song
- SA2: **Souffle polaire** 14dmg r1-3 AOE +slow(1) vfx=polar_breath
- SA3 (evolved): **Hiver prolongé** 18dmg r1-3 AOE +slow(1) mana_tax=1 vfx=long_winter
- Passive: **Veille**: Si elle n'a pas bougé de son tour, la portée de ses attaques augmente de 1.
- Evolved extra keys: ['model_from']

## Bombardotom → Bombardotomex  (`bomber_fire`)
- Artificier de Braise · FIRE · controller · size M→? · HP 88 · MV 2
- Basic: **Attaque de base** 12dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Jet bouillant** 16dmg r1-3 FREE_TARGET +burn(2)
- SA2: **Charge creuse** 12dmg r1-3 FREE_TARGET +fragile(2)
- SA3 (evolved): **Nuage de cendres** 14dmg r1-3 AOE +burn(2) +slow(1)
- Passive: **Butin**: Une fois par tour, quand son coup direct met une unité KO, son équipe pioche 1 carte.
- Evolved extra keys: ['model_from']

## Termitom → Termitomex  (`builder_earth`)
- Bâtisseur de Termitières · EARTH · controller · size M→? · HP 125 · MV 1
- Basic: **Attaque de base** 10dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Dresser une termitière** -dmg r1-3 AOE deals_damage=False target_team=ENEMY place_walls=True
- SA2: **Éboulement** 14dmg r1-3 AOE place_walls=True
- SA3 (evolved): **Termitière géante** 18dmg r1-3 AOE place_walls=True
- Passive: **Galeries**: Elle traverse les murs de son équipe (sans pouvoir s'y arrêter).

## Givrotom → Givrotomex  (`support_ice`)
- Gardien du Duvet · ICE · support · size M→? · HP 100 · MV 2
- Basic: **Attaque de base** 8dmg r1-2 DIAGONAL_ALLOWED
- SA1: **Cocon de givre** -dmg r0-3 FREE_TARGET +unmovable(2) deals_damage=False target_team=ALLY_OR_SELF vfx=frost_cocoon
- SA2: **Tempête de flocons** 11dmg r1-3 AOE +weak(1) vfx=snow_flurry
- SA3 (evolved): **Voile de givre** -dmg r0-3 AOE +unmovable(2) +tenacity(1) deals_damage=False target_team=ALLY_OR_SELF vfx=frost_veil
- Passive: **Duvet isolant**: Immunisée à la Brûlure (les autres statuts restent possibles).
- Evolved extra keys: ['model_from']

## Spinotom → Spinotomex  (`phys_plant`)
- Cuirassé des Frondaisons · PLANT · physical · size M→? · HP 125 · MV 1
- Basic: **Attaque de base** 15dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Griffes d'artichaut** 20dmg r1-1 DIAGONAL_ALLOWED PUSH1 vfx=artichoke_claws
- SA2: **Hérissement** -dmg r0-0 AOE +poison(1) +fragile(1) deals_damage=False target_team=ENEMY self_status_effects=[{'id': 'unmovable', 'duration_owner_turns': 2}, {'id': 'tenacity', 'duration_owner_turns': 1}] vfx=bristle
- SA3 (evolved): **Avalanche de feuilles** 30dmg r2-4 AOE PUSH1 aoe_ring_damage=20 aoe_ring_damage_tiers=[[30, 28]] physical_direction_mode=RADIAL vfx=leaf_avalanche
- Passive: **Carapace d'épines**: Un ennemi qui le frappe au corps à corps, depuis une case adjacente, subit des dégâts fixes (jamais lors d'un Contre).

## Phyllatom → Phyllatomex  (`assassin_plant`)
- Faucheuse des Lames-Feuilles · PLANT · assassin · size M→? · HP 78 · MV 4
- Basic: **Coup de lame** 13dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Double fauche** 10dmg r1-1 DIAGONAL_ALLOWED hits=2
- SA2: **Sève collante** 12dmg r1-1 DIAGONAL_ALLOWED +poison(2) +slow(1) vfx=sap
- SA3 (evolved): **Valse des lames-feuilles** 26dmg r0-0 AOE vfx=leaf_waltz
- Passive: **Affût**: Ses attaques dans le dos empoisonnent aussi la cible (Poison, 1 tour).

## Indratom → Indratomex  (`phys_lightning`)
- Lucane Fendeur d'Orage · LIGHTNING · physical · size M→? · HP 125 · MV 2
- Basic: **Attaque de base** 14dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Pince-paratonnerre** 16dmg r1-1 DIAGONAL_ALLOWED +lightning_rod(2) bolt_damage=6 bolt_tiers=[[20, 8], [30, 10]]
- SA2: **Nuée d'orage** 8dmg r1-3 AOE +lightning_rod(1) +slow(1) bolt_damage=6 bolt_tiers=[[20, 8], [30, 10]] vfx=storm
- SA3 (evolved): **Tonnerre fendeur** 12dmg r1-3 AOE detonate_status=lightning_rod vfx=thunder
- Passive: **Surtension**: Le premier éclair de Paratonnerre de chaque tour rapporte 1 mana à son équipe (jamais au-delà de ses cristaux).

## Vespatom → Vespatomex  (`tank_wind`)
- Sentinelle de la Ruche · WIND · tank · size M→? · HP 128 · MV 2
- Basic: **Coup de lance** 11dmg r1-1 DIAGONAL_ALLOWED
- SA1: **Lance perçante** 14dmg r1-1 AOE aoe_ring_damage=9 aoe_ring_damage_tiers=[[10, 12], [20, 16], [30, 22]] aoe_line=3
- SA2: **Bouclier alvéolaire** -dmg r0-2 AOE deals_damage=False target_team=ALLY_OR_SELF shield_fraction=0.08
- SA3 (evolved): **Tourbillon de la ruche** 22dmg r0-0 AOE +slow(1)
- Passive: **Poussée**: Son attaque simple repousse la cible d'une case (jamais lors d'un Contre).
