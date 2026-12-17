# Arenatom
_EARTH · Physical · The Deep · Autumn · Real species: fat-tailed scorpion (*Androctonus*), a North African desert scorpion · Model: TO GUIDE · **Species changed 2026-11-10 (team: Hamza)**_
<!-- model: guide -->

> **Verb:** waits in guard, stings whoever strikes it, and weakens.
> **Pitch:** the patient duelist in the sand: the one who strikes second, and only stings when it must.

## Story
- **Personality (3 words):** patient, courteous, exact.
- **Who they are (≤80 words):** a calm desert scorpion with heavy pincers and a fat, curled tail. Arenatom never throws the first blow.
  It plants its feet, raises both pincers, lets the challenger come, and answers once. The sting comes last, and only if the duel
  asks for it. In the Tournament grounds of the old valley city it was champion of the sand ring, and it still bows before and
  after, pincers crossed, as the old rules ask. It has all the time in the world, and that is not a comfort.
- **Motive:** answer every challenge fairly and finish it cleanly. **Fear:** a duel that never begins; a ring with no one left to bow to.
- **Relationships:**
  - **Lignotom:** its old Tournament rival and friend, the only one it has ever lost to (by being thrown from the ring).
  - **Geotom and Tectotom:** the Deep's line. Arenatom is the counter-punch behind them.
  - **The Desert's scorpion BAM:** an elder of its line, still waiting under a stone for a duel.

## Hidden truth (secret: never shown to players directly)
The Desert's sand rings were the valley city's Tournament grounds. After the Guest, there were no more Tournaments and no one to duel,
but the scorpions kept waiting under their stones, generation after generation: their kind can go a whole year without eating.
The BAM comes from the oldest line of them. It has waited so long that it forgot what it was waiting for, and it stings whoever comes near.
Arenatom is the one who remembers the rules. Under the moon, all of them still glow.

**If the Year turns:** in season, the duel becomes a dance: scorpions court by holding pincers and walking together. The last fight ends as a dance.

## Modelling brief (for the art team)
Model = TO GUIDE (DA v0.3). **Species changed by the team (Hamza, 2026-11-10):** Arenatom was meant to be a scorpion from the start, "the king of counters and poison".
The current model (the antlion larva in `nadir/tripo_export/arenatom/`) goes to **Termitom**, with or without changes.

| Field | Proposal |
|---|---|
| Emotional promise | A proud, calm duelist; a polite challenge with a sting at the end |
| Silhouette | Low, wide stance; heavy pincers held up in guard in front of the chest; a thick segmented tail curling up over the back and ending in a round sting. Readable as a solid shadow: two raised pincers and a hooked tail |
| 3 species markers | Pincers (the pedipalps) as hands; the fat segmented tail with its round venom bulb and sting; a small pair of comb organs (pectines) under the hips |
| Emblematic organ or object | The tail and its sting (organ, no separate weapon) |
| Personality gesture | Idle: in guard, pincers raised, the tail swaying slowly. Small gesture: crosses its pincers and bows to the opponent before and after a fight |
| Palette | Dominant sand ochre; secondary dark brown (pincer tips, the last tail segments); accent soft blue-green glow on the sting (the UV glow of real scorpions) |
| Closest approved model | **Tectotom** for the heavy forelimbs, the low stance and the earth finish; **Pyrotom** for the segmented rear and the scale |

**Anatomy lock**
| Field | Base |
|---|---|
| Body type | Biped |
| Arms / legs | 2 / 2 (the arms end in pincers) |
| Antennae | 0: scorpions have none (eyes on top of the head instead) |
| Wings | 0 |
| Abdomen | Rear: the tail (metasoma), curled up over the back, sting at the tip |
| Weapon or tool (separate) | None: the tail is the weapon |
| Specific don'ts | No chelicerae or mouth; no extra walking legs; the pincers must read as its own hands, not as gloves; the sting must not drip |

**Views to deliver** (same as `nadir/tripo_export/`): front (avant), back (dos), left (gauche), right (droite). No separate tool.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Pincer Snap / Coup de pince *(name proposed)* | Lv 1 | The answer to a challenge, short and clean | 17 dmg, melee, marks the cells hit |
| 1 | Guard Strike / Frappe en garde | Lv 1 | Raises both pincers and plants its feet: whoever strikes it now meets the sting | 13 dmg, melee, falls back (Repli), self: Urticant 1, marks the cells hit |
| 2 | Sand Sting / Dard sablonneux | Lv 10 · recharge 1 | The sting, at last, for one who tries to leave | 20 dmg, line of 2, range 1, then 13 on the next cells, Weak 1, marks the cells hit |
| 3 | Sandstorm / Tempête de sable | Lv 20 · recharge 2 | The tail whips and the sand rises | 17 dmg, 3×3 area, range 1–3, Weak 2, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Species change (2026-11-10):** the team (Hamza) says Arenatom was meant to be a scorpion; the antlion sheet is in `_snapshots/2026-11-10-pre-013/`. The antlion larva model goes to Termitom. Kept from the antlion sheet: the duelist, the Tournament rings, "the one who strikes second", Lignotom's rivalry. Dropped: the evolved wings (no planned exception any more).
- **Biology facts used (with source):**
  - *Androctonus* (fat-tailed scorpions) live in the deserts of North Africa and the Middle East; *A. mauritanicus* is endemic to Morocco (Wikipedia *Androctonus*).
  - Scorpions glow blue-green under ultraviolet light, including moonlight, because of compounds in the cuticle (Wikipedia *Scorpion*).
  - Scorpions control their venom: many use the pincers first and sting only when needed, because venom is costly to make (Wikipedia *Scorpion*). Hook: "strikes second, and only stings when it must".
  - Courtship is a dance: the male holds the female's pincers and they walk together (*promenade à deux*) (Wikipedia *Scorpion*). Hook: the "If the Year turns" line.
  - Scorpions can slow their metabolism and survive up to a year without food (Wikipedia *Scorpion*). Hook: the hidden truth.
  - Pectines are comb-like sense organs under the body (Wikipedia *Scorpion*). Scorpions are arachnids (8 legs, no antennae), not insects.
- **DA points for the team (review F9):** no antennae (scorpions have none); the 6 walking legs are dropped (stylisation, like the antlion before); the tail is the rear "abdomen".
- **Synergy hints (Phase 3):** Guard + counters + poison; pairs with Tectotom pushes and Filatom's threads (the enemy is dragged into reach).
- **Fragment ideas (Phase 5):**
  - Tome entry (L3): "Bows before a duel. Bows after. There has been nobody to bow to for a very long time."
  - Card flavor (L2): "It will wait. It always waits." (30 chars)
- **Open questions:** the new kit (team rework); the Desert scorpion BAM belongs to Phase 5.
