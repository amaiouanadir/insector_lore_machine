# Herbatom → Herbatomex

_PLANT · Controller · The Wetlands · Spring · Real species: weevil (Curculionidae) · Model: DONE (nadir/tripo_export/herbatom/)_
<!-- model: done -->

> **Verb:** brews rage for friends, poison for foes.
> **Pitch:** the herbalist whose remedies make friends furious and foes sick.

## Story
- **Personality (3 words):** fussy, generous, secretive.
- **Who they are (≤80 words):** the Herbalist of the Green Flask: a leafy green-and-cream weevil with a long curved snout, leaf-tipped
  antennae and a great green glass flask on its back, always bubbling. Satchels of dried herbs and a row of little vials hang at its
  side. It brews for anyone who asks, and every remedy is a bit stronger than you expected. Friends leave full of fight. Foes leave
  green in the face. It waves goodbye with a leaf.
- **Motive:** to find the one remedy that fixes everything. **Fear:** a patient who never comes back; an empty flask.
- **Relationships:**
  - **Lustratom:** the only one it cannot poison, and the one who quietly cleans up after its brews.
  - **Spinotom:** a bush that is not a bush; Herbatom has been trying to take a cutting for years.
  - **Phyllatom:** the leaf mantis uses its sticky sap. Herbatom sells it, and asks no questions.
  - **The Guests:** its best customers. They bring honey "for the flavour".

## Hidden truth (secret: never shown to players directly)
Herbatom's fury elixir has something sweet in it. A Guest once gave it the recipe as a gift: add a drop of honey, and the drinker
feels no fear and no tiredness, for a time. It works. It also hurries the drinker, and the drinker never quite stops. Herbatom
has never tasted its own brew, and does not know that the sweetness is why friends keep coming back.

## Evolution: Herbatomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt grows the flask and brews more, but every batch needs more honey, and the elixir is never done.
  - *After the Turning:* the honey is gone from the shelf. Herbatomex learns remedies that only heal, and brews them at the right season.
- **Visual change:**
  - Major: the flask grows a second glass chamber, a pollen globe above the first, so the back reads as a small greenhouse.
  - Secondary: the rostrum gains a fine leaf-veined pattern; the vials multiply from two to four in a mirrored pair.
- **Kit change:** Skill 3 *Nuée de pollen*: a swarm of pollen that slows and weakens foes while steadying allies.

## Model (approved: nadir/tripo_export/herbatom/)
| Field | On the model |
|---|---|
| Emotional promise | A friendly, slightly fussy village herbalist |
| Silhouette | Round and upright, topped by a big domed flask behind the head and two leaf-tipped antennae; long snout sweeps down in front like a hook |
| 3 species markers | Long curved rostrum (snout); antennae that rise from the snout and end in leaves; round weevil body with a plated back |
| Emblematic organ or object | The great green glass flask on the back; potion vials (green and red) at the side and satchels at the back |
| Personality gesture | Idle: the flask bubbles and the antenna leaves quiver. Small gesture: taps a vial against the ear and nods |
| Palette | Dominant leaf green, secondary cream and gold trim, accent brown leather and bright red-green vial glow |
| How the story explains it | The snout is the weevil's real tool: it samples and drills. The flask is its still. The satchels and vials are its trade, kept at its side so the herbs are always to hand |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Seed Flick / Graine lancée (name proposed) | Lv 1 | A seed flicked off the snout | 13 dmg, range 1–2, diagonals allowed, marks the cell |
| 1 | Fury Elixir / Élixir de fureur | Lv 1 | A vial of fury handed to whoever needs it | Range 0–3, Rage 1 |
| 2 | Toxic Decoction / Décoction toxique | Lv 10 · recharge 1 | A green brew flung onto a foe | 10 dmg, range 1–3, Poison 3, Weak 2 |
| 3 | Pollen Swarm / Nuée de pollen | Lv 20 (evolved) · recharge 1 | The flask opens and the pollen drifts out | 13 dmg, cross area, range 1–3, Slow 2, Fragile 2, allies hit: Tenacity 1 |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Weevils (Curculionidae) have a long rostrum with the mouthparts at the tip; females use it to bore holes in plants, seeds and nuts to lay eggs; larvae feed inside. Antennae are elbowed and clubbed, attached on the rostrum. Source: [Wikipedia, Weevil](https://en.wikipedia.org/wiki/Weevil).
  - Weevils are among the largest insect families; many are plant specialists (used as the "herbalist" hook).
- **Model vs DA v0.3:** belt, satchels and vials = accessories that read as pseudo-clothing; the leaf covering reads partly as leaf cloak; the flask is welded to the back (not separate); long snout hides any mouth (OK). Noted, model approved, not to fix.
- **Reused from the retired Phytotom sheet:** only the Wetlands plant-controller role and a Lustratom poison link. Everything else is new.
- **Synergy hints (Phase 3):** Rage on a heavy hitter (Jabatom, Pyrotom) with Curée; Poison and Weak set up the physical team; Lustratom's cleanse removes its allies' ailments after skill 3.
- **Fragment ideas (Phase 5):**
  - Tome entry (L4): "Its best remedy needs a drop of something sweet. It has never asked what."
  - Card flavor (L2): "Tastes a little sweet. Hits a little hard." (39 chars)
- **Open questions:** exact meaning of Rage (forced action) vs Fury: confirm wording with the code owner before player-facing text.
