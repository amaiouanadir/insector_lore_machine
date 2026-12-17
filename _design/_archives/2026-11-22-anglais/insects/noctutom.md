# Noctutom
_WIND · Controller · The Frost Remnant · Autumn · Real species: Bogong moth (*Agrotis infusa*) · Model: DONE (nadir/tripo_export/noctutom/)_
<!-- model: done -->

> **Verb:** blinds and swaps places.
> **Pitch:** the night traveller who still remembers the way home.

## Story
- **Personality (3 words):** dreamy, gentle, precise.
- **Who they are:** a soft brown moth who walks and flies in the dark, and glows a little in moonlight. Noctutom is the one you ask for directions,
  and it never gets them wrong. It moves between allies with a flicker, and no one ever sees it come or go. The Frost Remnant
  are called gloomy; Noctutom is not gloomy, only far away, as if still listening to a place that is not here.
- **Motive:** to find the way home. **Fear:** the dark with no stars and no direction in it.
- **Relationships:**
  - **Aerotom:** a fellow migrant; they fly the same lanes in silence.
  - **Frimatom:** Noctutom listens to its night song and says it reminds it of the evening.
  - **The Guests:** Noctutom has never trusted their lamps; a light that does not move is a bad guide.

## Hidden truth (secret: never shown to players directly)
Real Bogong moths migrate hundreds of kilometres to cool caves and gather there to wait out the summer. In the Long Summer, no autumn ever sends them home.
Every summer more of its kind fly in, and none fly out: the cave floor is deep with the ones who waited. Noctutom is the one that woke and left to look for the way back.
It knows where home is. It cannot go, because the wind that carries the moths never came.

**If the Year turns:** the long autumn flight home, with the last of the cave behind it.

## Model (approved: nadir/tripo_export/noctutom/)
Described from the team's integration notes (commit 17551982); **checked on the front view** (2026-11-07); the back and side views (wings, held tools) are not checked yet.

| Field | On the model |
|---|---|
| Emotional promise | Dreamy guide; calm, quietly sad |
| Silhouette | Upright moth with two broad wings and a fur collar; arms lowered, elbows bent |
| 3 species markers | Feathery antennae; broad wings; a furry collar on the thorax |
| Emblematic organ or object | The wings and the eyes (the flash of *Reflet aveuglant* comes from the eyes) |
| Personality gesture | Idle: tilts its head up, as if reading the sky. Small gesture: taps one antenna to the other |
| Palette | Warm brown, orange and cream with small teal accents (front view): warmer than the brief (dark brown / moonlit cream / pale teal) |
| How the story explains it | The fur keeps it warm on the cold cave nights it still dreams of; the hard shoulder and arm plates are the moth's own chitin, worn smooth by the long flights |

Model vs DA v0.3 (record only): shoulder plates, long arm plates and gloves are named in the rig notes. If they read as armour or gloves on the views, they count as pseudo-clothing (DA). Model approved; nothing to fix unless the team says so.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Dust Flick / Poudre d'aile *(name proposed)* | Lv 1 | A flick of a wing, and a puff of scales | 13 dmg, range 1–2, marks the cells hit |
| 1 | Blinding Glint / Reflet aveuglant | Lv 1 | A flash of wing scales in the eyes: the enemy turns away | 10 dmg, range 1–3, turns the target, marks the cells hit |
| 2 | Wingswap / Échange aérien | Lv 10 · recharge 1 | Trades places with an ally in a flicker | Range 1–3, swaps places |
| 3 | Whirl / Tourbillon | Lv 20 · recharge 2 | The field spins and everyone loses their direction | 17 dmg, cross area, range 1–3, turns the target, reads a Wind mark, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Bogong moths migrate up to about 965 km each way, from lowland breeding grounds to the Australian Alps in spring and back in autumn.
  - A 2018 study found they combine Earth's magnetic field with visual landmarks; a later study (2025) suggests stars as well.
  - In summer they aestivate in cool caves and crevices, in dense groups (up to about 17,000 per square metre), without feeding.
  - Wingspan 40–50 mm, dark brown with two pale wing spots. Listed Endangered by IUCN (2021).
  - Source: Wikipedia, *Bogong moth* (fetched 2026-11-01).
- **Dropped:** the "eyespots" explanation for the no-back passive. The source describes light wing spots, not eyespots, and no verified sense of all-round vision. The passive is kept in mechanics and re-explained as a navigator's sense of heading (lore), hence the **[PROPOSAL]** rename (name only, no mechanics).
- **Synergy hints (Phase 3, see 04-synergies):** Wingswap and Lost Heading set up Aerotom and Fulgitom for Back Attacks; Scale Dust's Numb joins the Long Frost (as the Doigts gourds reaction); its Wind marks prime the Tourbillon reaction for Lightning and Ice allies.
- **2026-11 team update:** new Tripo model (moth, feather antennae, wings, fur collar, 8 clips, VFX family "moth"); Reflet aveuglant changed from AWAY to FLIP; the team asked for a new kit (see [PROPOSAL] rows).
- **Fragment ideas (Phase 5):**
  - Tome entry (L4): "Left the cave alone. Has not said where the others are."
  - Card flavor (L2): "It always knows which way is home."
- **Open questions:** does the cave of sleeping moths appear as an Ice or Desert event? WIND needs a visual (VFX) in the Long Summer.
