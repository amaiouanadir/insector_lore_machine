# Noctutom → Noctutomex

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

## Evolution: Noctutomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt. It begins a migration with nowhere to go and flies in circles around the cave.
  - *After the Turning:* the long autumn flight home, with the last of the cave behind it.
- **Visual change:**
  - Major: the wings widen and take a bold, painted pair of eye-like spots and dark bands (texture only, no extra geometry).
  - Secondary: feathered antennae in mirror; a slightly taller, more upright stance, like a navigator at a helm.
- **Kit change:** Skill 3 *Lost Heading* (**[PROPOSAL]** rename of *Tourbillon*): the whole field spins to face the wrong way.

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
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Wing Flick / Battement d'aile (name proposed) | Lv 1 | A flick of a wing | 13 dmg, range 1–2, diagonals allowed, marks the cell |
| 1 | Blinding Glint / Reflet aveuglant | Lv 1 | A flash of wing scales in the eyes: the enemy turns away | 13 dmg, range 1–3, turns the target around |
| 2 | Wingswap / Échange aérien | Lv 10 · recharge 1 | Trades places with an ally in a flicker | On an ally, range 1–3, swaps with an ally |
| 3 | Whirl / Tourbillon | Lv 20 (evolved) · recharge 1 | The field spins and everyone loses their direction | 13 dmg, cross area, range 1–3, turns the target around |

**For the team:** skills 1 and 3 both turn targets around, as the Tourbillon reaction of a Wind mark already does; skill 3 also shares the name *Tourbillon*. Our earlier kit proposal (review B7) is superseded by V8 and kept in the snapshot.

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
