# Tectotom → Tectotomex

_EARTH · Controller · The Deep · Autumn · Real species: mole cricket (*Gryllotalpa*), proposed from the views (was driver ant, *Dorylus*) · Model: DONE (2026-11)_
<!-- model: done -->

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
- **Kit change:** Skill 3 *Entrave* (Hobble): the column plants itself in the ground, like a bivouac, and the enemy cannot get past.

## Model (approved: nadir/tripo_export/tectotom/)
Described from the four views and the pose in `nadir/tripo_export/tectotom/` (2026-11-08).

| Field | On the model |
|---|---|
| Silhouette | Hunched, heavy and low: broad plated shoulders, short bent legs, the head pushed forward between the shoulders, a big striped abdomen behind. Reads as a solid dome with two shovels |
| Species markers | **Mole cricket**, not an ant: huge shovel forelegs (wide flat plates with a hexagon mark, dark digging claws); very long striped antennae swept back; layered overlapping back plates; a rounded, banded abdomen |
| Emblematic organ or object | The shovel forelegs (organ, no separate tool) |
| Palette | Dark red-brown body, tan and clay plates, amber stripes on the abdomen and antennae, glowing orange eyes: close to the brief (dark clay / rust / amber stripe) |
| Personality gesture | Pose: crouched forward on its shovels, ready to charge |
| Against the brief | **Different species.** The brief asked for a driver ant (narrow waist, elbowed antennae, flat soldier head plate, forward wedge). The views show a mole cricket: no ant waist, long straight antennae, digging forelegs. Kept: no mandibles, no separate tool, earth palette, heavy build |

**Open point for the team (review B10):** the real species of this sheet (driver ant) and its story (marching columns) do not match the views. Proposal: the sheet follows `nadir/tripo_export/` (mole cricket, *Gryllotalpa*); the verb "breaks formations" and the kit do not change; the story is rewritten as a digger that breaks through from below.

The evolved form (Tectotomex) has no separate model yet.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Vanguard Strike / Coup d'avant-garde **[proposed name]** | Lv 1 | A quick forearm jab at the front of the column | 13 dmg, melee, diagonals allowed, marks the cell |
| 1 | Shove / Poussée | Lv 1 | Whatever stands in its way is moved | 17 dmg, melee, diagonals allowed, Push |
| 2 | Fracture / Fracture | Lv 10 · recharge 1 | Hits where the line is thinnest | 13 dmg, melee, diagonals allowed, Push, Fragile 2 |
| 3 | Hobble / Entrave | Lv 20 (evolved) · recharge 1 | The column stops dead and the road is closed behind it | 20 dmg, cross area, range 1–3, Slow 1 |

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
- **Model (2026-11-08):** the views are now in `nadir/tripo_export/tectotom/` and show a mole cricket; the sheet's model section follows them. Old note (2026-11-07): the team integrated a new model in the game (commit 4f302652): a hunched humanoid **mole cricket** with shovel paws, not an ant. Its views are in `production/assets_src/019_controller_earth/concept/`, not in `nadir/tripo_export/tectotom/` (empty), so the model stays TO GUIDE here. If it is approved as is, the species and the story of this sheet must follow (a digger that went under the ground: it fits the Deep).
- **Open questions:** should Tectotom learn the tunnel truth in the Desert, and stop marching? Strong story beat, to confirm in Phase 5. The SA1 and the passive are both named "Poussée" in the data (same name, two roles): rename the passive?
