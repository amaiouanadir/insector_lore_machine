# Filatom → Filatomex

_LIGHTNING · Controller · The Deep · Summer · Real species: dwarf spider (*Erigone atra*), a ballooning money spider · Title: *Tisseuse d'Orage* · Model: TO GUIDE · **New (2026-11-10), accepted by the team 2026-11-21 (review R3)**_
<!-- model: guide -->

> **Verb:** ties the enemy to her own steps, and poisons it.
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

## Evolution: Filatomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt: threads that cannot be cut. Filatomex holds on even to those who want to leave.
  - *After the Turning:* the autumn flight, in season: one clear day, one thread, and a landing she chose.
- **Visual change:**
  - Major: the four folded back-spines (her other legs) open and carry a fan of glowing threads, the ballooning sail.
  - Secondary: the spinnerets at the tip of the abdomen glow brighter; the pale silk marks on the abdomen spread into a web pattern.
- **Kit change:** Skill 3 *Pluie de fils*: a whole web of storm threads falls on the enemy line.

## Modelling brief (for the art team)
Model = TO GUIDE (DA v0.3). New insect requested by the team (Hamza, 2026-11-10): a spider whose threads force targets to move with her.

| Field | Proposal |
|---|---|
| Emotional promise | A bright, fearless little friend; the one who holds your hand in the crowd |
| Silhouette | Small and light, upright; a large round abdomen behind; four thin spines folded along the back like closed fingers. Readable as a solid shadow: a small figure with a round back and a crown of spines |
| 3 species markers | Glossy round abdomen with spinnerets at the tip; the four extra legs as folded back-spines (8 limbs in all); two short pedipalps beside the face (no antennae: spiders have none) |
| Emblematic organ or object | The spinnerets and the thread they let out (organ, no separate tool): a glowing thread trailing from the abdomen tip |
| Personality gesture | Idle: tugs gently on an invisible thread and smiles with her eyes. Small gesture: lifts the abdomen to the sky, testing the air (the ballooning "tiptoe") |
| Palette | **Dominant deep violet; secondary gold** (web pattern on the abdomen, joints); accent storm yellow on the threads and spinnerets, with a violet venom sheen (team choice, 2026-11-21: violet goes with her poison) |
| Evolution promise | The tips of the four back-spines carry tiny glowing beads, the start of the sail |
| Closest approved model | **Cryotom** for the silk organs read as body (not tools); **Cindertom** for the small, bright, round-backed silhouette and scale |

**Anatomy lock**
| Field | Base | Evolved |
|---|---|---|
| Body type | Biped | Biped |
| Arms / legs | 2 / 2, plus 4 folded back-spines (the other legs) | 2 / 2, the 4 spines open |
| Antennae | 0: two short pedipalps beside the face instead | 0, same |
| Wings | 0 | 0 (the thread sail is VFX) |
| Abdomen | Rear, large and round, spinnerets at the tip | Rear, same, brighter spinnerets |
| Weapon or tool (separate) | None: the thread is the instrument | None |
| Specific don'ts | No fangs, no chelicerae, no mouth; no hairy "tarantula" look; the back-spines must not read as extra arms; no web worn like a cape | No asymmetric spines; the sail must stay a VFX, not a wing |

**Views to deliver** (same as `nadir/tripo_export/`): front (avant), back (dos), left (gauche), right (droite). No separate tool.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

### Concept from the team (Hamza, 2026-11-17)
File: `concept-art/filatom_concept_hamza_2026-11-17.jpg`. A violet and gold spider: a large round abdomen with a gold web pattern, glowing threads, four extra legs on the back. The team likes the violet (Saad: "violet goes well with poison").
- **Kept:** the palette, the abdomen and its web pattern, the threads, 2 arms and 2 legs, no antennae, no mouth.
- **To fix (review D6, accepted):** fold the four back legs into **spines along the back**; in the concept they are spread and clawed, so she reads with 8 limbs.
- **To fix (DA):** no butterfly in the hand (a thread or a small arc tells her kit); feet in chitin, not high heels.

## Skills (V8)
**[PROPOSAL]** for a new insect, in the V8 shape: three skills use mechanics that already exist (Pull, Poison, Paralysis, Slow); Hamza wants poison too (R3); only skill 3 needs a new status. No numbers yet.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Thread Tap / Fil d'appel | Lv 1 | A light tap; a thread stays behind on the mark | Plain Lightning hit, melee, marks the cell (skill 0 carries no other effect in V8) |
| 1 | Dragline / Fil de traîne | Lv 1 | She throws a thread, keeps the end and reels the target in | Damage, range 1–3, **Pull** 1 (exists in V8) |
| 2 | Venom Snap / Morsure statique | Lv 10 · recharge 1 | The storm runs down the thread, and the venom with it | Damage, range 1–3, **Poison 2** and Paralysis 1 (real spider venom paralyses prey) |
| 3 | Gossamer Storm / Pluie de fils | Lv 20 (evolved) · recharge 1 | The sail opens and the threads fall on everyone | 3×3 area, small damage, Slow 1 and **new status "Tied"**: until its next turn, every tied enemy moves the same way and the same distance as Filatom (the team's idea; needs code) |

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
