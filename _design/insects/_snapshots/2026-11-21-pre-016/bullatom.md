# Bullatom → Bullatomex

_WATER · Controller (healer until V8) · The Wetlands · Spring · Real species: honeypot ant (*Myrmecocystus*), replete caste · Model: DONE (nadir/tripo_export/bullatom/)_
<!-- model: done -->

> **Verb:** keeps the water moving: draws the enemy in, pushes it back, holds it.
> **Pitch:** the colony's living cistern, now the keeper of its currents: a sphere of clear water, never honey.

## Story
- **Personality (3 words):** warm, steady, stubborn.
- **Who they are (≤80 words):** a calm teal-and-cream ant whose whole abdomen is a great sphere of clear water, bubbles drifting slowly inside it.
  The Wetlands call her "the Spring", but she no longer pours it out: a spring that only gives runs dry. She keeps the water moving instead, drawing a foe in on a string of bubbles, pushing a crowd back with a current.
  She carries the sphere behind her, and her hands rest close to her chest, as if guarding it. She is gentle with everyone and immovable
  about one thing: when a Guest offers honey to fill her, she says no, politely, and nobody understands why.
- **Motive:** keep the colony's water clean and moving until the rains come back. **Fear:** running dry; being filled with something sweet.
- **Relationships:**
  - **Lustratom:** keeps the water clean; Bullatom keeps it moving. Two halves of one cup.
  - **Spinotom:** the leaf insect's eggs look like seeds, and her colony has always carried them to the nest. She still does, and thinks of it as a habit, not a favour.
  - **The Desert's Last Scribe** (boss): another honeypot ant, and her lost ancestor line.
  - **The Guests:** always kind to her. She never takes their gifts.

## Hidden truth (secret: never shown to players directly)
Bullatom's line comes from the honeypot-ant scribes of the old valley city, who kept the first Tome and were the first host. The scribes
stored honey; the Guest's honey came with it, and the city emptied. A surviving replete swore her line would only ever carry water, and
that water is clear so that anything sweet would show at once. Still water goes bad, and sweet water draws Guests: so the oath became a way of fighting, and every drop is kept moving.
Bullatom doesn't know the story, only the rule: "Never honey."

## Evolution: Bullatomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt makes the reserve bigger, but the water is never allowed to rest: her currents keep turning, even at night.
  - *After the Turning:* the rains return. Her reserve becomes a spring that refills itself, and the water can finally lie still.
- **Visual change:**
  - Major: the water sphere gains a structured, plated frame, like a cistern.
  - Secondary: broader shoulder plates and a wider, more protective stance; the back fins grow a little longer.
- **Kit change:** Skill 3 *Grande marée* (High Tide): the sphere overflows and the tide pushes everyone around her back and holds them.

## Model (approved: nadir/tripo_export/bullatom/)
| Field | On the model |
|---|---|
| Emotional promise | A reassuring protector; a calm friend you want to stand behind |
| Silhouette | Round and low. A huge sphere sits behind the small body, taller than her head; short legs, wide careful stance |
| 3 species markers | Club-tipped antennae; the ant's narrow waist; the swollen replete abdomen |
| Emblematic organ or object | The clear water sphere with bubbles inside (no separate tool) |
| Personality gesture | Idle: slow sway as if the water has weight. Small gesture: hands to the chest, checking the level behind her |
| Palette | Dominant teal, secondary cream plates, accent bright water-blue (never amber or honey) |
| How the story explains it | The sphere is clear on purpose: nothing sweet could hide in it. The plates on her back and the fins at the nape are her colony's armour, grown, not worn |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Splash / Éclaboussure (name proposed) | Lv 1 | A flick of water from the sphere | 13 dmg, range 1–2, diagonals allowed, marks the cell |
| 1 | Bubble Jet / Jet de bulles | Lv 1 | A string of bubbles catches the target and draws it in | 13 dmg, range 1–3, Pull, Slow 1 |
| 2 | Carrying Current / Courant porteur | Lv 10 · recharge 1 | The water around her starts to move and carries everyone outward | 10 dmg, cross area, range 1–3, Push outward |
| 3 | High Tide / Grande marée | Lv 20 (evolved) · recharge 1 | The sphere overflows: the tide pushes everything back and holds it there | 10 dmg, 3×3 area, range 1–3, Push outward, Slow 1 |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Honeypot ant "repletes" are workers whose abdomens swell to store liquid food; they hang from the nest ceiling and feed nestmates in dry periods. Source: [Wikipedia, Honeypot ant](https://en.wikipedia.org/wiki/Honeypot_ant).
  - Water storage in repletes is a **hypothesis** (Conway 1986, "aquapletes" in *M. mexicanus*): keep it lore-only. Hölldobler & Wilson, *The Ants* (1990).
  - Honeypot ants hold ritual border "tournaments" instead of fighting (Tournament lore, bible §9).
- **Model vs DA v0.3:** the abdomen is transparent with bubbles (DA pilot said opaque, no transparency layers): the model wins. Antennae are straight with club tips, not elbowed. No separate basin (the earlier sheet had one): not needed. Back fins and plates are chitin, no clothing.
- **Reused from the retired Hydratom sheet:** kit and attack meanings, the "never honey" rule, the scribe hidden truth, relationships (Lustratom, Last Scribe, Guests). Changed: transparent sphere, no basin, new Spinotom link.
- **V8 (2026-11-15):** no healing in combat any more; role healer → controller ("Porteuse des Courants"). The water theme now means placement: Pull, outward Pushes, Slow. Her old passive *Rosée* is now an orb anyone can wear. The healer version is in `_snapshots/2026-11-15-pre-014/`.
- **Synergy hints (Phase 3, to redo with the cards):** pulls a foe onto a mark or into a tank's reach; outward Pushes into walls and units (collisions).
- **Fragment ideas (Phase 5):**
  - Tome entry (L3): "Will carry anything for you. Water. Only water."
  - Card flavor (L1): "Never still. Never sweet." (25 chars)
- **Open questions:** confirm the Last Scribe boss as her ancestor line in Phase 5.
