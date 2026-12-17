# Frimatom → Frimatomex

_ICE · Controller · The Frost Remnant · Winter · Real species: periodical cicada (*Magicicada*) · Model: DONE (2026-11)_
<!-- model: done -->

> **Verb:** slows the whole battle with its song.
> **Pitch:** the runaway singer of the Chorus, freezing at winter's edge.

## Story
- **Personality (3 words):** shy, haunted, gentle.
- **Who they are:** a pale cicada that lives alone at the edge of the ice and sings only at night, very softly, to no one. The other
  insects find it gloomy and a little strange: cicadas belong to the summer, so why does this one hide in the cold? It answers questions
  with questions and listens more than it speaks. When the evening song of the Chorus drifts north, Frimatom stops and stays very still.
- **Motive:** to be forgiven, and to see the song end. **Fear:** being found by the Chorus, and singing again.
- **Relationships:**
  - **The Chorus:** its own choir, which it abandoned.
  - **Givrotom:** the woolly bear that sheltered it in the snow; its only friend.
  - **The Warden of Winter** (Ice boss): Frimatom knows the Warden and hides from it.

## Hidden truth (secret: never shown to players directly)
Frimatom sang in the Chorus that stopped the year. It sang for nine hundred evenings. Then, one evening, it didn't. It is the only singer
who ever stopped, and the only one alive who knows exactly what the Bargain cost. It fled to the cold because the cold is the one place
the Guests won't follow. It is the key witness of the Reveal (Ice region).

## Evolution: Frimatomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt cracks its voice. Its song grows stronger and colder, and it hurts to sing.
  - *After the Turning:* the song is allowed to end. Frimatomex sings the last song of the Chorus, finished at last, and isn't afraid of it.
- **Visual change:**
  - Major: the wings gain large frost patterns, painted in the texture (not added geometry).
  - Secondary: the tuning-fork staff branches into a wider fork; the posture straightens, more assured.
- **Kit change:** Skill 3 *Winter Held Long*: the winter song the Chorus was never allowed to sing.

## Model (approved: nadir/tripo_export/frimatom/)
Described from the team's integration notes (commits d6d5fd0c, dc6ce623, b0f720c3 and the Tripo guide §13); **checked on all views** in `nadir/tripo_export/` (front 2026-11-07; back, sides and accessories 2026-11-08).

| Field | On the model |
|---|---|
| Silhouette | Humanoid cicada holding a scepter; two wings set close on the back |
| Species markers | Two wings painted with a frost pattern (opaque "exact" variant, given volume); front view: wide head, glowing ribbed tymbal plates on the sides of the abdomen |
| Emblematic organ or object | A separate scepter (`nadir/tripo_export/frimatom/sceptre/`): a **tuning fork** of blue ice, two prongs edged with ice crystals, a thin shaft and a spike at the foot |
| Palette | Blue and white with glowing cyan (eyes, chest, tymbals): matches the brief (slate blue / ivory / pale cyan) |
| Movement | The wings move in the idle and in every action (owner's request) |
| Against the brief | Wings made smaller and closer to the back after the owner's feedback, which matches "folded like a tent" better |

New title: **Mage du Givre** (was *Cigale du Givre*). The title no longer names the cicada; the species stays in the sheet. Model vs DA v0.3 (record only): the rig notes name shoulder plates (*épaulière*); on the back and side views they are white pointed plates in one piece with the body, mirrored: they read as its own chitin, not as armour. The wing is a separate frost-patterned piece (`Aile_Givre_*`), not on the body views.

The evolved form borrows the base model (`model_from` in the data); no separate evolved model yet.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Tymbal Click / Claquement de cymbale | Lv 1 | A sharp click from its tymbals | 13 dmg, range 1–2, diagonals allowed, marks the cell |
| 1 | Rime Song / Chant du frimas | Lv 1 | A single cold note | 13 dmg, range 1–3, Slow 1, enemy pays +1 mana (PvP) |
| 2 | Winter Hush / Silence d'hiver | Lv 10 · recharge 1 | A note so low the air freezes. Renamed: "breath" implies a mouth | 17 dmg, cross area, range 1–3, Slow 1 |
| 3 | Winter Held Long / Hiver prolongé | Lv 20 (evolved) · recharge 1 | The winter song the Chorus never sang | 13 dmg, 3×3 area, range 1–3, Slow 1, enemy pays +1 mana (PvP) |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used:**
  - Periodical cicadas live 13 or 17 years underground as nymphs, emerge together, and live only weeks as adults.
  - Males sing with tymbals, ribbed membranes on the sides of the abdomen, not with the mouth.
  - Sources: Williams & Simon 1995, *Annual Review of Entomology*; standard references.
- **Synergy hints (Phase 3):**
  - A Slow and delay controller; pairs with Cryotom's lingering ice marks.
  - Its "stand still" passive rewards a protected back line (Givrotom's cocoons).
- **Fragment ideas (Phase 5):**
  - Tome entry (L4): "Sang for nine hundred evenings. Then, one evening, didn't."
  - Card flavor (L2): "It never sings while the others do."
- **Story beat:** its capture is a story beat in the Ice region (bible §5).
