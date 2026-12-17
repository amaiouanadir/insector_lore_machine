# Givrotom
_ICE · Support · The Frost Remnant · Winter · Real species: Arctic woolly bear caterpillar (*Gynaephora groenlandica*) · Model: DONE (2026-11)_
<!-- model: done -->

> **Verb:** shelters allies in frost cocoons.
> **Pitch:** the caterpillar who froze winter after winter and woke every time.

## Story
- **Personality (3 words):** warm, stubborn, quiet.
- **Who they are:** a round, shaggy caterpillar covered in frosted bristles, a little too big and slow. Givrotom spends its days in the pale light with its face turned
  to the sun, and its nights wrapped around whoever is cold. It is the kind of friend who turns up with a blanket and no explanation.
  Other insects find the Frost Remnant gloomy; Givrotom is the exception that makes them reconsider. It says winter is not an enemy, "just a long sleep".
- **Motive:** to keep everyone warm enough to wake up. **Fear:** being the last one awake.
- **Relationships:**
  - **Frimatom:** its only friend; Givrotom found it in the snow and sheltered it without asking a single question.
  - **The Warden of Winter** (Ice boss): another woolly bear, frozen a hundred times. Givrotom calls it "the old one" and visits it.
  - **Pyrotom:** the Stoker who looks at Givrotom's cocoons as if it should know them.
  - **Cryotom:** the weaver whose silk shelter kept it alive in the frozen nest. Neither talks about that nest.

## Hidden truth (secret: never shown to players directly)
Givrotom grew up in the frozen nest the Warden sealed to starve a Guest. It was the youngest, tucked deep in a silk shelter, and it slept through the end.
It has frozen and thawed every winter since, and woken every time. It does not know the nest's ending. It only knows that the
elder who sealed the door is still standing there. Nobody has told it that it was sealed in too.

**If the Year turns:** the last spring. It sleeps its full winter, and wakes with wings.

## Model (approved: nadir/tripo_export/givrotom/)
Described from the team's integration notes (commit fe14b9f2 and the Tripo guide §15); **checked on the front view** (2026-11-07); the back and side views (wings, held tools) are not checked yet.

| Field | On the model |
|---|---|
| Silhouette | Stocky humanoid caterpillar |
| Species markers | Fur body (one fur material); a ruff collar and a tail, both animated; white locks on the crest; antennae |
| Emblematic organ or object | Clawed paws (`frost_paws`), rigid; no separate tool |
| Palette | Cream-white fur over a dark navy body, a glowing cyan spiral on the belly: close to the brief, navy in place of brown-black |
| Signature effect | *Cocon* and *Voile de givre* put one shell around each ally |
| Against the brief | Matches: upright, squat, furry, no tool. The "tail" stands for the rear hair tuft |

Title: **Gardien du Duvet** (was *Chenille du Givre*). **No evolution (team, 2026-11-21):** Givrotom stays a caterpillar for good, which its hidden truth already tells: the moth it should have become never comes under the Long Summer. The old caterpillar is kept for the PvE (`monster_givrotom`).

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Bristle Flick / Coup de poil *(name proposed)* | Lv 1 | A shake of its frosted coat | 10 dmg, range 1–2, marks the cells hit |
| 1 | Frost Cocoon / Cocon de givre | Lv 1 | It wraps an ally in a shelter of silk and ice | On itself or an ally, range 0–3, Unmovable 1, puts the ally in Repli |
| 2 | Snow Shake / Tempête de flocons | Lv 10 · recharge 1 | It shakes the snow off its coat over the enemy | 13 dmg, cross area, range 1–3, Slow 1, marks the cells hit |
| 3 | Frost Veil / Voile de givre | Lv 20 · recharge 2 | A whole line sheltered at once | Cross area, on itself or an ally, range 0–3, Unmovable 1, Tenacity 1, puts the ally in Repli |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Life cycle of about 7 years in the High Arctic (2–3 years in warmer alpine populations); almost all of it as a caterpillar. The older "14 years" figure is dropped as unverified.
  - Larvae overwinter in silk hibernacula, survive to about -70 °C, and make glycerol and betaine as antifreeze.
  - Densely hairy; they spend about 60% of their time basking facing the sun, which warms them by up to 20 °C.
  - Tachinid flies and an ichneumonid wasp kill many larvae; the hibernaculum is a barrier against them.
  - Source: Wikipedia, *Gynaephora groenlandica* (fetched 2026-11-01).
- **Synergy hints (Phase 3):** Unmovable and Tenacity protect Frimatom's "stand still" passive and Cryotom's marks; the Burn immunity is a quiet counter to Stoker teams.
- **Fragment ideas (Phase 5):**
  - Tome entry (L3): "Froze seven winters. Woke seven times. Asked no one why it was still here."
  - Card flavor (L2): "It always arrives with a blanket."
- **Open questions:** which team writes the Warden's link: sibling, parent, or the same individual? The metamorphosis exception needs an art/production decision.
