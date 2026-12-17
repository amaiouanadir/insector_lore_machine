# Aerotom
_WIND · Assassin · The Frost Remnant · Autumn · Real species: hawker dragonfly (*Aeshna*) · Model: DONE (2026-11)_
<!-- model: done -->

> **Verb:** intercepts from the air.
> **Pitch:** the hunter who never misses, carried by the autumn wind.

## Story
- **Personality (3 words):** sharp, restless, honest.
- **Who they are:** a lean, sage-green hunter who never seems to land. Aerotom is the fastest thing in the sky and knows it, but it is not boastful: it simply never misses,
  and says so. It circles meadows and ponds on a loop that no other insect has ever matched. Others find the Frost Remnant gloomy, and Aerotom
  more than most, because it keeps looking at the horizon as if waiting to be called.
- **Motive:** to follow the wind where it goes. **Fear:** a sky with no wind in it.
- **Relationships:**
  - **Noctutom:** a fellow migrant; the two fly the same lanes and have never once spoken about where they are going.
  - **The Marsh Dragonfly** (Prairie BAM): an older cousin whose nymph lived years underwater; Aerotom avoids its pond.
  - **Sillatom:** a cousin of the Wetlands (azure damselfly, duelist of reflections): damselfly and dragonfly, the same fast blood.
  - **Fulgitom:** the other lone striker; they respect each other and do not hunt together.

## Hidden truth (secret: never shown to players directly)
Real dragonflies migrate on the autumn wind. The Long Summer has no autumn wind, so Aerotom's kind have been circling the same meadows for centuries,
hunting well and going nowhere. Aerotom does not know it is waiting for autumn. It only knows that every morning, it faces south, and every morning, the sky is still.

**If the Year turns:** the autumn wind returns, and Aerotom rides the migration, at last, to wherever it was always headed.

## Model (approved: nadir/tripo_export/aerotom/)
Described from the team's integration notes (commits b57d73d3, 32e6e513 and `nadir/tripo_export/aerotom/Lisez_moi.txt`); **checked on all views** in `nadir/tripo_export/` (front 2026-11-07; back, sides and accessories 2026-11-08).

| Field | On the model |
|---|---|
| Silhouette | Humanoid dragonfly, legs held close together, hovering a little above the ground (pelvis raised, slow idle) |
| Species markers | Four wings (two pairs), animated in every clip; long abdomen |
| Emblematic organ or object | A separate **lance** (`nadir/tripo_export/aerotom/sceptre/`): green crystal blade wrapped in a copper spiral, dark green shaft, copper butt spike. It fits the title *Lancier des Vents* |
| Palette | Wings supplied as painted flat wings with a copper border, in an exact and a translucent variant; body sage green with cream and copper plates and green eyes (front view): matches the brief |
| Signature effect | A circle of wind under its feet: three turning arcs, switched off on KO |
| Against the brief | Matches: two pairs of wings, copper accent, the hovering idle. The four wings are separate flat pieces (two horizontal, two diagonal, `Insector_4_Ailes_Plates_Godot_GLBS/`), not on the body views. Back view: cream leaf-shaped plates around the hips, read as its own plates |

New title: **Lancier des Vents** (was *Rôdeur des Vents*). It fits the lance of the brief; the story does not change.

## Skills (V8)
From the game data (`balance/insectors_v1.json`, **final kits of 2026-11-21**): four skills, no mana cost, no passive. Skills 0 and 1 from level 1; skill 2 at level 10 (recharge 1); skill 3 at level 20 (recharge 2, 3 for hard control). **No evolution** since 2026-11-21: the insectom levels up without changing form, and skill 3 comes with the level. Damage at level 1; the "+" tiers (levels 10, 20, 30) raise it. A skill-0 name marked *(name proposed)* is still "Attaque de base" in the data.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Wingbeat Thrust / Estoc ailé *(name proposed)* | Lv 1 | A short thrust carried by the wingbeat | 13 dmg, melee, marks the cells hit |
| 1 | Gust Strike / Rafale | Lv 1 | A gust that hits and blows the target back | 10 dmg, melee, Push 1, reads a Wind mark, marks the cells hit |
| 2 | Interception / Piqué | Lv 10 · recharge 1 | Flies a line to where the prey will be, not where it is | 20 dmg, range 1–3, charge, marks the cells hit |
| 3 | Last Gale / Bourrasque finale | Lv 20 · recharge 2 | The wind it was waiting for | 23 dmg, line of 3, range 1, then 17 on the next cells, Push 1, pushes the whole line, marks the cells hit |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Dragonflies catch up to 95% of the prey they pursue (measured in the blue skimmer, *Libellula cyanea*, not in *Aeshna*; use "up to", and avoid stating it as the species).
  - Dragonflies hunt by an aerial ambush with motion camouflage, keeping their path on a line with the target. The "predictive interception" wording is lore; the article does not confirm a prediction mechanism.
  - Several species migrate in large groups (globe skimmer, green darner); nymphs live underwater for up to 5 years in large species.
  - Source: Wikipedia, *Dragonfly* (fetched 2026-11-01).
- **Synergy hints (Phase 3):** pairs with Noctutom's swap and facing-flip (a backstab setup); Light Wing suits Push and Ring-out teams.
- **Fragment ideas (Phase 5):**
  - Tome entry (L2): "Has never missed. Has never arrived, either."
  - Card flavor (L2): "It faces south every morning."
- **Open questions:** WIND is the voice of autumn (migrations); the Long Summer has no wind, so does Aerotom's kit need a wind VFX only in Ice and Fire tower regions?
