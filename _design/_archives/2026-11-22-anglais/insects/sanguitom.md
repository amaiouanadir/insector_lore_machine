# Sanguitom
_WIND · Physical · The Wetlands · Autumn · Real species: common house mosquito (*Culex pipiens*), female · Title: *Danseuse du Crépuscule* · Model: DONE (2026-11-17) · **New (2026-11-10), accepted by the team 2026-11-21 (review R4)**_
<!-- model: done -->

> **Verb:** takes back in life what she gives in blows.
> **Pitch:** the evening dancer of the pond, who always borrows a little more than she returns.

## Story
- **Personality (3 words):** charming, hungry, quick.
- **Who they are (≤80 words):** every evening, over the still water of the Wetlands, Sanguitom dances in the swarm and sings on her
  wings: a high, thin note everyone knows. She is light, fast and funny, and she never stays in one place for long. In a fight she
  darts in, takes a sip and is gone, a little stronger each time. She says she only "borrows". The Wetlands love her, and keep
  a hand over their arm when she laughs.
- **Motive:** keep dancing; never be the one who weakens first. **Fear:** stillness; a cold evening with nothing to drink.
- **Relationships:**
  - **Lustratom:** they hatched in the same pond. The mayfly cleans the water; the mosquito's young need it still and warm. They love each other and do not agree on what water is for.
  - **Bullatom:** the living cistern refuses her a single drop, every time, politely.
  - **The Guests:** they also live from others. She has noticed, and she does not like to think about it.

## Hidden truth (secret: never shown to players directly)
Only the female mosquito drinks blood, and only to make her eggs. When the days shortened, her kind used to stop: in autumn she
would hide, live on nectar and her own fat, and sleep through winter without drinking from anyone. Under the Long Summer the days
never shorten. She never gets the signal to stop, so she never stops needing. She is not a Guest, but she understands them better
than anyone, and that is her secret.

**If the Year turns:** in season, the autumn sleep: she hides, lives on nectar and fat, and drinks from no one until spring.

## Model (approved: nadir/tripo_export/sanguitom/)
Checked on the front, back, left and pose views, and the rapier (2026-11-21). In the game since 2026-11-17 (rigged, 10 dance clips, painted VFX).

| Field | On the model |
|---|---|
| Silhouette | A tall, slender dancer; narrow waist; a tapered abdomen striped with glowing ruby; a cream collar of scales at the shoulders |
| Species markers | Long feathered antennae; a fine proboscis seen in profile; two clear wings (separate pack, folded in the back at rest); long thin legs |
| Emblematic organ or object | **The rapier, a separate prop** (`rapier/`): a thin ruby blade, a gold guard set with a ruby, a red grip |
| Palette | Dark crimson and ruby, with cream and gold accents |
| Against the brief | **Kept as is by the team (meeting 2026-11-21):** the feathered antennae and the proboscis stay, the feet are high-heeled and read like a piece of armour, the palette stays ruby. In the game the team already made the two antennae symmetric and cleared the proboscis (2026-11-17) |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Needle / Aiguille | Lv 1 | A quick prick, and she is already gone | 17 dmg, melee, marks the cells hit |
| 1 | Sip / Piqûre | Lv 1 | She drinks a little from the wound | 13 dmg, melee, leech 25 %, marks the cells hit |
| 2 | Evening Dance / Danse du soir | Lv 10 · recharge 1 | She darts in on the evening air | 23 dmg, range 1–3, charge, marks the cells hit |
| 3 | Dusk Swarm / Essaim du crépuscule | Lv 20 · recharge 2 | The whole evening swarm falls at once | 17 dmg, cross area, range 1–3, leech 25 %, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Only female mosquitoes take blood, which they need to produce eggs; males and females feed on nectar (Wikipedia *Mosquito*).
  - *Culex pipiens* females enter diapause in autumn, triggered by short days and cool temperatures: they stop taking blood, feed on sugar, build fat reserves and overwinter in shelters (Wikipedia *Culex pipiens*; Denlinger & Armbruster, *Annual Review of Entomology*, 2014). This is the core of the hidden truth.
  - Mosquito larvae live in still water (Wikipedia *Mosquito*): the Wetlands.
  - Males form mating swarms at dusk and find females by the sound of their wingbeat (Wikipedia *Mosquito*): the evening dance and the "note".
  - True flies (Diptera) have one pair of wings; the hind pair is reduced to halteres (Wikipedia *Halteres*).
- **DA point for the team (review F8):** the proboscis is a mouthpart: proposal, it becomes a separate needle-rapier, like Pelagotom's sword.
- **Name:** *Sanguitom* from Latin *sanguis* (blood). Alternatives: *Culextom*, *Anophetom*.
- **Faction:** the Wetlands (larvae in still water). Alternative: the Frost Remnant (with the other WIND insects).
- **Synergy hints (Phase 3):** lifesteal + marks; *Vie empruntée* with fast hitters (Jabatom, Aerotom). Bond idea: Sanguitom and Lustratom, "the same pond".
- **Fragment ideas (Phase 5):**
  - Tome entry (L3): "In autumn she used to sleep, and drink from no one. It has not been autumn for a long time."
  - Card flavor (L2): "Just a sip. Just one more." (26 chars)
- **Open questions:** the lifesteal rule (new in the data); faction; name; gore limits for the ruby glow.
