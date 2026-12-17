# Fulgitom → Fulgitomex

_LIGHTNING · Assassin · The Stokers · Summer · Real species: desert locust, solitary phase (*Schistocerca gregaria*) · Model: DONE (nadir/tripo_export/fulgitom/)_
<!-- model: done -->

> **Verb:** strikes fast, leaps in, strikes through.
> **Pitch:** the lone locust who refuses to join the swarm.

## Story
- **Personality (3 words):** aloof, swift, stubborn.
- **Who they are (≤80 words):** a loner in a loud world. Fulgitom is pale and sandy, quick to vanish, and most at ease at night when the road is quiet.
  The Stokers lend it work (a quick errand, a clean strike on a raider) and it takes the job and leaves before anyone can thank it.
  When the great swarms roll past, bright and humming, Fulgitom watches from a stalk of grass and does not join them. Nobody asks why.
- **Motive:** to stay itself. **Fear:** the crowd, and the pull it feels when others get close.
- **Relationships:**
  - **The Storm Lord:** the Prairie's locust swarm-lord, and everything Fulgitom is afraid of becoming. They are the same species.
  - **Aerotom:** another hunter who never misses; they respect each other from a distance.
  - **Capacitom:** the Stoker who keeps Fulgitom's tools charged and asks nothing in return.
  - **Indratom:** the golden beetle who calls the thunder; Fulgitom borrows its storm and keeps its distance.

## Hidden truth (secret: never shown to players directly)
In a locust, crowding changes the body: touching others tips a solitary into the gregarious, swarming form, with new colours and a new will. In a meadow
that never thins, with no winter to cull the young, crowding never stops. Every locust of Fulgitom's kin has already turned. Fulgitom is the last solitary in the Prairie,
and it stays alone on purpose, to keep a self. The Stokers lend it work because its strikes are clean and it is never part of the swarm they fear.

## Evolution: Fulgitomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* the pull of the swarm grows with every molt. Fulgitomex is faster and stronger and ever harder to keep apart.
  - *After the Turning:* with winter back, the crowd thins. Fulgitomex is a lone hunter again, by choice and not by fear.
- **Visual change:**
  - Major: the hind legs grow into long, sharply angled jumping limbs with a visible spring joint.
  - Secondary: the pale body gains fine indigo lines along the thorax; the antennae lengthen.
- **Kit change:** Skill 3 *Éclair traversant*: it moves so quickly that the storm only catches it on the far side of the target.

## Model (approved: nadir/tripo_export/fulgitom/)
Described from the views in `nadir/tripo_export/fulgitom/` (front, back, both sides, pose, wings; checked 2026-11-15).

| Field | On the model |
|---|---|
| Emotional promise | Elusive loner; a shadow you hope will notice you |
| Silhouette | Slim and long-limbed, crouched forward in the pose; a large saddle-shaped collar plate; long curved blades on the forearms; a long tapered abdomen behind |
| 3 species markers | The saddle plate behind the head (the locust's pronotum); short antennae, purple with gold bands and rounded tips; opaque olive-gold forewings (`ailes.png`), one per side, folded along the back |
| Emblematic organ or object | The forearm blades: gold crescents with a glowing spark, part of the arms (no separate weapon) |
| Personality gesture | Idle: crouched and still, antennae sweeping. Small gesture: steps back whenever someone steps closer |
| Palette | Dominant sand beige / secondary deep purple (joints, head stripe) / accent gold lightning marks and yellow eyes |
| How the story explains it | Sand colours of the solitary phase, never the swarm's yellow and black; the lightning is the summer storm it borrows |
| For the DA review | It wears an **olive cloth sash with a front flap**, and in the pose a **small pouch at the hip**: worn objects, against "no clothing or pseudo-clothing". Proposal: turn the sash into a band of chitin (as in Bombardotom's brief v2) and drop the pouch |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Quick Cut / Entaille vive (name proposed) | Lv 1 | A fast cut before anyone sees it | 20 dmg, melee, diagonals allowed, marks the cell |
| 1 | Lightning Thrust / Estoc fulgurant | Lv 1 | The summer storm's voice, in one straight line | 27 dmg, melee, diagonals allowed, +25 % vs Paralysis |
| 2 | Lightning Leap / Bond fulgurant | Lv 10 · recharge 1 | The jump, straight at the target | 27 dmg, range 1–3, straight lines only, charge 1 cell |
| 3 | Piercing Bolt / Éclair traversant | Lv 20 (evolved) · recharge 1 | The strike goes through and out the other side | 30 dmg, range 1–2 |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Locusts change between a solitary and a gregarious phase depending on crowding; hind-leg contact between crowded hoppers triggers the change. Solitary adults fly at night; gregarious adults fly by day in swarms. Gregarious hoppers turn yellow and black; solitary ones blend with vegetation. Source: Wikipedia, *Desert locust* (fetched 2026-11-01).
  - Dropped: serotonin as the trigger (not in the source fetched); "catapult jump" mechanism (not verified).
  - Lightning is not a locust trait: it is the summer storm's voice (roster note).
- **Kit check vs V6 data:** matches (HP 82, MV 4). Names are the team's; the older "Hind-Leg Leap" proposal is dropped.
- **Synergy hints (Phase 3):** Momentum with finishing blows; works well after Capacitom's paralysis. A "swarm" card family could punish Fulgitom, as thematic counter-play. **[PROPOSAL]**, not in the kit.
- **Fragment ideas (Phase 5):**
  - Tome entry (L1): "Does not travel with the others. Says they are 'too loud'."
  - Card flavor (L2): "Hold still. They hum when they pass."
- **Open questions:** does Fulgitom appear in the Storm Lord fight as an optional ally (story beat)? Blade or no blade, to decide with the art team.
