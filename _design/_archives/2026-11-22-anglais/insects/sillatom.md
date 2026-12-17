# Sillatom
_WATER · Physical · The Wetlands · Spring · Real species: azure damselfly (*Coenagrion puella*) · Model: DONE (nadir/tripo_export/sillatom/)_
<!-- model: done -->

> **Verb:** leaves a water double and trades places with it.
> **Pitch:** the duelist of reflections: you never know which one is real.

## Story
- **Personality (3 words):** restless, graceful, observant.
- **Who they are (≤80 words):** the Swordsman of Reflections: a tall, slim, bright-blue insect with a long jointed tail and a thin blue
  blade held low at its side. It spends its first years under the water and its adult days above it, and it never forgot either
  view. Wherever it steps, a copy of water is left behind, and it is hard to say which of the two is moving. It looks carefree.
  Watch long enough and you notice it keeps a count, always at the same hour.
- **Motive:** to keep dancing and never be pinned down. **Fear:** stillness; being the one that stops.
- **Relationships:**
  - **Aerotom** (Frost Remnant): its cousin, the dragonfly of the wind. Sillatom took the water, Aerotom took the sky, and they trade news by looking at each other across a pond.
  - **Pelagotom:** the still knight beneath its steps; they share a pond and almost never speak.
  - **The Chorus:** the evening song is the only music Sillatom has ever danced to, and it notices when the song drags.

## Hidden truth (secret: never shown to players directly)
For centuries Sillatom's kind have danced each evening to the Chorus's song, without knowing the choir was held there against its will.
It was the first to notice the song getting slower. Its steps have slowed with it, and so have its reflections: the water copy always
lags a half-beat behind. It thinks it is getting old. In truth it is the only creature on the water keeping the Chorus's tempo, and
when the song stops, its reflection will stop first.

**If the Year turns:** the dance ends with the tide, on its own beat. Sillatom becomes one body and one reflection, and floats and watches the sky.

## Model (approved: nadir/tripo_export/sillatom/)
| Field | On the model |
|---|---|
| Emotional promise | Proud, light-footed duelist; always in motion |
| Silhouette | Tall and slim; long head-to-toe line; long segmented tail-abdomen behind, nearly reaching the ground; thin blade held low |
| 3 species markers | Slender blue-and-white body; long segmented tail-abdomen; ball-tipped antennae (the damselfly's wing roots are not drawn) |
| Emblematic organ or object | A thin blue blade with a small gold ring at the hilt, held in one hand |
| Personality gesture | Idle: a slow half-turn on the spot, as if gliding on water. Small gesture: the blade tilts, as if testing a current |
| Palette | Dominant azure blue, secondary white and pale blue plates, accent gold ring on the hilt |
| How the story explains it | Azure blue is the pond's own colour; the tail is the long body it kept from its swimming years. The blade is a sliver of pond that holds an edge. Its wings stay folded and unseen, as damselflies hold them at rest |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Sword Stroke / Coup d'épée | Lv 1 | One quick pass at the edge of the dance | 17 dmg, melee, marks the cells hit |
| 1 | Water Thrust / Estoc aquatique | Lv 1 | A thrust along the blade's wet line that draws the foe in | 13 dmg, range 1–2, Pull 1, marks the cells hit |
| 2 | Fluid Swap / Permutation fluide | Lv 10 · recharge 1 | It and its reflection trade places | On an ally, range 1–8, swaps with its clone, extra action |
| 3 | Whirl of Reflections / Tourbillon des reflets | Lv 20 · recharge 2 | It spins and every reflection strikes | 20 dmg, the 8 cells around, on itself, Weak 1, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - *Coenagrion puella* is a slim blue damselfly with a long thin abdomen; it holds its wings folded along the body at rest. Larvae (nymphs) live in water for about a year. Source: [Wikipedia, Azure damselfly](https://en.wikipedia.org/wiki/Azure_damselfly) and [Damselfly](https://en.wikipedia.org/wiki/Damselfly).
  - Damselfly nymphs breathe with external gills at the tail (hedge: used only as a visual echo of the tail).
  - Damselflies and dragonflies are the order Odonata: real cousins (Aerotom link).
- **Model vs DA v0.3:** wings are not visible (fine: simple wings allowed, zero is simpler). The blade is a separate object, as asked. The body is very slender; the legs look heeled. No fix needed.
- **Reused from the retired Ondatom sheet:** personality, "above and below the water" motif, the Chorus tempo hidden truth, the dance and counting, Pelagotom link. Changed: species (whirligig beetle to damselfly), body, weapon (blade instead of fins), kit (clone and swap), Aerotom link.
- **Synergy hints (Phase 3):** the clone repeats attacks, so pair with anything that makes a single target fragile or weak; swap can pull allies out of danger lanes through its clone position; Pelagotom Guard behind it.
- **Fragment ideas (Phase 5):**
  - Tome entry (L2): "Dances every evening, always the same count. It says the song is getting slow."
  - Card flavor (L2): "Two of it. One of them is a half-beat late." (42 chars)
- **Open questions:** reveal the tempo thing in a Prairie event or only after the Turning? Does the "ally" target of Permutation fluide mean only the clone? (check with the code owner)
