# Geotom
_EARTH · Tank · The Deep · Autumn · Real species: dung beetle, a ball roller (*Scarabaeus*) · Model: TO GUIDE · **Species changed 2026-11-21 (team: Hamza, review D9; was pill beetle)**_
<!-- model: guide -->

> **Verb:** draws every blow to its ball, and pushes the enemy back.
> **Pitch:** the living wall of the Deep, and the ball it never lets go.

## Story
- **Personality (3 words):** placid, stubborn, devoted.
- **Who they are (≤80 words):** a broad, quiet beetle in a dark bronze shell, always beside a ball of packed earth as tall as its waist. In a fight the ball
  is a wall to stand behind, then a boulder that knocks the enemy down. Geotom never leaves it, never lends it, and never says what is inside.
  At night it climbs on top of the ball and looks at the sky for a long time. The Deep say "you go around a Geotom, never through",
  and Geotom takes that as the nicest thing anyone has said about it.
- **Motive:** keep the ball safe, and be the doorway nobody gets past. **Fear:** losing the ball; a sky with no stars.
- **Relationships:**
  - **Termitom:** builds the walls; Geotom is the wall that walks. A long, wordless working friendship.
  - **Lignotom:** the other Deep guardian. Lignotom shields, Geotom plugs the gap.
  - **Tectotom:** digs the tunnels Geotom rolls its ball through.
  - **The Guests:** whenever a Guest visits, Geotom puts itself between them and the ball. Everyone thinks it is shy.

## Hidden truth (secret: never shown to players directly)
The ball is a brood ball. The egg of the next Geotom sleeps inside, and it should have been buried in the cool soil of autumn so the larva could hatch.
Under the Long Summer the soil never cools, so the ball is never buried, and the egg never hatches. Geotom has rolled the same ball for longer than any
beetle should live; when one Geotom falls, another takes the ball. The old scribes of the valley city drew a beetle rolling the sun across the sky.
Nobody rolls it any more.

**If the Year turns:** it buries the ball in the autumn soil, and the egg finally hatches. Geotom stands on its own for the first time.

## Modelling brief (for the art team)
Model = TO GUIDE (DA v0.3). **A new model is wanted (Hamza, 2026-11-21, review D9):** Geotom becomes a dung beetle; "with its ball it would make a good tank".
The current views in `nadir/tripo_export/geotom/` (the pill beetle) stay as a record and are not reused.

| Field | Proposal |
|---|---|
| Emotional promise | A devoted, unshakeable guardian: a wall with a heart (the ball) |
| Silhouette | Broad and low: a wide thorax, short powerful legs, and a round ball as tall as its waist held at its side. Readable as a solid shadow: a squat beetle beside a sphere |
| 3 species markers | The scoop-shaped head shield with a toothed front edge (clypeus); broad, spiny digging forelegs; short antennae ending in a small fan (lamellate club) |
| Emblematic organ or object | **The ball: one separate prop** of packed earth and stone (never dung on screen), used as a shield and as a boulder |
| Personality gesture | Idle: rests a hand on the ball and turns it a little. Small gesture: climbs on top of the ball and looks up at the sky |
| Palette | Dominant dark bronze with a metallic sheen (the scarab); secondary clay and sand (the ball); accent warm ochre (Earth) |
| Closest approved model | **Tectotom** for the heavy digging forelimbs and the earth finish; **Lignotom** for the tank mass and the beetle shell |

**Anatomy lock**
| Field | Base |
|---|---|
| Body type | Biped |
| Arms / legs | 2 / 2 |
| Antennae | 2, short, with a small fan-shaped club |
| Wings | 1 per side: closed wing case (elytron) over the abdomen |
| Abdomen | Rear, rounded, under the wing cases |
| Weapon or tool (separate) | The ball (packed earth), held at the side or rolled |
| Specific don'ts | No dung texture; no mouth or mandibles; a single central head horn at most; the ball must not read as honey or amber (the Guests) |

**Views to deliver** (same as `nadir/tripo_export/`): front (avant), back (dos), left (gauche), right (droite), plus the ball alone.

All forms follow the DA rules: no mouth, smile or mandibles; no clothing or pseudo-clothing; perfect left/right symmetry; simple wings.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Ball Bump / Choc de la boule *(name proposed)* | Lv 1 | A shove of the ball | 20 dmg, melee, marks the cells hit |
| 1 | Telluric Push / Poussée tellurique | Lv 1 | It leans on the ball and pushes, like moving a wall forward | 17 dmg, melee, Push 1, marks the cells hit |
| 2 | Shield Strike / Coup de bouclier | Lv 10 · recharge 1 | Swings the ball up like a shield, and every eye turns to it | 23 dmg, melee, falls back (Repli), self: Taunt 1, marks the cells hit |
| 3 | Quake / Séisme | Lv 20 · recharge 2 | It drops the ball: the ground rings | 23 dmg, 3×3 area, range 0–1, Fragile 1, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Species change (2026-11-21, Hamza, D9):** pill beetle → dung beetle; the pill-beetle sheet is in `_snapshots/2026-11-21-pre-015/`. Kept: the living wall, "you go around a Geotom", the Guests tell, the friendships. Dropped: the curl-up reflex and its shame.
- **Biology facts used (with source):**
  - Ball-rolling dung beetles shape dung into a ball and roll it away from the pile, walking backwards with the hind legs on the ball (Wikipedia *Dung beetle*).
  - The ball is food or a **brood ball**: it is buried and the female lays an egg in it; the larva grows inside (Wikipedia *Dung beetle*).
  - *Scarabaeus satyrus* orients by the Milky Way at night (Dacke et al. 2013, *Current Biology*); rollers climb on top of the ball to take their bearings (Wikipedia *Dung beetle*). Hook: it looks at the sky.
  - The ancient Egyptians saw the sun as rolled across the sky by a scarab (Khepri) (Wikipedia *Scarab (artifact)*, *Khepri*). Hook: the scribes' drawing.
  - Some dung beetles move more than 1,000 times their own weight (Wikipedia *Onthophagus taurus*). Hook: the tank.
- **Kit:** the proposal uses Push, Guard, shield, Taunt and a line area, all in V8 today. Taunt fits a tank that draws the blows away from the Queen.
- **Fragment ideas (Phase 5):**
  - Tome entry (L3): "Climbs on the ball every night. Says it is checking the road. The road is the sky."
  - Card flavor (L2): "You go around it. Everyone does." (35 chars)
- **Open questions:** the kit (team rework); does the ball count as a separate prop for the rig (DA exception: one object)?
