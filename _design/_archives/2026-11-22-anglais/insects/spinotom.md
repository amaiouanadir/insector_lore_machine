# Spinotom
_PLANT · Physical · The Wetlands · Spring · Real species: spiny leaf insect (*Extatosoma tiaratum*) · Model: DONE (nadir/tripo_export/spinatom/)_
<!-- model: done -->

> **Verb:** bristles: poisons and cracks whoever comes close.
> **Pitch:** looks like a bush. Is not a bush.

## Story
- **Personality (3 words):** still, patient, sudden.
- **Who they are (≤80 words):** the Armoured One of the Fronds: a round, squat green insect shingled in leaf plates tipped with golden
  thorns, with two leaf-shaped antennae that sway on their own in the breeze. Stand beside it and you take it for a shrub. It likes that.
  It never starts a fight; it waits, and whoever hits it finds out why the thorns are there. Afterwards it settles back and sways,
  as if nothing happened.
- **Motive:** to be left alone in a quiet spot, and to keep that spot safe. **Fear:** being seen; standing in the open with no leaves around.
- **Relationships:**
  - **Bullatom:** the ants carried Spinotom's eggs to their nest as if they were seeds, and her colony still keeps the habit.
  - **Phyllatom:** the other ambusher in the meadow. They never fight; each assumes the other is a plant.
  - **Herbatom:** the weevil keeps asking for a cutting. Spinotom keeps pretending to be a hedge.

## Hidden truth (secret: never shown to players directly)
Spinotom's kind are born to look like the dead leaves of autumn: brown, curled and fallen. In a year that no longer turns, no leaf
falls, so the leaf insects have been hiding among forever-green leaves for centuries and have never been brown. Spinotom's body keeps
waiting for a colour it has never seen. Its green is not camouflage. It is a held breath.

**If the Year turns:** the leaves fall and grow back. Spinotom turns russet for the first time, and drops a plate in autumn.

## Model (approved: nadir/tripo_export/spinatom/)
| Field | On the model |
|---|---|
| Emotional promise | A quiet ambusher; a friend who pretends to be furniture |
| Silhouette | Round, squat, wide-footed; the back is a stack of overlapping leaf plates forming a teardrop; round head with two tall leaf antennae; big artichoke-like forearms held out |
| 3 species markers | Leaf-shaped plates shingled along back and flanks; golden thorns on shoulders, back, forearms and feet; leaf-like antennae |
| Emblematic organ or object | The thorned leaf-plate shell and the artichoke fists (organic, no separate tool) |
| Personality gesture | Idle: sways gently side to side like foliage in a breeze. Small gesture: both leaf antennae lean the same way, listening |
| Palette | Dominant leaf green, secondary cream belly, accent golden thorns |
| How the story explains it | The plates are its camouflage and its guard, grown together. The thorns are what answers a blow. The artichoke fists are the one part it uses on purpose |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Thorn Strike / Coup d'épine *(name proposed)* | Lv 1 | A short swing of the thorned forearm | 20 dmg, melee, marks the cells hit |
| 1 | Artichoke Claws / Griffes d'artichaut | Lv 1 | A heavy cuff from the artichoke fist | 17 dmg, melee, Push 1, marks the cells hit |
| 2 | Bristling / Hérissement | Lv 10 · recharge 1 | Every plate lifts and every thorn points out | 13 dmg, the 4 cells around, on itself, Poison 2, self: Urticant 2, Unmovable 1, marks the cells hit |
| 3 | Leaf Avalanche / Avalanche de feuilles | Lv 20 · recharge 2 | The shell throws off a shower of leaves | 23 dmg, 3×3 area, range 2–4, ring 17, Push outward, Poison 2, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Adults hang in foliage with the abdomen curled over the back; colour varies from brown and green to cream. A threatened adult takes a "scorpion" posture, and the rear-leg spines can puncture skin. Source: [Wikipedia, Extatosoma tiaratum](https://en.wikipedia.org/wiki/Extatosoma_tiaratum).
  - Sways when disturbed or in wind (possible motion masquerade); newly hatched nymphs mimic ants; eggs carry a lipid layer that ants treat as food, so ants carry eggs into the nest (same source: Bullatom link).
  - Females are heavy-bodied with short wings that cannot fly (same source). Leaf-shaped antennae are an art licence.
- **Model vs DA v0.3:** fits. Plates are chitin, symmetrical; artichoke-like forearms and feet are heavy but 2 arms / 2 legs. The folder name is `spinatom` (typo).
- **Reused from the retired Phyllotom sheet:** the lore (looks like a bush, ant-carried eggs, born brown, hidden truth, evolution meaning, personality, gestures, the Grass-mantis idea now played by Phyllatom). Changed: the kit is now the V6 kit (thorn counter-damage), name, Bullatom and Herbatom links.
- **Synergy hints (Phase 3):** unmovable and Tenacity make it a front-line wall that punishes attackers; Poison and Fragile from Hérissement set up Phyllatom's back attacks; Pelagotom's Guard next to it.
- **Fragment ideas (Phase 5):**
  - Tome entry (L5): "Born to be brown. Has never once been brown."
  - Card flavor (L1): "That bush has been there all summer. Hasn't it?" (46 chars)
- **Open questions:** brown/autumn palette variant for the post-Turning state?
