# Tectotom → Tectotomex

_EARTH · Controller · The Deep · Autumn · Real species: driver ant (*Dorylus*) · Model: TO GUIDE_
<!-- model: guide -->

> **Verb:** breaks formations.
> **Pitch:** the column that clears the way so the others can dig.

## Story
- **Personality (3 words):** blunt, restless, loyal.
- **Who they are (≤80 words):** the Deep's vanguard. Tectotom marches in long, tight columns, and the columns do not turn for anything: a wall of
  enemies is a thing to get through. Behind the column the others dig in safely, and Tectotom is proud of that. It is loud, plainspoken and
  hates standing still. Ask what it is looking for and it says "the next road", and means it.
- **Motive:** open the road for the colony. **Fear:** stopping, and the silence after the column halts.
- **Relationships:**
  - **Termitom:** its opposite. Termitom builds a wall, Tectotom breaks one. They bicker like old neighbours and rely on each other.
  - **Geotom:** the anvil to its hammer. Tectotom pushes enemies into the line Geotom holds.
  - **Arenatom:** the counter-puncher behind the column. Tectotom shoves the enemy into Arenatom's reach.

## Hidden truth (secret: never shown to players directly)
Tectotom's columns cleared the long tunnels beneath the Desert, to escape the heat. After the Bargain, the Guests followed those
same tunnels and found them warm, stable and empty. Every Deep Nest the Guests will hide in after the Turning stands on a
road Tectotom opened. It has never been told, and it would not stop marching if it were.

## Evolution: Tectotomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt makes a march that cannot stop. Tectotomex advances even when the road has ended.
  - *After the Turning:* a column that knows when to rest. It halts at dusk and builds the colony's first autumn camp.
- **Visual change** (from the base model):
  - Major: the forearm chitin grows into long, curved blade-plates (organic, not weapons), the column-breaker's tools.
  - Secondary: a broader head plate and heavier neck; amber banding along the abdomen.
- **Kit change:** SA3 *Entrave* (Hobble): the column plants itself in the ground, like a bivouac, and the enemy cannot get past.

## Modelling brief (for the art team)
| Field | Proposal |
|---|---|
| Emotional promise | Loyal, impatient vanguard; a friend who is always already moving |
| Silhouette | Forward-leaning wedge: broad head and shoulders, long forearms, narrow waist, abdomen trailing behind. Readable as a solid shadow: an arrowhead pointing forward |
| 3 species markers | Elbowed antennae; the ant's narrow waist (petiole); a large, flat head plate (soldier caste) |
| Emblematic organ or object | Forearm chitin plates (curved, organic); no jaws, no separate tool |
| Personality gesture | Idle: marches in place, tapping the ground with its feet. Small gesture: stops, taps both antennae together, then moves on |
| Palette | Dominant dark clay / rust; secondary red-brown plates; accent amber stripe on the abdomen |
| Evolution promise | Small ridges along the base forearms announce the blade-plates |
| Closest approved model | **Bullatom** for the ant anatomy (narrow waist, plated body, hands near the chest) and **Arenatom** for scale, brown-orange earth finish and chunky clawed feet. Keep it clearly darker and more angular than Arenatom (no big cream abdomen) |

**Anatomy lock**
| Field | Base | Evolved |
|---|---|---|
| Body type | Biped | Biped |
| Arms / legs | 2 / 2 | 2 / 2 |
| Antennae | 2, elbowed, medium | 2, elbowed, longer |
| Wings | 0 | 0 |
| Abdomen | Rear, elongated, 4 visible segments | Rear, same, amber bands |
| Weapon or tool (separate) | None | None |
| Specific don'ts | **No mandibles**: driver-ant soldiers have big scissor jaws in nature, so the "soldier" feel is carried by a flat head plate and forearm chitin; no stinger tail | No asymmetric blades; no extra arm plates |

**Views to deliver** (same as `tripo_export/`): front (avant), back (dos), left (gauche), right (droite). No separate tool.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

## Attacks
Current mechanics are kept. Names the team gave are kept (English is a translation); generic names get a proposal. No numbers change.

| Slot | Current (data) | Name (EN / FR) | In the story | Mechanic |
|---|---|---|---|---|
| Basic | Attaque de base | Vanguard Strike / Coup d'avant-garde **[proposed name]** | A quick forearm jab at the front of the column | Melee, diagonal allowed |
| SA1 | Poussée | Push / Poussée | The column leans in and clears the cell | Melee, diagonal allowed, pushes 1 cell |
| SA2 | Fracture | Fracture / Fracture | Hits where the line is thinnest | Melee, diagonal allowed, applies Fragile (1) |
| SA3 (evolved) | Entrave | Hobble / Entrave | The column stops dead and the road is closed behind it | Area, range 1–3, damage, Slow (1) |
| Passive | Poussée | Shove / Poussée | Whatever stands in its way is moved | Basic attack pushes target 1 cell (never on a counter) |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Driver-ant colonies reach 20 million, march in columns, and larger soldiers flank the workers as sentries on a perimeter (Wikipedia *Dorylus*).
  - Colonies move between temporary underground bivouacs lasting days to ~3 months (same source).
  - Several species raid termite mounds (same source): a natural Tectotom/Termitom rivalry.
  - Workers and soldiers are blind; they communicate by pheromones (same source). Art keeps eyes (stylisation); Tome text can say "follows the scent, not the light".
  - Queens never grow wings (same source).
  - Soldiers carry large scissor-like mandibles: **removed from the art** per DA; replaced by flat head plate and forearm chitin.
- **Synergy hints (Phase 3):** Fragile + Poussée sets up big collisions; pairs with Geotom's line and Arenatom's counters.
- **Fragment ideas (Phase 5):**
  - Tome entry (L2): "Has never stopped for anything. Has never been told where the road leads."
  - Card flavor (L1): "Forward is a direction. It's the only one." (43 chars)
- **Model in progress (2026-11-07, not validated):** the team integrated a new model in the game (commit 4f302652): a hunched humanoid **mole cricket** with shovel paws, not an ant. Its views are in `production/assets_src/019_controller_earth/concept/`, not in `tripo_export/tectotom/` (empty), so the model stays TO GUIDE here. If it is approved as is, the species and the story of this sheet must follow (a digger that went under the ground: it fits the Deep).
- **Open questions:** should Tectotom learn the tunnel truth in the Desert, and stop marching? Strong story beat, to confirm in Phase 5. The SA1 and the passive are both named "Poussée" in the data (same name, two roles): rename the passive?
