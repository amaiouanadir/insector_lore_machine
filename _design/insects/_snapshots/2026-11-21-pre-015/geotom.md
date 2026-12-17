# Geotom → Geotomex

_EARTH · Tank · The Deep · Autumn · Real species: pill beetle (Byrrhidae, e.g. *Byrrhus pilula*) · Model: DONE (nadir/tripo_export/geotom/)_
<!-- model: done -->

> **Verb:** holds the line and pushes it back.
> **Pitch:** the living wall of the Deep: you go around it, never through.

## Story
- **Personality (3 words):** placid, stubborn, shy.
- **Who they are (≤80 words):** a round, quiet beetle in a rock-brown shell that covers its back and its head like a hood. It tucks in at the first loud
  noise, and its stone fists are the best thing to stand behind when the fighting starts. Rust-coloured speckles dapple the plates, and it
  never scrubs them off. The Deep say "you go around a Geotom, never through", and Geotom takes that as the nicest thing anyone has
  said about it. It is slow to speak, slower to move, and has never been talked out of a doorway.
- **Motive:** be the doorway nobody gets past, so the others can dig in peace. **Fear:** being the last one standing in an empty hall.
- **Relationships:**
  - **Termitom:** builds the walls, Geotom is the wall that walks. They share a long, wordless working friendship.
  - **Lignotom:** the other Deep guardian. Lignotom shields, Geotom plugs the gap.
  - **The Guests:** whenever a Guest visits, Geotom curls up and goes still. Everyone thinks it is shy.

## Hidden truth (secret: never shown to players directly)
When the first Guest was carried into the valley city, one family of pill beetles curled into balls and stayed that way
through three summers, until the nurseries were empty. They survived by looking like seeds. Every Geotom since has inherited the
reflex and the shame, and none of them can say why they curl up when something sweet-smelling comes near. A beetle that plays dead
has never had to watch what it was hiding from.

## Evolution: Geotomex (level 20)
- **What it means in the story:**
  - *Under the Long Summer:* a rushed molt grows the shell too thick to open. Geotomex is safe, but cannot open up for anyone.
  - *After the Turning:* an armour it can take off. Geotomex opens up to greet the first autumn.
- **Visual change** (from the approved base model):
  - Major: the layered back plates rise into a taller, stepped shell with a crest along the spine, a full rampart across the back.
  - Secondary: broader shoulders and larger stone fists; moss and clay banding along the plate edges (the moss only grows where the shell finally opens).
- **Kit change:** Skill 3 *Séisme* (Quake): it curls up, drops its whole weight, and the ground answers.

## Model (approved: nadir/tripo_export/geotom/)
**To be redone (Hamza, 2026-11-10, review E4):** the team is not convinced by this model and will redo it. This section stays valid until new views are in `nadir/tripo_export/geotom/`.

| Field | On the model |
|---|---|
| Emotional promise | A reassuring, patient guardian; a wall you want to stay behind |
| Silhouette | A wide, squat egg-shaped dome. The shell runs from the brow to the heels of the back; the head sits low under its front rim; heavy arms hang to the sides ending in huge fists; legs planted wide |
| 3 species markers | Domed oval shell in overlapping plates over back and head (the pill-beetle "seed"); small head tucked low into the hood; pale banded belly, as if the animal could roll it all away |
| Emblematic organ or object | The plated shell, and the two big faceted stone fists (no separate shield) |
| Personality gesture | Idle: rocks gently side to side, settling its shell. Small gesture: tucks its head under the rim at a loud sound, then peeks up |
| Palette | Dominant rock/copper brown (speckled plates); secondary dark brown joints; accent cream belly and face |
| How the story explains it | The shell is the pill beetle's seed-look, grown into armour; the stone fists are what it leans on to be a door. The speckles are old lichen it never scrubs off. |

## Skills (V8)
From the game data (`balance/insectors_v1.json`, V8, 2026-11-15): up to four skills, **no mana cost, no passive** (passives became orbs). Skills 0 and 1 from level 1, skill 2 at level 10, skill 3 at level 20 (evolved form); skills 2 and 3 then need 1 turn to recharge. Skill 0 is the plain elemental hit. Every damaging skill marks the cells it hits with its element. Numbers are level-1 values and provisional.

| # | Skill (EN / FR) | Unlock · recharge | In the story | Mechanic (data) |
|---|---|---|---|---|
| 0 | Shell Bump / Choc de carapace **[proposed name]** | Lv 1 | A shoulder-first shove | 20 dmg, melee, diagonals allowed, marks the cell |
| 1 | Telluric Push / Poussée tellurique | Lv 1 | Leans in and pushes, like moving a wall forward | 23 dmg, melee, straight lines only, Push |
| 2 | Shield Strike / Coup de bouclier | Lv 10 · recharge 1 | Swings a stone fist around like a shield | 23 dmg, melee, diagonals allowed, Guard |
| 3 | Quake / Séisme | Lv 20 (evolved) · recharge 1 | Curls into a ball and drops: the ground rings | 27 dmg, 3×3 area, range 0–1, +25 % vs Fragile |

<!-- internal -->
## Design notes (internal, not exported)
- **Biology facts used (with source):**
  - Byrrhidae retract legs and antennae into grooves under the body and feign death (thanatosis), looking like a seed or a rabbit dropping.
    Sources: Wikipedia *Byrrhus pilula*; Britannica "Byrrhoidea" (WebSearch).
  - Most feed on moss, lichens and algae; found in damp, cooler places (Wikipedia *Byrrhidae*).
  - **Dropped / unverified:** that pill beetles actively "roll". Verified only that they tuck into a pill-like ball. Wording uses "tuck / curl", not "roll".
  - Wings of Byrrhidae not verified, so the sheet sets 0 wings (a production choice).
- **Model vs DA v0.3 (record only, model approved):**
  - The model reads as a pill bug or armadillo (plates like a pangolin), not obviously a beetle: the species text carries the explanation.
  - No antennae visible on any of the 4 views (the "short clubbed antennae" marker of the old draft is absent).
  - Stone fists and shell plates may read as worn armour; the story presents them as the body itself.
  - Head partly hidden under the shell rim; a small mouth-free cream face with two large dark eyes: fits the "no mouth" rule.
  - Legs are fully plated; 2 arms, 2 legs, symmetric: fits.
- **Synergy hints (Phase 3):** pairs with Termitom walls (a fortress), Lignotom shields, Tectotom pushing enemies into Geotom's reach.
- **Fragment ideas (Phase 5):**
  - Tome entry (L3): "Curls up when the visitors come. Nobody asks what it is hiding from."
  - Card flavor (L2): "You go around it. Everyone does." (35 chars)
- **Open questions:** keep "Poussée" as both SA1 (Poussée tellurique) and passive name (data does)? Should Geotom's idle show the curl for Guests in the Prairie hub as a subtle tell? Old concept art B5 (pill bug) is superseded by the model.
