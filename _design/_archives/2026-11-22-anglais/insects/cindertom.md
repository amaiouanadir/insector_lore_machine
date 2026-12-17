# Cindertom
_FIRE · Magical · The Stokers · Summer · Real species: seven-spot ladybird (*Coccinella septempunctata*) · Model: DONE (nadir/tripo_export/cindertom/)_
<!-- model: done -->

> **Verb:** rains fire from range with its scepter.
> **Pitch:** a bright little firecaster who has never once slept through a winter.

Note (2026-11): the team brought Cindertom back as the ladybird fire mage ("Mage Ardent"), with its old kit and *Météore* as its last skill. The kit below is the game data.

## Story
- **Personality (3 words):** bright, eager, restless.
- **Who they are (≤80 words):** the Stokers' favourite little one. Cindertom is red as a warning and cheerful as a lantern, and the children of the road
  ask it to light their evening fires. It carries a hearth-scepter topped with an orb: a Stoker tradition, in which one ember from the Furnace road
  is kept alive in the orb, so that every camp on the way lights from the same flame. Cindertom throws embers off it in high, pretty arcs
  and counts how many land where it meant them to.
- **Motive:** to be useful to the big Stokers and keep every hearth lit. **Fear:** being the one whose fire goes out. It never lets itself rest long enough to find out.
- **Relationships:**
  - **Pyrotom:** the big sibling who walks in front so Cindertom can throw from behind.
  - **Bombardotom:** the road's tinkerer, who keeps its scepter in repair and claims every repair makes it "louder".
  - **Jabatom:** the big ladybird from far away. Cindertom is the native one on this road, and it treats the newcomer as family; Jabatom is oddly careful around it.
  - **The Chorus:** the tired cicadas' evening song makes Cindertom oddly sleepy, and it does not understand why.

## Hidden truth (secret: never shown to players directly)
Real ladybirds spend the winter asleep in huddles, gathered by a shared scent. Cindertom's kind have not done so for centuries: the Guests' honey keeps
them awake and fed, so they burn on a constant low fever. Cindertom is too young to know sleep was ever theirs. It does not feel tired; it has forgotten what rest feels like.
Its bright red is a warning colour, and it has taken the warning for a boast. The scepter's ember is the same fever in an orb: it needs feeding, and it is fed with the same honey.

**If the Year turns:** the warmth that wakes the spring. Cindertom lights the first morning fires and then, at last, sleeps.

## Model (approved: nadir/tripo_export/cindertom/)
Described from the team's integration notes (commit b812c91e and follow-ups); **checked on all views** in `nadir/tripo_export/` (front 2026-11-07; back, sides and accessories 2026-11-08).

| Field | On the model |
|---|---|
| Emotional promise | An eager little caster; a lantern you want to protect |
| Silhouette | Small and slim; rigid red elytra; a scepter held in the right fist, gripped at mid-shaft |
| 3 species markers | Red elytra with black spots; short antennae; a small black cap over a pale face |
| Emblematic organ or object | One separate scepter topped with an orb (the cast point, `Socket_Orb`) |
| Personality gesture | Idle: holds the scepter upright, warming its free hand by the orb. Small gesture: tilts its head at distant sounds |
| Palette | Dominant red and black (elytra, cap) / secondary cream (face, arm sleeves) / accent amber-fire (orb) |
| Front view (2026-11-07) | Matches: red spotted elytra open around the body, gold accents, cream face and limbs. Scepter (`nadir/tripo_export/cindertom/sceptre/`): an amber orb held by red flame petals and gold claws, a brown shaft, a gold butt spike |
| How the story explains it | The scepter is the Stokers' hearth-scepter and its orb the kept ember; the elytra stay half-open so the heat can get out |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Ember Flick / Pichenette de braise *(name proposed)* | Lv 1 | A small spark thrown off the scepter | 17 dmg, range 1–2, marks the cells hit |
| 1 | Fireball / Boule de feu | Lv 1 | A ball of fire lobbed from the orb | 13 dmg, range 1–3, Burn 2, marks the cells hit |
| 2 | Kindling / Embrasement | Lv 10 · recharge 1 | Picks one target and sets it quietly, stubbornly alight | 23 dmg, cross area, range 1–3, marks the cells hit |
| 3 | Meteor / Météore | Lv 20 · recharge 2 | A stored afternoon, falling as a burning star far from its feet | 23 dmg, 3×3 area, range 2–4, Burn 2, +25 % vs Burn, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Seven spots: one at the join of the wing cases, three per side. The bold black-and-orange pattern is a warning (aposematic) colour. Adults gather in groups to overwinter, drawn by a pheromone. Source: Wikipedia, *Coccinella septempunctata* (fetched 2026-11-01, retired sheet).
  - Dropped: ladybird hind-wing details (not verified).
- **2026-11 team update:** Coccimage (working name) is now officially Cindertom, title "Mage Ardent", new Tripo model with a scepter (the old lava-crab model moved to the PvE monster `monster_cindertom`).
  The old `nadir/tripo_export/cocci_mage/` view is superseded by `nadir/tripo_export/cindertom/`. The kit is the V5 Cindertom kit with Météore moved back from Bombardotom. Our earlier SA3 proposal (Warning Flash) is dropped.
- **Model vs DA v0.3 (record only):** the scepter is a separate tool (allowed). Elytra and cream sleeves: check on the views. The spot layout was not checked against the real 3 + 3 + 1 pattern.
- **Synergy hints (Phase 3, see 04-synergies):** Boule de feu's cross of Fire marks sets up the FIRE same-element chain (Pyrotom, Jabatom) and Vapeur for Water and Wind allies; Pyromane lengthens Combustion.
- **Fragment ideas (Phase 5):**
  - Tome entry (L1): "Counts every ember it throws. Has never missed a count."
  - Card flavor (L2): "What was it like, sleeping?"
  - Relic (L5, ≤140): "A small red husk, pressed flat between pages. Folded, as if for the cold."
- **Open questions:** should the Ice act show Cindertom meeting a sleeping ladybird huddle (a one-time event)? Does Jabatom ever learn that its line replaced Cindertom's?
