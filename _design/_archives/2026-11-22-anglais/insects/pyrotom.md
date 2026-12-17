# Pyrotom
_FIRE · Physical · The Stokers · Summer · Real species: red fire ant (*Solenopsis invicta*) · Model: DONE (2026-11)_
<!-- model: done -->

> **Verb:** charges in and leaves the ground burning.
> **Pitch:** the proud front-line Stoker who would carry the Furnace on its back.

## Story
- **Personality (3 words):** proud, loyal, tireless.
- **Who they are (≤80 words):** the Stokers' champion. Pyrotom carries embers south, to the Furnace, in long glowing columns, and never once complains.
  It believes in the old stories: the cold was cruel, it took the weak and the young, and the Furnace keeps everyone safe from it.
  Ask it why it fights and it will say, without a pause: "So no one is ever cold again."
- **Motive:** keep the hearth burning and protect its colony. **Fear:** stillness, and the cold it has only heard of.
- **Relationships:**
  - **Cindertom:** a younger Stoker Pyrotom watches over like a big sibling.
  - **Jabatom:** the Furnace's ring champion; Pyrotom walks beside it on the road and keeps its embers topped up, and the two trade friendly punches.
  - **Givrotom and the Frost Remnant:** Pyrotom distrusts them as "gloomy" and doesn't know why it feels sorry for them.
  - **The Ember Scarabs:** the haulers it marches with on the road to the Furnace.

## Hidden truth (secret: never shown to players directly)
Pyrotom's colony was the first to accept a Guest's gift: a honey that turns larvae into soldiers in a single season. Every Pyrotom alive
was raised for the Furnace and has never lived a winter. The heat it carries keeps winter locked in ice and keeps the Guests alive.
Real fire ants survive floods by linking into living rafts; Pyrotom's colony linked into a living road of embers.

**If the Year turns:** the Stokers become the hearth-keepers of the turning Year. Pyrotom guards a fire that is lit only when it's needed.

## Model (approved: nadir/tripo_export/pyrotom/)
Described from the team's integration notes (commit af2702b4); **checked on the front view** (2026-11-07); the back and side views (wings, held tools) are not checked yet.

| Field | On the model |
|---|---|
| Silhouette | Humanoid ant, crouched base pose (from `pose.png`) |
| Species markers | Elbowed antennae with red tips; a narrow ant waist; a glowing segmented abdomen |
| Emblematic organ or object | **Lava gauntlets**, with fingers (`fists`); no separate weapon |
| Palette | Red and charcoal with glowing lava orange: matches the brief (brick red / charcoal / amber) |
| Signature effect | *Brasier*: embers, then columns of fire on the cross |
| Against the brief | Matches: gauntlets as the focal point, 3-part abdomen, no weapon |

Model vs DA v0.3: seen from the front, the lava gauntlets are part of its body (cracked chitin with lava), not worn gloves. Replaces the old pincer ant.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Gauntlet Jab / Coup de gantelet *(name proposed)* | Lv 1 | A short, hot punch | 20 dmg, melee, marks the cells hit |
| 1 | Blazing Strike / Frappe ardente | Lv 1 | The sting that gave the fire ant its name: the pain keeps burning | 17 dmg, melee, Burn 2, marks the cells hit |
| 2 | Charge / Charge | Lv 10 · recharge 1 | It charges like the whole ember column is behind it | 27 dmg, range 1–3, charge, marks the cells hit |
| 3 | Blaze / Brasier | Lv 20 · recharge 2 | Opens its vents and releases the Furnace's heat | 27 dmg, cross area, range 1–2, Burn 2, +25 % vs Burn, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Fire ants link their bodies into floating rafts during floods (Mlot, Tovey & Hu, *PNAS* 2011).
  - Their sting injects alkaloid venom (solenopsins) that causes a burning pain, hence the name.
  - Workers are wingless.
- **Kit check vs V6 data:** matches (HP 117, MV 2). Names Frappe ardente, Charge, Brasier, Cendres are the team's; the older proposed names (Fire Sting, Ember Column, Stoker's Blaze) are dropped. Old sheet said Cindertom: now Cindertom.
- **Synergy hints (Phase 3):**
  - A "raft" idea: bonus damage when adjacent to allies. **[PROPOSAL]**, not in the kit now.
  - Pairs with Cindertom's long burns and with fire-mark cards; shares Burn with Jabatom (who is immune to it).
- **Fragment ideas (Phase 5):**
  - Tome entry (L1): "Carried embers for three hundred days. Asked for nothing but more embers."
  - Card flavor (L2): "So no one is ever cold again."
- **Open questions:** should Pyrotom recognise Frimatom's song in the Ice region (story beat)?
