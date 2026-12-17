# Filatom
_LIGHTNING · Controller · The Deep · Summer · Real species: dwarf spider (*Erigone atra*), a ballooning money spider · Title: *Tisseuse d'Orage* · Model: DONE (2026-11-17) · **New (2026-11-10), accepted by the team 2026-11-21 (review R3)**_
<!-- model: done -->

> **Verb:** ties the enemy to her own steps, and stuns it with the storm.
> **Pitch:** the little weaver who flies on the storm, and never lets go of anyone.

## Story
- **Personality (3 words):** curious, clingy, fearless.
- **Who they are (≤80 words):** the smallest of the Deep, and the only one who has flown. Filatom climbs a grass stem, lifts her
  body to the sky and lets out a thread: the charged air of a storm carries her away. She always comes back, and she always
  ties a thread to whoever she is with, "so nobody gets lost". In a fight her threads pull the enemy along wherever she goes.
  She thinks it is a game. Most of the time, it is.
- **Motive:** keep everyone together, tied and found. **Fear:** a thread that goes slack; someone who flies off and never lands.
- **Relationships:**
  - **Cryotom:** the other weaver. Cryotom spins to keep the cold in; Filatom spins to keep friends close. They argue about silk like old aunts.
  - **Tectotom:** carries her on its back through the tunnels; she ties the tunnel crew together so no one falls behind.
  - **The Storm Lord:** his endless storms are what lift her. She loves the storm and does not know what it costs.

## Hidden truth (secret: never shown to players directly)
Young spiders used to balloon once, in autumn, on clear days when the air was charged just enough. Under the Long Summer the storms
never stop: every young spider who climbs a stem is lifted, and none of them comes down where it started. Filatom watched all her
siblings go. Spiders have eight legs: the Tome's scribes never gave them a page, so no one wrote down their names. She ties everyone
because no one ever tied her.

**If the Year turns:** the autumn flight, in season: one clear day, one thread, and a landing she chose.

## Model (approved: nadir/tripo_export/filatom/)
Checked on the front, back, left and pose views (2026-11-21). In the game since 2026-11-17 (rigged, 8 clips, painted VFX).

| Field | On the model |
|---|---|
| Silhouette | Slender and upright; a very large round abdomen low behind the hips; four extra legs spread from the back like curved, gold-tipped claws |
| Species markers | Eight limbs (2 arms, 2 legs, 4 back legs); no antennae; spinnerets glowing at the tip of the abdomen |
| Emblematic organ or object | The abdomen with its gold web pattern, and the glowing spinnerets; the threads are VFX. No separate tool |
| Palette | Deep violet and gold, with a pink-violet glow: matches the brief |
| Against the brief | **Kept as is by the team (meeting 2026-11-21):** the back legs stay spread with claws (not folded spines), the feet are high-heeled and read like a piece of armour, the proportions are marked. The butterfly is only in the pose illustration: in the game her hands rest on the abdomen |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Thread Tap / Fil d'appel | Lv 1 | A light tap; a thread stays behind on the mark | 13 dmg, melee, marks the cells hit |
| 1 | Dragline / Fil de traîne | Lv 1 | She throws a thread, keeps the end and reels the target in | 10 dmg, range 1–3, Pull 1, marks the cells hit |
| 2 | Static Snap / Claquement statique | Lv 10 · recharge 1 | The storm runs down the thread and snaps | 20 dmg, range 1–3, Paralysis 1, +25 % vs Slow, marks the cells hit |
| 3 | Gossamer Storm / Pluie de fils | Lv 20 · recharge 2 | A whole web of storm threads falls on everyone | 13 dmg, 3×3 area, range 1–3, Slow 2, Tied 1, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Spiders "balloon": they climb to a high point, raise the abdomen (tiptoe) and release silk threads that lift them into the air (Wikipedia *Ballooning (spider)*).
  - Spiders sense the atmosphere's electric field with their sensory hairs (trichobothria), and an electric field alone can make them take off, without wind (Morley & Robert, *Current Biology*, 2018). This is the real basis of a LIGHTNING spider.
  - Money spiders (Linyphiidae, e.g. *Erigone atra*) are small ground-dwellers and the most common balloonists; mass ballooning in autumn leaves fields covered in gossamer (Wikipedia *Linyphiidae*, *Gossamer*). Hook: the Deep (ground) and autumn memory.
  - Spiders are arachnids (8 legs, no antennae, pedipalps), not insects.
- **DA points for the team (review F6, F7):** 8 limbs vs the biped rule: proposal 2 arms + 2 legs + 4 folded back-spines (like the four-wing exception of Lustratom); no antennae (pedipalps instead).
- **Name:** *Filatom* from Latin *filum* / French *fil* (thread). Alternatives: *Aranetom*, *Erigotom*.
- **Faction:** the Deep (5 members, the smallest; walls, push and counters fit "forced movement"). Alternative: the Stokers (with the other LIGHTNING insects).
- **Synergy hints (Phase 3):** ties + push (Tectotom, Geotom): the tied enemy is dragged into the push; ties + counters (Arenatom). Bond idea: Filatom and Cryotom, "the two weavers".
- **Fragment ideas (Phase 5):**
  - Tome entry (L3): "There is no page for the eight-legged. Someone tied a thread to this one, so it would not be lost."
  - Card flavor (L2): "She'll let go when you're home. Not before." (43 chars)
- **Open questions:** the new "Tied" status (or reuse an existing one); faction; name.
