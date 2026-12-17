# Jabatom → Jabatomex

_FIRE · Physical (brawler) · The Stokers · Summer · Real species: harlequin ladybird (*Harmonia axyridis*) · Model: DONE (nadir/tripo_export/jabatom/)_
<!-- model: done -->

> **Verb:** hits twice and knocks the line back.
> **Pitch:** the ring champion of the Furnace, gloves always up.

## Story
- **Personality (3 words):** cocky, restless, soft-hearted.
- **Who they are (≤80 words):** the Furnace's ring champion, and the crowd's favourite. Jabatom's forearms end in two huge spotted gloves, red and black like its shell,
  and it never lowers them, not even to eat. Its belly glows orange like a stove door. It arrived on the road from far away, long ago, and nobody remembers
  asking where. In the ring it bounces on its heels, taps its gloves together and grins with its eyes, since it has no mouth to grin with.
- **Motive:** to be the champion the Stokers can be proud of, so they never send it away. **Fear:** being the newcomer again, the one who does not belong.
- **Relationships:**
  - **Cindertom:** the small native ladybird of the road. Jabatom is gentle with it, a little in awe, and does not know why it feels it owes it something.
  - **Pyrotom:** the front-line Stoker who walks beside it; they spar for fun and neither wins.
  - **The Guests:** its biggest fans at every bout, always first with a gift.

## Hidden truth (secret: never shown to players directly)
Harlequin ladybirds were brought into new lands to eat pests, then outcompeted and ate the native ladybirds. Jabatom's kind were carried in by the Guests
to guard their honey-orchards against aphids, and fed until they were fierce. The Stokers' native ladybirds thinned out. Jabatom does not know it
was a tool, nor that the little red ones it is so careful around are what its line replaced.

## Evolution: Jabatomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a fight that never ends. A champion with no season to stop, bigger gloves, a fire that never banks down.
  - *After the Turning:* a champion who knows when to stop. Jabatomex wins the bout, lowers its gloves and shakes hands.
- **Visual change:** starting from the approved model.
  - Major: the spotted gloves grow larger, with a faint ember glow in the cracks between the spots.
  - Secondary: the orange belly glow deepens and spreads up the chest plates; the red knee chevrons sharpen.
  - Kept: the eyes, the black-and-red spotted shell, the cream chest chevrons and the palette family.
- **Kit change:** Skill 3 *Poing du volcan*: all its glow gathers in one punch that cracks the ground and lights what is left.

## Model (approved: nadir/tripo_export/jabatom/)
| Field | On the model |
|---|---|
| Emotional promise | A cocky, lovable bruiser; a champion you cheer for |
| Silhouette | Wide, low boxer stance; two huge round fists at the sides; narrow legs; the shell makes a domed back |
| 3 species markers | Red wing cases with black spots; short clubbed antennae with red tips; round domed body with a small black head |
| Emblematic organ or object | The two big spotted fists (boxing-glove forearms, part of the body, not a tool) |
| Personality gesture | Idle: bounces on its heels in a guard stance. Small gesture: knocks its gloves together |
| Palette | Dominant red and black / secondary cream chest chevrons / accent orange glowing underside (honeycomb pattern) |
| How the story explains it | The gloves are what the ring made of it; the orange belly is the Furnace's warmth it was fed; the spots are the ones every ladybird wears, only bigger on the fists |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Punch / Coup de poing | Lv 1 | A straight punch from a guard that never drops | 20 dmg, melee, diagonals allowed, marks the cell |
| 1 | One-Two / Un-deux | Lv 1 | Two quick hits; the second turns the target round | 2 hits of 13, melee, straight lines only, turns the target around |
| 2 | Uppercut / Uppercut | Lv 10 · recharge 1 | A lifting hit that throws the target back and shakes the cells around | 23 dmg, line of 2, range 1, ring 17, Push |
| 3 | Volcano Fist / Poing du volcan | Lv 20 (evolved) · recharge 1 | The whole belly-glow goes into one punch | 30 dmg, line of 4, range 1, ring 20, Push, Burn 2 |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):** *Harmonia axyridis* is invasive in Europe (UK: "fastest-invading species" in 2015); it outcompetes native ladybirds, eats their eggs, and its blood contains harmonine, toxic to most natives; it overwinters in aggregations; common form orange-red with 0 to 22 spots, wide colour variation. Source: Wikipedia, *Harmonia axyridis* (fetched 2026-11-01). Its introduction as a pest controller is the real history; the Guests' role is lore.
- **Model vs DA v0.3:** nothing blocking. The gloves are spotted like elytra, which is a nice echo of the species; the open shell at the back reads as a small cape from the sides (noted, model approved).
- **Synergy hints (Phase 3):** immune to Burn, so it can stand in friendly fire marks (Pyrotom, Cindertom, Bombardotom); ignoring Guard pairs with a team that breaks Guard anyway (Arenatom, Pelagotom decks).
- **Fragment ideas (Phase 5):**
  - Tome entry (L1): "Came from far away, long ago. Nobody asked how. It is very good at being liked."
  - Card flavor (L2): "Gloves up. Always up."
  - Relic (L5, ≤140): "A tiny red husk with too many spots. Found in a place where the small red ones used to sing."
- **Open questions:** do we ever tell the player that Cindertom's native line thinned because of Jabatom's, or keep it a Tome fragment only? Alternative species if the group dislikes "invasive": a plain native ladybird with more spots.
