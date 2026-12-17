# Vespatom
_WIND · Tank · The Frost Remnant **[PROPOSAL]** · Autumn · Real species **[PROPOSAL]**: European paper wasp (*Polistes dominula*) · Model: TO GUIDE (concept n°5 chosen, 2026-11-04)_
<!-- model: guide -->

> **Verb:** holds the line behind a bubble of air.
> **Pitch:** the last guard of a nest that was meant to empty itself every autumn.

Note (2026-11): new insect added by the team (`tank_wind`, n°63/64, "Sentinelle de la Ruche"), so the roster has three WIND insects. Species, faction and story are our proposal; the kit is the game data.

## Story
- **Personality (3 words):** steadfast, light, dutiful.
- **Who they are (≤80 words):** a slender wasp in pale armour who never seems to touch the ground. Vespatom walks in front, lance low, and when the blows come
  a bubble of still air closes around it and everyone it stands for. It speaks little and counts its charges at every halt. Strangers expect a wasp to sting;
  Vespatom only stands in the way, and does not move.
- **Motive:** to keep the sleepers safe until they can wake. **Fear:** a gap in the wall it did not see.
- **Relationships:**
  - **Givrotom:** the young one Vespatom watches over at camp; it tucks the caterpillar into the bubble first.
  - **Aerotom and Noctutom:** the other two of the wind. They wait for the autumn wind to leave; Vespatom waits for it so the sleepers can sleep.
  - **The Stokers:** wary. Its kind painted their nests against ants, and the Furnace's soldiers are ants.

## Hidden truth (secret: never shown to players directly)
Paper wasp nests are built for one year. At the end of summer the colony raises only males and future queens; the queens leave to winter together in a shelter, and the workers do not survive the winter.
Vespatom's sisters were the future queens. They found their shelter, huddled, and waited for a cold that never came: awake, unfed, unable to found a nest without a spring.
Vespatom was a worker. It was never meant to live past the autumn. It left the empty nest to stand guard over the huddle, and has stood there longer than any worker's life.

**If the Year turns:** the first cold comes; the queens sleep at last. Vespatom's whirl is the autumn wind that carries the season in, its last duty.

## Modelling brief (for the art team)
Model = TO GUIDE (DA v0.3). Hamza's sheet "flottant" (2026-11-04) shows five takes; the team (Saad) chose **n°5**: slender rather than bulky, which suits the lightness of air.
A tank does not have to be heavy: its weight is in the shield, not in the body.

| Field | Proposal |
|---|---|
| Emotional promise | The calm guard you hide behind; light, but it does not give |
| Silhouette | Tall, slender, slightly floating; long narrow wings raised behind; the lance held upright at its side (concept n°5) |
| 3 species markers | Narrow "wasp waist" between thorax and abdomen; black chevrons on a pale abdomen; long narrow wings folded lengthwise |
| Emblematic organ or object | One separate lance with a pale teal blade |
| Personality gesture | Idle: lance grounded, head turning slowly to watch both sides. Small gesture: a short wing flick that shakes off dust |
| Palette | Dominant cream-white / secondary gold-brown and black chevrons / accent pale teal (wind swirls, blade), as on concept n°5 |
| Closest approved model | **Aerotom** for the airy, light finish (same element); **Pelagotom** for a tank who guards with a weapon and a shield skill |

**Anatomy lock**
| Field | Base |
|---|---|
| Body type | Biped (floating stance allowed) |
| Arms / legs | 2 / 2 |
| Antennae | 2, long, slightly curved |
| Wings | 1 per side, long and narrow, translucent |
| Abdomen | Rear, pointed, black chevrons, no visible sting |
| Weapon or tool (separate) | Lance |
| Specific don'ts | No mouth, no mandibles; no visible sting (it guards, it does not sting); fur and wind ribbons must not read as a skirt or cape |

**Shield VFX (Saad's idea, for *Alvéole*, now Élytre on itself or one ally):** a bubble of air closes around Vespatom **and** each ally it shields, with a faint hexagonal pattern on the surface, like the cells of a paper comb.
The bubble pops in a puff of wind when the shield breaks.

**Views to deliver** (same as `nadir/tripo_export/`): front (avant), back (dos), left (gauche), right (droite), plus the lance alone.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Lance Strike / Coup de lance | Lv 1 | A short, hard thrust | 13 dmg, melee, marks the cells hit |
| 1 | Honeycomb Cell / Alvéole | Lv 1 · recharge 2 | A still bubble of air, patterned like paper cells | On itself or an ally, range 0–1, Élytre 1 |
| 2 | Piercing Lance / Lance perçante | Lv 10 · recharge 1 | One thrust that goes through a whole rank | 20 dmg, line of 3, range 1, then 13 on the next cells, marks the cells hit |
| 3 | Hive Whirl / Tourbillon de la ruche | Lv 20 · recharge 2 | It spins in place and the bubble becomes a gale | 17 dmg, 3×3 area, on itself, Push outward, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):** Wikipedia, *Polistes dominula* (fetched 2026-11-04).
  - Nests of paper and saliva, a single comb attached to a branch or a building.
  - Founded after winter by a single female or a small group; multi-foundress nests survive better.
  - In late summer the colony produces only males and future foundresses, then disperses. Most non-reproductive males and females do not survive winter; queens hibernate in groups (a hibernaculum), usually not on the old nest site.
  - Females rub their abdomen on the nest; the secretion repels ants.
  - Body yellow and black; females' wing length 8.5–12 mm.
  - Not used (not in the source): wing-fanning to cool the nest.
- **Model vs biology:** the concept is cream-white and teal (WIND palette), not yellow and black. The black chevrons are kept as the species marker.
- **Why the Frost Remnant [PROPOSAL]:** WIND insects are in that faction (bible §7), and its tragedy is about a winter that never comes. Alternative: the Wetlands (a guard of the meadow).
- **Name clash:** *Tourbillon de la ruche* is close to the **Tourbillon** mark reaction and Noctutom's *Tourbillon*. Proposal: keep this one (it is the newest and most specific) and rename Noctutom's SA3 (see its sheet).
- **"Ruche" in the title:** the data title says *hive*; in the story the "hive" Vespatom guards is the huddle of sleeping queens.
- **Synergy hints (Phase 3, see 04-synergies):** the Guard and Clear Water (area shield); the Mound (Poussée, and its Wind line makes pushes go 1 cell further); Wind marks prime the Tourbillon reaction for Lightning and Ice allies.
- **Fragment ideas (Phase 5):** see `07-fragments.md` (P-42, I-11, B-13).
- **Open questions:** species and faction (team review); does the huddle of sleeping queens appear in the Ice Spire (a non-hostile node, like Frimatom's refuge)?
