# Termitom → Termitomex

_EARTH · Controller (hybrid builder and bruiser, proposal) · The Deep · Autumn · Real species: mound termite (*Macrotermes*) · Model: TO GUIDE_
<!-- model: guide -->

> **Verb:** builds walls and throws the enemy into them.
> **Pitch:** the architect who builds cool mounds in a world that forgot the cold.

## Story
- **Personality (3 words):** careful, hospitable, fussy.
- **Who they are (≤80 words):** a soft-spoken builder who measures twice and mends twice. Termitom raises tall, airy mounds where the air always moves
  and the rooms stay comfortable, in a land where summer never ends. Visitors are always offered the coolest room. It cannot pass a crack
  without patching it, and it will quietly fix your doorframe while you talk. It loves a finished wall more than a finished argument.
- **Motive:** give everyone a home with fresh air. **Fear:** a wall with no one left behind it.
- **Relationships:**
  - **Geotom:** the wall that walks; Termitom sets the walls Geotom stands behind.
  - **Tectotom:** the digger who goes under walls. They argue constantly about the right way through, and rely on each other.
  - **The Empty City:** Termitom's old kin drew its cool halls, and Termitom still recognises their plans.

## Hidden truth (secret: never shown to players directly)
Termitom's line designed the valley city's nurseries: ventilated, even, never too hot and never too cold. The perfect rooms
are why the Guests chose that city first, and the Guests have copied the plans ever since. Termitom builds the best homes in the world, and
the worst thing about them is how well a Guest would live inside. Nobody told it that the walls were the point.

## Evolution: Termitomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt makes it build without end. Termitomex keeps raising walls even when there is nothing left to wall off.
  - *After the Turning:* it builds a home and stays. A mound for the first real winter, thick-walled, warm inside.
- **Visual change** (from the base model):
  - Major: a pair of stepped ridges rises from the shoulders and back like mound chimneys (ventilation spires).
  - Secondary: broader forearms for packing earth; darker bands on the pale abdomen segments.
- **Kit change:** Skill 3 *Termitière géante* (Giant Mound): a huge wall rises across the field.

## Modelling brief (for the art team)
Model = TO GUIDE. **Decided (Hamza, 2026-11-21, review R2):** Termitom receives **Arenatom's current model** (the antlion larva in `nadir/tripo_export/arenatom/`), with changes if needed.
The sheet will describe it as DONE once its views are in `nadir/tripo_export/termitom/`. What the current model shows, and what to adapt:

| Field | Arenatom's current model | For Termitom |
|---|---|---|
| Silhouette | Small head and slim brown-orange limbs under a huge, round, cream abdomen bulging behind and to the sides; wide stance; stone forearm shields held out in front | Keep: a heavy, pale body reads as a mound worker and as a bruiser |
| Species markers | Fat segmented cream abdomen; small brown-orange head with big round eyes and two long thin antennae; stone-scale forearm shields | Make the antennae **straight and beaded** (termite); keep the segmented pale abdomen |
| Emblematic organ | The two stone-scale forearm shields (part of the body) | They become **packed-earth forearms**: what it builds with and what it shoves with. No trowel any more |
| Palette | Brown-orange / cream / stone grey | Russet head and limbs, cream abdomen, clay accent |
| Wings | None | None (no alate form) |

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Earth Rap / Coup de terre (name proposed) | Lv 1 | A rap of a packed-earth forearm | 13 dmg, melee, diagonals allowed, marks the cell |
| 1 | Raise a Mound / Dresser une termitière | Lv 1 | Builds walls where it wants them, no damage | One cell, range 1–3, raises walls |
| 2 | Rockfall / Éboulement | Lv 10 · recharge 1 | The earth slides down and hardens | 17 dmg, cross area, range 1–3, raises walls |
| 3 | Giant Mound / Termitière géante | Lv 20 (evolved) · recharge 1 | A whole mound rises in one breath | 13 dmg, 3×3 area, range 1–3, raises walls |

**Kit to adapt (Hamza, R2):** the model reads more as an Earth damage dealer than a block builder, so the role becomes a **hybrid: it builds walls and throws the enemy into them**. **[PROPOSAL]**, with mechanics that exist (walls, Push, collision damage):

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (proposal) |
|---|---|---|---|---|
| 0 | Earth Rap / Coup de terre | Lv 1 | A rap of a packed-earth forearm | Plain Earth hit, melee, marks the cell |
| 1 | Raise a Mound / Dresser une termitière | Lv 1 | It raises a wall where it wants one | One wall, no damage (as today) |
| 2 | Earthen Ram / Bélier de terre | Lv 10 · recharge 1 | It packs the enemy against its own wall | Damage, melee, Push 1: a wall behind the target means a collision |
| 3 | Giant Mound / Termitière géante | Lv 20 (evolved) · recharge 1 | A whole mound rises and shoves everyone out | 3×3 area, walls (as today) and Push outward |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - *Macrotermes* mounds are ventilated: fungus heat rises in a central chimney and leaves by smaller tunnels; workers open or block tunnels (Wikipedia *Macrotermes*).
  - Mound primary role: gas exchange, driven by daily temperature cycles (PNAS 2015 review, via WebSearch of "Mound-building termites").
  - Workers and soldiers are sterile; workers rush to patch breaches carrying soil while soldiers guard (termiteweb / "Mound-building termites" via WebSearch). Termite worker blindness is generally stated, with soldier eyesight unclear: the sheet does not rely on it.
  - Fungus-garden (*Termitomyces*) cultivation: noted but not used in player text; possible Phase 5 hook.
  - Alates fly at the rainy season (Wikipedia *Macrotermes*): wings 0 stays; an alate form is **not** proposed.
- **Synergy hints (Phase 3):** wall zones with Geotom/Lignotom; walls vs Tectotom's pushes; Galleries for repositioning.
- **Fragment ideas (Phase 5):**
  - Tome entry (L2): "Builds the coolest rooms in the Deep. Insists the guests take the best one."
  - Card flavor (L1): "A good wall is a kindness." (25 chars)
- **Open questions:** Termitom's "plans copied by Guests" thread: share with the Empty City events? Old concept art T4 and the old in-game model are superseded by the new model.
