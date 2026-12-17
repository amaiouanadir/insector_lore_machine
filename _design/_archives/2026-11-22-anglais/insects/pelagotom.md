# Pelagotom
_WATER · Tank · The Wetlands · Spring · Real species: great diving beetle (*Dytiscus marginalis*) · Model: DONE (nadir/tripo_export/pelagotom/)_
<!-- model: done -->

> **Verb:** guards, then consecrates the ground around it.
> **Pitch:** the knight of the pond, with a sword of clear water.

## Story
- **Personality (3 words):** patient, dutiful, unhurried.
- **Who they are (≤80 words):** the Knight of the Tides: a broad blue-and-gold beetle who guards the edge of the still ponds and is never
  in a hurry. Its wing cases close over its back like a shell edged in gold, and two great curved horns rise from its head, high enough
  that the young ones can find their guard from across the water. It carries a shield for others and a sword of crystal water for
  the day it must. It rises to the surface at set moments, takes one slow breath, and goes back down.
- **Motive:** keep the pond still and safe, one more day. **Fear:** being kept above the water; a pond that dries from the edges inward.
- **Relationships:**
  - **Bullatom:** keeps the water Pelagotom guards. She stores, it guards.
  - **Sillatom:** dances on the surface above the spot where Pelagotom stands watch. Pelagotom has never once told it to be careful.
  - **Lustratom:** the mayfly tidies the pond; the knight makes sure nobody undoes it.

## Hidden truth (secret: never shown to players directly)
The pond's deepest layer is the last pocket of real cold in the Prairie: winter never reached it, and the Bargain never reached it
either. Guests cannot swim and will not come near. The crystal sword is a sliver of that deep water that still remembers ice, and the
knights of this line have carried it up and down for centuries without knowing why they keep going back down. They know only the rule:
*keep the deep, still and dark.*

**If the Year turns:** it rises for air when it wants. The pond ices over and thaws again, and the deep is no longer a secret.

## Model (approved: nadir/tripo_export/pelagotom/)
| Field | On the model |
|---|---|
| Emotional promise | The calm in the room; a reassuring guardian |
| Silhouette | Wide, heavy, planted. Broad shoulders, big domed shell on the back, two tall curved horns above the head, short sturdy legs |
| 3 species markers | Hard wing cases meeting in a clean seam, bordered in gold (the real Dytiscus trait); smooth oval, armoured body; flattened gold-tipped feet. The horns are art licence |
| Emblematic organ or object | A separate crystal sword that glows blue, plus a shield, both held in hand |
| Personality gesture | Idle: slow rise and fall of the shell, as if breathing. Small gesture: lifts the shield a hand's width, then lowers it |
| Palette | Dominant deep blue, secondary gold edging, cream underplates, black hands; accent glowing blue on the sword |
| How the story explains it | The gold edge is the pond-light caught on its shell. The shield is for the ones behind it; the sword is water from the deep, hardened into a blade. The horns are the guard's mark, tall like reeds so the pond can see where it stands |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Shield Bash / Coup de bouclier | Lv 1 | The shield swung into the foe | 13 dmg, melee, marks the cells hit |
| 1 | Guardian's Thrust / Estoc du gardien | Lv 1 | A short sword thrust that drives the foe back, then the shield comes up | 10 dmg, melee, Push 1, falls back (Repli), marks the cells hit |
| 2 | Sheltering Mist / Brume protectrice | Lv 10 · recharge 1 | Fine mist closes over its friends | Cross area, on itself or an ally, range 0–3, 10 carapace, cleanses |
| 3 | Consecration / Consécration | Lv 20 · recharge 2 | The sword is planted and the ground is made safe | 17 dmg, 3×3 area, on itself, Push outward, self: Unmovable 1, allies: Unmovable 1, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Great diving beetles collect air under their wing cases before diving; the store shrinks, so they surface regularly. Sources: [Wikipedia, Dytiscus marginalis](https://en.wikipedia.org/wiki/Dytiscus_marginalis); [Wikipedia, Dytiscidae](https://en.wikipedia.org/wiki/Dytiscidae).
  - Both pronotum and elytra have a yellow-gold border (the model's gold edging is real). They live in still or slow fresh water and fly at night to colonise new ponds (same sources).
  - Real jaws are strong; never drawn (DA: no mouth). Swimming-leg shape is an art choice.
- **Model vs DA v0.3:** the body reads as armour (plates, pauldrons, gold trims): noted, model approved. Two big horns (no diving beetle has them): art licence, kept. Sword and shield are separate objects, as the DA asks. Hands are dark and clawed.
- **Reused from the retired Thalatom sheet:** the breath/air-store idea, the cold pocket at the bottom (now carried by the sword), relationships with Bullatom and the dancer. Changed: tank kit is now a paladin kit; the story now explains sword and shield; Marsh Dragonfly link dropped (not in the roster).
- **Synergy hints (Phase 3):** tank that shields and cleanses for the Wetlands (V8: no healing); Guard and Push from its skill 1, then Brume; Consécration rewards allies staying close.
- **Fragment ideas (Phase 5):**
  - Tome entry (L3): "Takes one breath at dusk, and goes back down. Won't say what the sword is for."
  - Card flavor (L2): "The pond's cold at the bottom. Always has been." (47 chars)
- **Open questions:** reveal the cold pocket in Ice (Frimatom's testimony) or only after the Turning? Should the shield have its own Tome line?
