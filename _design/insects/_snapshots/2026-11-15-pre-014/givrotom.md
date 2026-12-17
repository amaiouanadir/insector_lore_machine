# Givrotom → Givrotomex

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

## Evolution: Givrotomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt. There is no winter left to sleep through, so its cocoon is never allowed to finish.
  - *After the Turning:* the last spring. It sleeps its full winter, and wakes with wings.
- **Visual change:**
  - Major: small frosted wings unfold from the back, replacing the bare caterpillar back. This is a **planned metamorphosis exception** (DA §11): new rig and skeleton, kept recognisable through eyes, bristle pattern and palette.
  - Secondary: the bristle coat becomes longer and layered with frost; the cocoon-silk spinnerets, behind the head, grow into a visible pair of silk-glands.
- **Kit change:** SA3 *Frost Veil*: a whole line sheltered at once, with a second skin of ice.

## Model (approved: tripo_export/givrotom/)
Described from the team's integration notes (commit fe14b9f2 and the Tripo guide §15); **checked on the front view** (2026-11-07); the back and side views (wings, held tools) are not checked yet.

| Field | On the model |
|---|---|
| Silhouette | Stocky humanoid caterpillar |
| Species markers | Fur body (one fur material); a ruff collar and a tail, both animated; white locks on the crest; antennae |
| Emblematic organ or object | Clawed paws (`frost_paws`), rigid; no separate tool |
| Palette | Cream-white fur over a dark navy body, a glowing cyan spiral on the belly: close to the brief, navy in place of brown-black |
| Signature effect | *Cocon* and *Voile de givre* put one shell around each ally |
| Against the brief | Matches: upright, squat, furry, no tool. The "tail" stands for the rear hair tuft |

New title: **Gardien du Duvet** for both forms (was *Chenille du Givre* / *Papillon des Neiges*). **Open point:** the evolved title no longer says moth, and Givrotomex borrows the caterpillar model. Our evolution (the caterpillar becomes the snow moth) needs the team's view: keep it for a later evolved model, or drop it? The old caterpillar is kept for the PvE (`monster_givrotom`).

The evolved form borrows the base model (`model_from` in the data); no separate evolved model yet.

## Attacks
Current mechanics are kept (checked against V6 data, `_current-kits.md`). Attack names the team already gave in V6 are kept; generic names ("Attaque de base") get a proposal. Any mechanical change is marked **[PROPOSAL]** with its reason. No numbers change.

| Slot | Current (data) | Name (EN / FR) | In the story | Mechanic |
|---|---|---|---|---|
| Basic | Attaque de base | Bristle Flick / Coup de poil | A shake of its frosted coat | Range 1–2, diagonal allowed |
| SA1 | Cocon de givre | Frost Cocoon / Cocon de givre (kept) | It wraps an ally in a shelter of silk and ice | Range 0–3, ally or self, Unmovable 2 |
| SA2 | Tempête de flocons | Snow Shake / Secousse de neige | It shakes the snow off its coat over the enemy | Area, range 1–3, Weak 1 |
| SA3 (evolved) | Voile de givre | Frost Veil / Voile de givre (kept) | A whole line sheltered at once | Area, range 0–3, ally or self, Unmovable 2, Tenacity 1 |
| Passive | Duvet isolant | Insulating Fur / Duvet isolant (kept) | Thick bristles keep the heat out of the cold, and out of the fire | Immune to Burn |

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
