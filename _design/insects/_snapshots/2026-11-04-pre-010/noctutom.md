# Noctutom → Noctutomex

_WIND · Controller · The Frost Remnant · Autumn · Real species: Bogong moth (*Agrotis infusa*) · Model: TO GUIDE_
<!-- model: guide -->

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
- **Kit change:** SA3 *Whirl of the Lost Heading*: the whole field spins to face the wrong way.

## Modelling brief (for the art team)
Follows DA v0.3. Model = TO GUIDE.
| Field | Proposal |
|---|---|
| Emotional promise | Dreamy guide; calm, quietly sad |
| Silhouette | Soft triangle: broad folded wings tapering to a pointed tail, head slightly raised |
| 3 species markers | Feathery antennae; broad dark-brown wings with two pale spots; furry thorax |
| Emblematic organ or object | The painted wing spots (organ, no separate tool) |
| Personality gesture | Idle: tilts its head up, as if reading the sky. Small gesture: taps one antenna to the other |
| Palette | Dark brown / moonlit cream / pale teal accent |
| Evolution promise | The two faint pale spots already on the base wings |
| Closest approved model | Phyllatom: slim, elegant build with wings hanging like blades (broad folded moth wings instead); Herbatom for the soft, leafy-furry surface; same finish and scale. |

**Anatomy lock**
| Field | Base | Evolved |
|---|---|---|
| Body type | Biped | Biped |
| Arms / legs | 2 / 2 | 2 / 2 |
| Antennae | 2, feathery, short | 2, feathery, longer |
| Wings | 1 per side, broad and simple (simplified: moths have 2 pairs) | 1 per side, wider, with a painted spot pattern |
| Abdomen | Rear, furry, short | Rear, same |
| Weapon or tool (separate) | None | None |
| Specific don'ts | No mouth; no proboscis drawn as a mouth; wings never form a cape | No wing lace; no lantern-like glow |

**Views to deliver** (same as `tripo_export/`): front (avant), back (dos), left (gauche), right (droite), plus the weapon or tool alone if any.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

## Attacks
Current mechanics are kept (checked against V6 data, `_current-kits.md`). Attack names the team already gave in V6 are kept; generic names ("Attaque de base") get a proposal. Any mechanical change is marked **[PROPOSAL]** with its reason. No numbers change.

| Slot | Current (data) | Name (EN / FR) | In the story | Mechanic |
|---|---|---|---|---|
| Basic | Attaque de base | Wing Flick / Battement d'aile | A flick of a wing | Range 1–2, diagonal allowed |
| SA1 | Reflet aveuglant | Dazzling Glint / Reflet aveuglant (kept) | A flash that makes the enemy look away | Range 1–3, free target, forces facing AWAY |
| SA2 | Échange aérien | Wingswap / Échange d'ailes | Trades places with an ally in a flicker | Range 1–3, free target, ally, swap |
| SA3 (evolved) | Tourbillon | Whirl of the Lost Heading / Tourbillon du cap perdu | The field spins so everyone loses their direction | Area, range 1–3, forces facing FLIP |
| Passive | Regard des ocelles | Heading Sense / Sens du cap (**[PROPOSAL]** rename) | It always knows which way it is facing, so nothing gets behind it | No back; never takes a Back Attack |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Bogong moths migrate up to about 965 km each way, from lowland breeding grounds to the Australian Alps in spring and back in autumn.
  - A 2018 study found they combine Earth's magnetic field with visual landmarks; a later study (2025) suggests stars as well.
  - In summer they aestivate in cool caves and crevices, in dense groups (up to about 17,000 per square metre), without feeding.
  - Wingspan 40–50 mm, dark brown with two pale wing spots. Listed Endangered by IUCN (2021).
  - Source: Wikipedia, *Bogong moth* (fetched 2026-11-01).
- **Dropped:** the "eyespots" explanation for the no-back passive. The source describes light wing spots, not eyespots, and no verified sense of all-round vision. The passive is kept in mechanics and re-explained as a navigator's sense of heading (lore), hence the **[PROPOSAL]** rename (name only, no mechanics).
- **Synergy hints (Phase 3):** Wingswap and facing-flip set up Aerotom and Fulgitom for Back Attacks; the no-back passive suits a front-line support role.
- **Fragment ideas (Phase 5):**
  - Tome entry (L4): "Left the cave alone. Has not said where the others are."
  - Card flavor (L2): "It always knows which way is home."
- **Open questions:** does the cave of sleeping moths appear as an Ice or Desert event? WIND needs a visual (VFX) in the Long Summer.
