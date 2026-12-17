# Sanguitom → Sanguitomex

_WIND · Physical · The Wetlands · Autumn · Real species: common house mosquito (*Culex pipiens*), female · Title: *Danseuse du Crépuscule* · Model: TO GUIDE · **New (2026-11-10), accepted by the team 2026-11-21 (review R4)**_
<!-- model: guide -->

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

## Evolution: Sanguitomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt: a thirst that grows with every sip. Sanguitomex heals more and needs more.
  - *After the Turning:* in season, the autumn sleep: she hides, lives on nectar and fat, and drinks from no one until spring.
- **Visual change:**
  - Major: the needle-rapier grows long and fine, and the abdomen fills with a soft ruby glow when she drinks.
  - Secondary: the wings gain a pale scale fringe; the striped legs grow longer and thinner.
- **Kit change:** Skill 3 *Essaim du crépuscule*: the evening swarm falls on the enemy, and every bite heals her.

## Modelling brief (for the art team)
Model = TO GUIDE (DA v0.3). New insect requested by the team (Hamza, 2026-11-10): a mosquito with a lifesteal mechanic.

| Field | Proposal |
|---|---|
| Emotional promise | A charming, dangerous dancer; the friend who always takes the last bite |
| Silhouette | Very slim and tall, on long thin striped legs; narrow body; two long narrow wings; a slim abdomen. Readable as a solid shadow: a thin dancer with a long needle |
| 3 species markers | Two narrow scaled wings plus two tiny balancing knobs behind them (halteres); long thin legs with pale bands; lightly feathered antennae (the female's thin ones, not the male's bushy plumes) |
| Emblematic organ or object | A separate **needle-rapier** held in the hand: the proboscis made into a tool, so the face has no mouthpart (DA). The abdomen glows ruby when it drinks |
| Personality gesture | Idle: hovers a little, wings humming, shifting from foot to foot like a dancer. Small gesture: spins the rapier and salutes, then winks |
| Palette | Dominant dusk brown-tan; secondary pale cream bands (legs, abdomen); accent soft ruby glow (abdomen when it drinks), never blood-red drops |
| Evolution promise | A thin ruby line along the abdomen on the base form |
| Closest approved model | **Sillatom** for the slim, light duelist on long legs (the damselfly); **Aerotom** for the WIND finish, the narrow wings and the held weapon |

**Anatomy lock**
| Field | Base | Evolved |
|---|---|---|
| Body type | Biped | Biped |
| Arms / legs | 2 / 2 | 2 / 2 |
| Antennae | 2, thin, lightly feathered | 2, same |
| Wings | 1 per side, narrow and scaled (true flies have 2 wings), plus 2 small halteres | 1 per side, longer, pale scale fringe |
| Abdomen | Rear, slim, banded | Rear, same, ruby glow |
| Weapon or tool (separate) | Needle-rapier (the proboscis as a tool) | Same, longer and finer |
| Specific don'ts | **No proboscis on the face** (no mouth, DA); no blood drops, no gore; no bushy male antennae; the rapier must not read as a syringe | No extra wings; no blood |

**Views to deliver** (same as `nadir/tripo_export/`): front (avant), back (dos), left (gauche), right (droite), plus the needle-rapier alone.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

### Concept from the team (Hamza, 2026-11-17)
File: `concept-art/sanguitom_concept_hamza_2026-11-17.jpg`. A dark red and cream mosquito holding a rapier (confirmed: a rapier, not a dagger), long thin legs, one pair of pink-veined wings.
- **Kept:** the rapier, the slim silhouette, **one pair of wings** (right for a mosquito, a true fly).
- **To fix (review D7, accepted):** **no proboscis on the face**: the long needle on the head goes, the rapier is the proboscis.
- **To fix (biology):** two **thin** antennae; the feathery plumes of the concept are the male's, and only the female drinks.
- **To discuss:** the palette reads Fire or blood; the Wind palette of the DA is sage grey, cream and copper, with the ruby as an accent only. Feet in chitin, not high heels. Proportions: Hamza can adjust them in the game; the DA asks for noble, restrained champions.

## Skills (V8)
**[PROPOSAL]** for a new insect, in the V8 shape. **Leech** is the only way for a skill to give HP back in combat (V8). Sanguitom is built on it; it is not hers alone: Hamza (K1) sees it in other kits too, for example Plant insectoms that drink sap, as long as it stays coherent. The former *Borrowed Life* (allies heal) is dropped: in V8 only the caster may leech. No numbers yet.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Needle / Aiguille | Lv 1 | A quick prick, and she is already gone | Plain Wind hit, melee, diagonals allowed, marks the cell |
| 1 | Sip / Piqûre | Lv 1 | She drinks a little from the wound | Damage, melee, **leech** (`leech_fraction`, exists in V8: she regains part of the HP really taken) |
| 2 | Evening Dance / Danse du soir | Lv 10 · recharge 1 | She darts in on the evening air | Charge 1 cell, damage, leech |
| 3 | Dusk Swarm / Essaim du crépuscule | Lv 20 (evolved) · recharge 1 | The whole evening swarm falls at once | Cross area, damage, leech on every target hit |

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
