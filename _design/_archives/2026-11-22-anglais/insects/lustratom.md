# Lustratom
_WATER · Support · The Wetlands · Spring · Real species: mayfly (Ephemeroptera) · Model: DONE (2026-11)_
<!-- model: done -->

> **Verb:** cleans what is poisoned.
> **Pitch:** the purifier: where it lives, the water is clean.

## Story
- **Personality (3 words):** tender, hurried, luminous.
- **Who they are (≤80 words):** the Purifier of the Waters: a slender, pale insect with long trailing tail filaments, always a little too busy,
  as if it has somewhere to be by tonight. It moves from pond to pond tidying: a poisoned puddle, a fouled spring, a friend's sickness. It does
  not eat or drink, and nobody has ever seen it rest. The Wetlands insects trust it completely, and it never says why it is in such a hurry.
  Where Lustratom stays for a while, the water turns clear as glass.
- **Motive:** to leave every water clean before the day ends. **Fear:** the day ending with something left undone.
- **Relationships:**
  - **Bullatom:** stores what Lustratom cleans. Two halves of one cup.
  - **Aerotom** (Frost Remnant): a dragonfly. Lustratom's years as a nymph were lived in water that dragonfly nymphs also hunt: old, wary neighbours.
  - **Sillatom:** the other flyer of the pond; it dances over the water Lustratom cleans, and never lands.
  - **The Guests:** Lustratom has never been offered honey. It has no way to take it.

## Hidden truth (secret: never shown to players directly)
A mayfly adult lives for a day, and its whole species rises together on one evening so no one dances alone. Under the Long Summer
there is no such evening: the nymphs wait years in the mud with no season to rise in. Lustratom is the one that rose anyway, alone.
Its clear water is not health. Nothing dies in it, so nothing decays in it: it is as spotless as the Empty City. It was not
born in a hurry. It is afraid of being the last one up.

**If the Year turns:** one perfect day, freely given. It rises with the whole swarm on a spring evening and dances at last.

## Model (approved: nadir/tripo_export/lustratom/)
Described from the team's integration notes (commits f290f2d2, a1759850, c6bf2c41, 06a051c6, the Tripo guide §14 and `nadir/tripo_export/lustratom/INSTRUCTIONS_CLAUDE_CODE_4_AILES.md`); **checked on all views** in `nadir/tripo_export/` (front 2026-11-07; back, sides and accessories 2026-11-08).

| Field | On the model |
|---|---|
| Silhouette | Tall humanoid mayfly with a scepter, legs close together, a narrow walk; scale 1.15 |
| Species markers | **Four wings** made in code: two large upper and two small lower, mirrored, hinged on the shoulder blades; two tail filaments; antennae |
| Emblematic organ or object | A separate scepter (`nadir/tripo_export/lustratom/07_SCEPTRE_SEUL.png`): a pale shaft, a cream-gold leaf-shaped head with a cyan crystal, a cyan ribbon, a crystal at the foot |
| Palette | Body in the concept colours: royal blue darkened towards navy, capped whites, glowing cyan (eyes, chest, spirals, abdomen, crystals), glossy finish. Wings: pearl / glacier / turquoise with painted veins and a thin black outline |
| Against the brief | **Four wings instead of one per side**: the team's wing order says so explicitly (it overrides the sheet). The palette is darker than the brief (pearl white / pale aqua) |

Model vs DA v0.3 (record only): the rig notes animate a **skirt** (*jupe*). The side view confirms flared hip plates on a rounded banded abdomen, not a skirt; two long tail filaments trail behind. The four wings are a separate reference (`lustratom_4_ailes_reference.png`: two large upper, two small lower, pale blue to turquoise with white veins). The old eight-legged model is kept for the PvE (`monster_lustratom`).

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Reed Tap / Touche du roseau *(name proposed)* | Lv 1 | A light touch of the reed | 13 dmg, range 1–2, marks the cells hit |
| 1 | Clean Pour / Eau purifiante | Lv 1 | A cup of clean water poured over a friend: it washes the ailments off and steadies them | On itself or an ally, range 0–3, Tenacity 1, cleanses |
| 2 | Rising Tide / Marée vive | Lv 10 · recharge 1 | A quick surge that stings the foes and tires them | 17 dmg, cross area, range 1–3, Weak 1, marks the cells hit |
| 3 | Purifying Jet / Jet purifiant | Lv 20 · recharge 2 | All the clean water it has ever made | 23 dmg, line of 4, range 1, then 17 on the next cells, strips buffs, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Adult mayflies have non-functional mouthparts and do not feed; adult lifespan is very short (some females under five minutes; commonly hours to a day or two). Source: [Wikipedia, Mayfly](https://en.wikipedia.org/wiki/Mayfly).
  - The aquatic nymph stage lasts months to years; nymph presence signals clean, well-oxygenated water (biomonitoring) (same source).
  - Populations often emerge all at once and males gather in swarms above the water for a courtship dance (same source).
  - The winged pre-adult stage (subimago) is a real extra molt (same source): possible future evolution link ("the second skin").
  - Dragonfly nymphs are aquatic predators of other insect larvae, including mayfly nymphs. Source: [Wikipedia, Dragonfly](https://en.wikipedia.org/wiki/Dragonfly).
  - **Dropped:** the exact tail count (2 vs 3 varies by species); 2 is a production choice for mirror cleanliness.
- **Reused from the previous sheet:** all lore, hidden truth, evolution, kit meanings. Updated: retired insect names replaced (Bullatom for Hydratom), Marsh Dragonfly link replaced by Aerotom, brief reformatted with closest approved model and views to deliver.
- **Synergy hints (Phase 3):** Cleanse and Poison immunity make it the Wetlands' answer to Herbatom's poison line, and a partner to Bullatom's currents.
- **Fragment ideas (Phase 5):**
  - Tome entry (L3): "Has no mouth. Has never once been hungry. Is always, somehow, in a hurry."
  - Card flavor (L2): "Nothing is rotting in its water. Isn't that strange?" (51 chars)
- **Open questions:** use the real "one evening, all together" mass emergence as the post-story swarm scene? Does the art team want the sceptre as a reed or a feather?
