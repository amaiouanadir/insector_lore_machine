# Termitom → Termitomex

_EARTH · Controller · The Deep · Autumn · Real species: mound termite (*Macrotermes*) · Model: TO GUIDE_
<!-- model: guide -->

> **Verb:** builds walls and moves through them.
> **Pitch:** the architect who builds cool mounds in a world that forgot the cold.

## Story
- **Personality (3 words):** careful, hospitable, fussy.
- **Who they are (≤80 words):** a soft-spoken builder who measures twice and mends twice. Termitom raises tall, airy mounds where the air always moves
  and the rooms stay comfortable, in a land where summer never ends. Visitors are always offered the coolest room. It cannot pass a crack
  without patching it, and it will quietly fix your doorframe while you talk. It loves a finished wall more than a finished argument.
- **Motive:** give everyone a home with fresh air. **Fear:** a wall with no one left behind it.
- **Relationships:**
  - **Geotom:** the wall that walks; Termitom sets the walls Geotom stands behind.
  - **Tectotom:** the column that breaks walls. Driver ants raid termite mounds in nature, so they argue constantly, and rely on each other.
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
**Model (Hamza, 2026-11-10):** Termitom will receive Arenatom's current model (the antlion larva in `nadir/tripo_export/arenatom/`: a huge round cream abdomen, stone-scale forearm shields, brown-orange limbs), with or without changes. A pale, swollen body fits a termite. This sheet will describe it once its views are in `nadir/tripo_export/termitom/`; until then the brief below stays.

**Note:** Termitom's old in-game model is not DA-compliant (it does not follow the 2 arms / 2 legs contract). A **new model will be made** from this brief; do not reuse the old one.

| Field | Proposal |
|---|---|
| Emotional promise | Gentle, careful host; a builder you trust |
| Silhouette | Upright and soft-edged: rounded head, stout torso, a long pale abdomen at the back hanging low; a small trowel in one hand. Readable as a pear shape with a head on top |
| 3 species markers | Beaded, straight antennae; rounded russet head; pale, soft, segmented abdomen |
| Emblematic organ or object | A compact separate mortar trowel (rigid, detachable) held in one hand |
| Personality gesture | Idle: pats the ground flat with the trowel. Small gesture: taps a wall, listens, nods |
| Palette | Dominant russet / ochre (head, limbs); secondary cream (abdomen); accent clay-brown |
| Evolution promise | Two small bumps on the shoulders of the base form that grow into the spires |
| Closest approved model | **Arenatom** for scale, finish and the pale ringed abdomen against a russet head and limbs (keep Termitom's abdomen long and low, not a huge round ball); **Sillatom** for a thin separate tool held in the hand (here a trowel) |

**Anatomy lock**
| Field | Base | Evolved |
|---|---|---|
| Body type | Biped | Biped |
| Arms / legs | **2 / 2** (binding: DA §3, §8) | 2 / 2 |
| Antennae | 2, simple, straight, beaded | 2, simple, same, slightly longer |
| Wings | **0** | 0 (a winged alate form is not used) |
| Abdomen | **1 pale segmented abdomen at the rear**; no extra legs under it | 1, same, banded |
| Weapon or tool (separate) | Mortar trowel | Larger trowel |
| Specific don'ts | **No 4-leg or 2-arm/4-leg version (NON CONFORME)**; no mandibles (soldier jaws, nasute snouts); no wings | No extra legs under the abdomen; no asymmetric spires |

**Views to deliver** (same as `nadir/tripo_export/`): front (avant), back (dos), left (gauche), right (droite), plus the trowel alone.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Trowel Tap / Coup de truelle **[proposed name]** | Lv 1 | A short rap with the trowel | 13 dmg, melee, diagonals allowed, marks the cell |
| 1 | Raise a Mound / Dresser une termitière | Lv 1 | Builds walls where it wants them, no damage | One cell, range 1–3, raises walls |
| 2 | Rockfall / Éboulement | Lv 10 · recharge 1 | The earth slides down and hardens | 17 dmg, cross area, range 1–3, raises walls |
| 3 | Giant Mound / Termitière géante | Lv 20 (evolved) · recharge 1 | A whole mound rises in one breath | 13 dmg, 3×3 area, range 1–3, raises walls |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - *Macrotermes* mounds are ventilated: fungus heat rises in a central chimney and leaves by smaller tunnels; workers open or block tunnels (Wikipedia *Macrotermes*).
  - Mound primary role: gas exchange, driven by daily temperature cycles (PNAS 2015 review, via WebSearch of "Mound-building termites").
  - Workers and soldiers are sterile; workers rush to patch breaches carrying soil while soldiers guard (termiteweb / "Mound-building termites" via WebSearch). Termite worker blindness is generally stated, with soldier eyesight unclear: the sheet does not rely on it.
  - Driver ants raid termite mounds (Wikipedia *Dorylus*).
  - Fungus-garden (*Termitomyces*) cultivation: noted but not used in player text; possible Phase 5 hook.
  - Alates fly at the rainy season (Wikipedia *Macrotermes*): wings 0 stays; an alate form is **not** proposed.
- **Synergy hints (Phase 3):** wall zones with Geotom/Lignotom; walls vs Tectotom's pushes; Galleries for repositioning.
- **Fragment ideas (Phase 5):**
  - Tome entry (L2): "Builds the coolest rooms in the Deep. Insists the guests take the best one."
  - Card flavor (L1): "A good wall is a kindness." (25 chars)
- **Open questions:** Termitom's "plans copied by Guests" thread: share with the Empty City events? Old concept art T4 and the old in-game model are superseded by the new model.
