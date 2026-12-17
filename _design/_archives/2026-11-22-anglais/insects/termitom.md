# Termitom
_EARTH · Controller (hybrid builder and bruiser, proposal) · The Deep · Autumn · Real species: mound termite (*Macrotermes*) · Model: TO GUIDE_
<!-- model: guide -->

> **Verb:** builds walls and brings them down on the enemy.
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

**If the Year turns:** it builds a home and stays. A mound for the first real winter, thick-walled, warm inside.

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
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Earth Rap / Coup de terre *(name proposed)* | Lv 1 | A rap of a packed-earth forearm | 13 dmg, melee, marks the cells hit |
| 1 | Raise a Mound / Dresser une termitière | Lv 1 | Builds walls where it wants them, no damage | Area of 1 cells, range 1–3, raises walls |
| 2 | Rockfall / Éboulement | Lv 10 · recharge 1 | The earth slides down and hardens | 17 dmg, cross area, range 1–3, raises walls, marks the cells hit |
| 3 | Giant Mound / Termitière géante | Lv 20 · recharge 2 | A whole mound rises in one breath | 17 dmg, 3×3 area, range 1–3, Fragile 1, raises walls, marks the cells hit |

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
