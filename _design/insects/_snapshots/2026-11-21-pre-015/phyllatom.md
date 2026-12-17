# Phyllatom → Phyllatomex

_PLANT · Assassin · The Wetlands · Spring · Real species: ghost mantis (*Phyllocrania paradoxa*) · Model: DONE (nadir/tripo_export/phyllatom/)_
<!-- model: done -->

> **Verb:** cuts twice and poisons.
> **Pitch:** the dead leaf that waltzes: you never see it move.

## Story
- **Personality (3 words):** quiet, precise, hungry.
- **Who they are (≤80 words):** the Reaper of the Leaf Blades: a slim green mantis with a cream belly, thin legs and two long antennae
  curved like hairs. Its arms are great leaf-shaped blades edged in red, and more leaf-blades hang at its sides like folded wings. It
  stands so still among the leaves that scouts walk past it twice. Then it is behind you. It never raises its voice, and it always
  thanks the ones it spares.
- **Motive:** to eat well, once, and rest. **Fear:** being seen mid-step; the day it finally lays its eggs.
- **Relationships:**
  - **Spinotom:** the other ambusher in the meadow. They never fight; each assumes the other is a plant.
  - **Herbatom:** supplies the poison that coats its blades. They never discuss it.
  - **Sillatom:** a duelist of the pond; Phyllatom admires the footwork and says so, once a season.

## Hidden truth (secret: never shown to players directly)
A mantis of its kind is born in spring, hunts through summer, lays its egg case at the first frost and dies. The frost never came.
Its kind now lay their cases in the heat, and the young hatch at once, out of season, into the same summer. Phyllatom is the
one that would not: it carries its unlaid case inside, waiting for a frost, and has already lived longer than a mantis should. The red on its blades is not blood
and not paint: it is the colour of the autumn it was meant to have. Its hunger is not for food. It is for the end of the season.

## Evolution: Phyllatomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt grows its blades sharper, and its hunger never rests: each meal only makes it hungrier.
  - *After the Turning:* it hunts only what it needs. The frost comes, it lays the case at last, and the red on its blades fades to russet.
- **Visual change:**
  - Major: the leaf blades grow longer and broader, with a clearly layered second edge.
  - Secondary: the red edging gains a finer, sharper zigzag; the leaf pieces on its legs lengthen into longer, thinner blades.
- **Kit change:** Skill 3 *Valse des lames-feuilles*: it spins and every blade cuts at once.

## Model (approved: nadir/tripo_export/phyllatom/)
| Field | On the model |
|---|---|
| Emotional promise | Elegant, patient hunter; calm before the cut |
| Silhouette | Tall and slim; small head with two long thin antennae; two huge leaf blades at the arms, spread wide like blades of a fan; leaf-shaped plates down the legs |
| 3 species markers | Leaf-shaped scythe arms edged in red; leaf-like lobes on the body and legs; thin, long antennae |
| Emblematic organ or object | The leaf scythe-arms edged in red (organic, no separate tool) |
| Personality gesture | Idle: sways very slowly like a leaf on a thread. Small gesture: a blade lifts a hair and settles back |
| Palette | Dominant leaf green, secondary cream plates, accent red edging; dark clawed feet |
| How the story explains it | It looks like a leaf because it was born to be mistaken for one; the blades are its arms, grown into leaves. The red edge is the autumn colour it never got to show |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Blade Stroke / Coup de lame | Lv 1 | A single clean cut | 17 dmg, melee, diagonals allowed, marks the cell |
| 1 | Double Reap / Double fauche | Lv 1 | Both arms, one after the other | 2 hits of 13, melee, diagonals allowed, +25 % vs Poison |
| 2 | Sticky Sap / Sève collante | Lv 10 · recharge 1 | The blades come away wet with sap | 13 dmg, melee, diagonals allowed, Poison 2, Slow 1 |
| 3 | Leaf-Blade Waltz / Valse des lames-feuilles | Lv 20 (evolved) · recharge 1 | It spins; every leaf blade cuts | 20 dmg, the 8 cells around, on itself |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - *Phyllocrania paradoxa* (ghost mantis, leaf mantis) mimics a dead leaf, with a head cone and leaf-like lobes on the legs and body; it sways like a leaf in the wind. Source: [Wikipedia, Phyllocrania](https://en.wikipedia.org/wiki/Phyllocrania).
  - Mantises lay their eggs in an egg case (ootheca); in temperate species the adults die with the first frosts after laying (general mantis biology, Wikipedia, Mantis). The tropical ghost mantis may not die at frost: the autumn death is a lore hypothesis.
  - Mantises are ambush predators with raptorial forelegs (the blade arms).
- **Model vs DA v0.3:** the wings/blades hanging at the sides read like a cape or open leaves (DA: simple wings, no cape): noted, model approved. Fits otherwise; legs are thin.
- **Reused from the retired sheets:** the "looks like a plant" ambush motif and the Spinotom friendship (from Phyllotom). The species is a different insect. The hidden truth is new (the unlaid egg case).
- **Synergy hints (Phase 3):** with Spinotom's Poison and Fragile, back attacks hit hard; Herbatom's Weak reduces the target's return damage.
- **Fragment ideas (Phase 5):**
  - Tome entry (L4): "Never hurried. Never rested. Waits for a frost it has never seen."
  - Card flavor (L1): "Just a leaf, turning in the breeze. Wasn't it?" (46 chars)
- **Open questions:** keep the red edge as "autumn colour" lore or as a poison hint? Does the Tome mention the egg case before the Turning?
